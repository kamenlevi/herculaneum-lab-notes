"""The network of the PHerc 0211 First Letters winner (Studio 'softloss', 223 million weights, by GitHub user priyankaranke),
written out in plain PyTorch on the processor. This is the ordinary run that the Neural Engine is compared with.

Input: 16 layers of a surface volume, grey values clipped to 0..200 and divided by 255. Output: log odds of ink per px.
The structure follows the public model file of the author; no weights are in this repository.
"""
import json
import math
from pathlib import Path

import numpy as np
import torch
from torch.nn import functional as F

URL = ("https://github.com/priyankaranke/vesuvius-studio-multiscroll-cpt/releases/download/"
       "studio-softloss-20261023/studio-softloss-20261023-ema.safetensors")
SHA256 = "96b326286e38de99047f7cab36170c53749a18d5f43e5fde0c7c20f2980b0e90"
LAYERS = (16, 16, 8, 4, 2)  # layers left at each of the five levels
ENC, DEC = (2, 3, 4, 5, 6), (3, 3, 2, 2)  # blocks a level on the way down and on the way up


class Weights:
    """Reads a .safetensors file by hand (length, JSON list, raw numbers); nothing is executed, little is held in memory."""

    def __init__(self, path):
        with open(path, "rb") as f:
            n = int.from_bytes(f.read(8), "little")
            self.head = json.loads(f.read(n))
        self.head.pop("__metadata__", None)
        self.raw = np.memmap(path, np.uint8, "r", 8 + n)

    def __getitem__(self, k):
        h = self.head[k]
        a, b = h["data_offsets"]
        return np.array(self.raw[a:b]).view(np.float32).reshape(h["shape"])

    def keys(self):
        return self.head.keys()


def random_weights(seed=0, width=(16, 32, 32, 64, 64)):
    """A small net of the same structure with random weights: for trying the programs without the download. It reads nothing."""
    g, w = np.random.default_rng(seed), {}
    conv = lambda k, o, i, s=3: w.__setitem__(k, (g.normal(size=(o, i, s, s, s)) / math.sqrt(i * s ** 3)).astype(np.float32))

    def norm(k, c):
        w[k + ".weight"] = g.uniform(.5, 1.5, c).astype(np.float32)
        w[k + ".bias"] = g.normal(0, .2, c).astype(np.float32)

    def block(k, c):
        norm(k + ".branch.0", c), conv(k + ".branch.2.weight", c, c), norm(k + ".branch.3", c), conv(k + ".branch.6.weight", c, c)

    conv("stem.weight", width[0], 1)
    for i, c in enumerate(width):
        for n in range(ENC[i]):
            block(f"enc.{i}.{n}", c)
        if i < 4:
            norm(f"down.{i}.0", c), conv(f"down.{i}.2.weight", width[i + 1], c)
    for j, i in enumerate(range(3, -1, -1)):
        c = width[i]
        conv(f"up.{j}.weight", c, width[i + 1], 1), norm(f"fuse.{j}.0", 2 * c), conv(f"fuse.{j}.2.weight", c, 2 * c, 1)
        for n in range(DEC[j]):
            block(f"dec.{j}.{n}", c)
    norm("head.0", width[0]), conv("head.2.weight", 1, width[0], 1)
    w["head.2.bias"] = np.zeros(1, np.float32)
    w["depth_logits"] = g.normal(size=16).astype(np.float32)
    return w


def group_norm(x, w, b, note=None):
    """x [1, layers, C, h, h]; groups of channels, over all layers and px together"""
    B, D, C, H, X = x.shape
    g = math.gcd(32, C)
    y = x.reshape(B, D, g, C // g, H, X)
    m = y.mean((1, 3, 4, 5), keepdim=True)
    v = y.var((1, 3, 4, 5), keepdim=True, unbiased=False)
    if note is not None:
        note(v[0, 0, :, 0, 0, 0].sqrt().numpy())
    y = ((y - m) * torch.rsqrt(v + 1e-5)).reshape(x.shape)
    return y * w.view(1, 1, C, 1, 1) + b.view(1, 1, C, 1, 1)


def conv3(x, w, stride=(1, 1)):
    """A 3 x 3 x 3 filter as a 3 x 3 filter over the layer before, the layer itself and the one after: the same sum."""
    B, D, C, H, X = x.shape
    s = stride[0]
    p = F.pad(x, (0, 0, 0, 0, 0, 0, 1, 1))
    y = torch.cat([p[:, 0:D:s], p[:, 1:D + 1:s], p[:, 2:D + 2:s]], 2).flatten(0, 1)
    y = F.conv2d(y, w.permute(0, 2, 1, 3, 4).reshape(w.shape[0], 3 * C, 3, 3), stride=stride[1], padding=1)
    return y.view(B, (D + s - 1) // s, *y.shape[1:])


def conv1(x, w, b=None):
    y = F.conv2d(x.flatten(0, 1), w[:, :, 0], b)
    return y.view(*x.shape[:2], *y.shape[1:])


def double(x, D):
    """twice the px a side and, where the levels differ, twice the layers; trilinear, align_corners False"""
    B, d = x.shape[:2]
    y = F.interpolate(x.flatten(0, 1), scale_factor=2, mode="bilinear", align_corners=False)
    y = y.view(B, d, *y.shape[1:])
    if D == d:
        return y
    s = ((torch.arange(D).float() + .5) * d / D - .5).clamp(0, d - 1)
    a = s.floor().long()
    t = (s - a).view(1, D, 1, 1, 1)
    return y[:, a] * (1 - t) + y[:, (a + 1).clamp(max=d - 1)] * t


@torch.inference_mode()
def log_odds(window, W, note=None):
    """window uint8 [16, h, h], h a multiple of 16 -> log odds [h, h]. note(name, spreads) is called at every norm."""
    T = lambda k: torch.from_numpy(np.asarray(W[k]))
    gn = lambda x, k: group_norm(x, T(k + ".weight"), T(k + ".bias"), None if note is None else lambda v: note(k, v))
    act = F.silu

    def block(x, k):
        y = conv3(act(gn(x, k + ".branch.0")), T(k + ".branch.2.weight"))
        return x + conv3(act(gn(y, k + ".branch.3")), T(k + ".branch.6.weight"))

    x = torch.from_numpy(np.asarray(window).copy()).float().clamp(0, 200).div(255)[None, :, None]
    x, keep = conv3(x, T("stem.weight")), []
    for i in range(5):
        for n in range(ENC[i]):
            x = block(x, f"enc.{i}.{n}")
        if i < 4:
            keep.append(x)
            x = conv3(act(gn(x, f"down.{i}.0")), T(f"down.{i}.2.weight"), (1 if i == 0 else 2, 2))
    for j, i in enumerate(range(3, -1, -1)):
        x = conv1(double(x, LAYERS[i]), T(f"up.{j}.weight"))
        x = conv1(act(gn(torch.cat([x, keep[i]], 2), f"fuse.{j}.0")), T(f"fuse.{j}.2.weight"))
        for n in range(DEC[j]):
            x = block(x, f"dec.{j}.{n}")
    x = conv1(act(gn(x, "head.0")), T("head.2.weight"), T("head.2.bias"))[0, :, 0]
    return (x * T("depth_logits").softmax(0).view(16, 1, 1)).sum(0).numpy()


def spreads(windows, W):
    """The usual spread of every group in every norm. The 16 bit net needs it to keep its numbers near 1."""
    seen = {}
    for w in windows:
        log_odds(w, W, lambda k, v: seen.setdefault(k, []).append(v))
    return {k: np.median(np.maximum(v, 1e-4), 0) for k, v in seen.items()}


def usable(path):
    return Path(path).exists() and Path(path).stat().st_size > 0

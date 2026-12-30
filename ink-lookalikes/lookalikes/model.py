"""The network, rebuilt for reading only, and its public weights.

`studio-softloss-20261023` by Priyank Aranke is a residual 3-D U-Net with 223 M
weights. It is the model of the First Letters submission of 28 October 2026.
This file follows the maker's model.py (MIT). None of the maker's programs is
run. The weights (CC BY-NC 4.0, 0.9 GB) are fetched from the maker's own release.
"""
import hashlib
import json
import math
import os
import urllib.request

import numpy as np
import torch
from torch.nn import functional as F

URL = ("https://github.com/priyankaranke/vesuvius-studio-multiscroll-cpt/releases/download/"
       "studio-softloss-20261023/studio-softloss-20261023-ema.safetensors")
SHA256 = "96b326286e38de99047f7cab36170c53749a18d5f43e5fde0c7c20f2980b0e90"
BLOCKS_DOWN, BLOCKS_UP = [2, 3, 4, 5, 6], [3, 3, 2, 2]


def get_weights(path):
    """Download the weights if they aren't there, and check that they are the right ones."""
    if not os.path.exists(path):
        print("fetching 0.9 GB from the maker's release ...", flush=True)
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        urllib.request.urlretrieve(URL, path + ".part")
        os.replace(path + ".part", path)
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(1 << 24):
            h.update(block)
    if h.hexdigest() != SHA256:
        raise SystemExit(f"{path} is not the file this report is about")
    return path


def load(path):
    """A safetensors file: 8 bytes length, a JSON list, raw numbers."""
    with open(path, "rb") as f:
        n = int.from_bytes(f.read(8), "little")
        head = json.loads(f.read(n))
    head.pop("__metadata__", None)
    raw = np.memmap(path, np.uint8, "r", 8 + n)
    return {k: torch.from_numpy(np.array(raw[slice(*h["data_offsets"])]).view(np.float32).reshape(h["shape"]))
            for k, h in head.items()}


def network(x, S):
    """x [batch, 1, 16, h, w], greys 0 to 1 -> log odds of ink [batch, h, w]"""
    def norm(x, k):
        return F.group_norm(x, math.gcd(32, x.shape[1]), S[k + ".weight"], S[k + ".bias"])

    def block(x, k):
        y = F.conv3d(F.silu(norm(x, k + ".branch.0")), S[k + ".branch.2.weight"], padding=1)
        return x + F.conv3d(F.silu(norm(y, k + ".branch.3")), S[k + ".branch.6.weight"], padding=1)

    x = F.conv3d(x, S["stem.weight"], padding=1)
    kept = []
    for i, n in enumerate(BLOCKS_DOWN):
        for j in range(n):
            x = block(x, f"enc.{i}.{j}")
        if i < 4:
            kept.append(x)
            x = F.conv3d(F.silu(norm(x, f"down.{i}.0")), S[f"down.{i}.2.weight"], padding=1, stride=(1 if i == 0 else 2, 2, 2))
    for j, n in enumerate(BLOCKS_UP):
        k = kept[3 - j]
        x = F.conv3d(F.interpolate(x, size=k.shape[2:], mode="trilinear", align_corners=False), S[f"up.{j}.weight"])
        x = torch.cat([x, k], 1)
        x = F.conv3d(F.silu(norm(x, f"fuse.{j}.0")), S[f"fuse.{j}.2.weight"])
        for m in range(n):
            x = block(x, f"dec.{j}.{m}")
    x = F.conv3d(F.silu(norm(x, "head.0")), S["head.2.weight"], S["head.2.bias"])[:, 0]
    return (x * S["depth_logits"].softmax(0).view(1, 16, 1, 1)).sum(1)


def ask(crops, S):
    """uint8 [n, 16, 128, 128], written side towards high layers -> chance of ink [n, 96, 96] of the inner part"""
    out = []
    with torch.inference_mode():
        for c in crops:
            q = torch.from_numpy(np.ascontiguousarray(c)[None, None]).float().clamp_(0, 200).div_(255)
            out.append(torch.sigmoid(network(q, S))[0, 16:112, 16:112].numpy())
    return np.stack(out)

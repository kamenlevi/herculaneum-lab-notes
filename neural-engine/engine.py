"""Builds the same net for the Neural Engine of an Apple Silicon Mac, step by step with coremltools, in 16 bit numbers.

What made it work:
  * the 16 layers lie side by side as channels, and a 3-D filter becomes one flat filter a layer;
  * every norm divides by the group's usual spread first (measured on a few windows), so that squares stay inside 16 bit;
  * SiLU is written out as x / (1 + e^-x) instead of using the built-in one.
"""
import contextlib
import io
import logging
import math

logging.getLogger("coremltools").setLevel(logging.ERROR)

import coremltools as ct
import numpy as np
from coremltools.converters.mil import Builder as mb
from coremltools.converters.mil.mil import types

from net import DEC, ENC, LAYERS

f16 = np.float16


def program(W, spread, side=128):
    far = []  # the largest numbers inside the norms: their squares must stay under 65,504
    flat = lambda k: np.asarray(W[k]).transpose(0, 2, 1, 3, 4).reshape(np.asarray(W[k]).shape[0], -1, 3, 3).astype(f16)

    def cut(v, a, b, l):
        return mb.slice_by_index(x=v, begin=[0, a, 0, 0], end=[1, b, side >> l, side >> l])

    def rows(v, l, C):
        return [cut(v, n * C, (n + 1) * C, l) for n in range(LAYERS[l])]

    def conv3(v, w, l, C, out_level=None):
        """[1, D C, h, h] -> [1, D' O, h', h']; a layer of zeros stands before the first and after the last"""
        o = l if out_level is None else out_level
        step = LAYERS[l] // LAYERS[o]
        zero = np.zeros((1, C, side >> l, side >> l), f16)
        p = mb.concat(values=[zero, v, zero], axis=1)
        kw = {} if o == l else dict(strides=[2, 2])
        return mb.concat(values=[mb.conv(x=cut(p, n * C, (n + 3) * C, l), weight=w, pad_type="custom", pad=[1] * 4, **kw)
                                 for n in range(0, LAYERS[l], step)], axis=1)

    def conv1(v, k, l, C, bias=None):
        kw = {} if bias is None else dict(bias=np.asarray(W[bias]).astype(f16))
        w = np.asarray(W[k])[:, :, 0].astype(f16)
        return mb.concat(values=[mb.conv(x=t, weight=w, **kw) for t in rows(v, l, C)], axis=1)

    def norm(v, k, l, C):
        D, g = LAYERS[l], math.gcd(32, C)
        s, w, b = 1 / spread[k].astype(np.float64), np.asarray(W[k + ".weight"]), np.asarray(W[k + ".bias"])
        of = np.tile(np.arange(C) // (C // g), D)  # the group of every channel
        gather, spreadout = np.zeros((g, D * C, 1, 1)), np.zeros((D * C, g, 1, 1), f16)
        gather[of, np.arange(D * C)], spreadout[np.arange(D * C), of] = g / (D * C), 1
        mean = lambda z: mb.conv(x=mb.reduce_mean(x=z, axes=[2, 3], keep_dims=True), weight=gather.astype(f16))
        wide = lambda z: mb.conv(x=z, weight=spreadout)
        each = lambda z: np.tile(z, D).reshape(1, -1, 1, 1).astype(f16)
        d = mb.mul(x=mb.sub(x=v, y=wide(mean(v))), y=s[of].reshape(1, -1, 1, 1).astype(f16))
        far.append(mb.reduce_max(x=mb.abs(x=d), axes=[1, 2, 3], keep_dims=True))
        eps = np.maximum(1e-5 * s ** 2, 6.2e-5).reshape(1, -1, 1, 1).astype(f16)
        a = mb.rsqrt(x=mb.add(x=mean(mb.mul(x=d, y=d)), y=eps), epsilon=f16(0))
        return mb.add(x=mb.mul(x=d, y=mb.mul(x=wide(a), y=each(w))), y=each(b))

    def silu(v):
        e = mb.exp(x=mb.mul(x=mb.maximum(x=v, y=f16(-11)), y=f16(-1)))
        return mb.mul(x=v, y=mb.inverse(x=mb.add(x=e, y=f16(1)), epsilon=f16(0)))

    def block(v, k, l, C):
        y = conv3(silu(norm(v, k + ".branch.0", l, C)), flat(k + ".branch.2.weight"), l, C)
        return mb.add(x=v, y=conv3(silu(norm(y, k + ".branch.3", l, C)), flat(k + ".branch.6.weight"), l, C))

    def double(v, l, C):
        """level l -> l - 1: bilinear doubling as a fixed 4 x 4 filter; edge px are made good, since zeros lie outside"""
        h, t = side >> l, np.array([.25, .75, .75, .25])
        ker = np.tile(np.outer(t, t).astype(f16), (C, 1, 1, 1))
        e = np.ones(2 * h)
        e[0] = e[-1] = 4 / 3
        q = [mb.mul(x=mb.conv_transpose(x=r, weight=ker, strides=[2, 2], pad_type="custom", pad=[1] * 4, groups=C),
                    y=np.outer(e, e)[None, None].astype(f16)) for r in rows(v, l, C)]
        D = LAYERS[l]
        if LAYERS[l - 1] == D:
            return mb.concat(values=q, axis=1)
        mix = lambda a, b: q[a] if not 0 <= b < D else mb.add(x=mb.mul(x=q[a], y=f16(.75)), y=mb.mul(x=q[b], y=f16(.25)))
        return mb.concat(values=[m for n in range(D) for m in (mix(n, n - 1), mix(n, n + 1))], axis=1)

    def body(x):
        width = [np.asarray(W[f"enc.{i}.0.branch.0.weight"]).shape[0] for i in range(5)]
        v, keep = conv3(x, (flat("stem.weight").astype(np.float32) / 255).astype(f16), 0, 1), []
        for i, C in enumerate(width):
            for n in range(ENC[i]):
                v = block(v, f"enc.{i}.{n}", i, C)
            if i < 4:
                keep.append(v)
                v = conv3(silu(norm(v, f"down.{i}.0", i, C)), flat(f"down.{i}.2.weight"), i, C, i + 1)
        for j, i in enumerate(range(3, -1, -1)):
            C = width[i]
            v = double(conv1(v, f"up.{j}.weight", i + 1, width[i + 1]), i + 1, C)  # 1 x 1 filter first: same sum, less work
            v = mb.concat(values=[t for p in zip(rows(v, i, C), rows(keep[i], i, C)) for t in p], axis=1)
            v = conv1(silu(norm(v, f"fuse.{j}.0", i, 2 * C)), f"fuse.{j}.2.weight", i, 2 * C)
            for n in range(DEC[j]):
                v = block(v, f"dec.{j}.{n}", i, C)
        v = conv1(silu(norm(v, "head.0", 0, width[0])), "head.2.weight", 0, width[0], "head.2.bias")
        p = np.asarray(W["depth_logits"]).astype(np.float64).reshape(-1)
        p = np.exp(p - p.max())
        y = mb.conv(x=v, weight=(p / p.sum()).reshape(1, 16, 1, 1).astype(f16), name="y")
        return y, mb.reduce_max(x=mb.concat(values=far, axis=1), axes=[1], keep_dims=True, name="far")

    spec = [mb.TensorSpec(shape=(1, 16, side, side), dtype=types.fp16)]
    return mb.program(input_specs=spec, opset_version=ct.target.macOS15)(body)


def build(W, spread, path, side=128):
    p = program(W, spread, side)
    with contextlib.redirect_stderr(io.StringIO()):  # no progress bars; errors still come through
        m = ct.convert(p, convert_to="mlprogram", compute_precision=ct.precision.FLOAT16,
                       minimum_deployment_target=ct.target.macOS15, compute_units=ct.ComputeUnit.CPU_AND_NE, skip_model_load=True)
    m.save(str(path))


class Engine:
    """engine(window) -> log odds in 32 bit, or None where 16 bit was not enough"""

    def __init__(self, path, units="ne"):
        u = dict(ne=ct.ComputeUnit.CPU_AND_NE, cpu=ct.ComputeUnit.CPU_ONLY)[units]
        self.model = ct.models.MLModel(str(path), compute_units=u)

    def __call__(self, window):
        o = self.model.predict({"x": np.minimum(window, 200)[None].astype(f16)})
        y, far = np.asarray(o["y"])[0, 0].astype(np.float32), float(np.ravel(o["far"])[0])
        return y if np.isfinite(y).all() and far <= 255 else None

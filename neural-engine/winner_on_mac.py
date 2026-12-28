"""Runs the PHerc 0211 First Letters winner's public ink net on the Neural Engine of a Mac (Apple Silicon, macOS 15 or later).

    python winner_on_mac.py get     WEIGHTS                          loads the weights (893 MB) from the author's release, checks them
    python winner_on_mac.py build   WEIGHTS STACK NET.mlpackage      builds the net; STACK gives a few windows to set the 16 bit scales
    python winner_on_mac.py compare WEIGHTS STACK NET.mlpackage      engine against the ordinary run: speed and largest difference
    python winner_on_mac.py run     STACK NET.mlpackage MAP.npy      a whole ink map, chances 0 to 1
    python winner_on_mac.py tiny    FOLDER                           the same with a small random net, without any download

STACK: a surface volume, layers first, uint8: a .npy, a folder of .tif layers in order, or an OME-Zarr array (needs zarr).
The net wants 16 layers with the sheet in the middle and the written side as in the author's own input; --first picks the
first of the 16, --flip turns the order round. A wrong order gives a map that looks alive and means nothing.
"""
import argparse
import hashlib
import sys
import time
import urllib.request
from pathlib import Path

import numpy as np

import net


def load_stack(path, first=None, flip=False):
    p = Path(path)
    if p.suffix == ".npy":
        v = np.load(p, mmap_mode="r")
    elif p.is_dir() and sorted(p.glob("*.tif")):
        import tifffile
        v = np.stack([tifffile.imread(f) for f in sorted(p.glob("*.tif"))])
    else:
        import zarr
        v = zarr.open(str(p), mode="r")
        if not hasattr(v, "shape"):
            v = v["0"]
    if len(v.shape) != 3 or v.shape[0] < 16 or v.dtype != np.uint8:
        raise SystemExit(f"{path}: expected uint8 [16 or more layers, height, width], got {v.dtype} {v.shape}")
    a = (v.shape[0] - 16) // 2 if first is None else first
    if not 0 <= a <= v.shape[0] - 16:
        raise SystemExit(f"--first {a} leaves fewer than 16 of the {v.shape[0]} layers")
    v = np.asarray(v[a:a + 16])
    return v[::-1].copy() if flip else v


def pick(stack, n, seed):
    """n windows of 128 px, papyrus on at least half of their px"""
    h, w = stack.shape[1:]
    if min(h, w) < 128:
        raise SystemExit("the stack must be at least 128 px high and wide")
    g, out = np.random.default_rng(seed), []
    for _ in range(200 * n):
        y, x = int(g.integers(0, h - 127)), int(g.integers(0, w - 127))
        q = stack[:, y:y + 128, x:x + 128]
        if (q > 0).any(0).mean() >= .5:
            out.append(np.array(q))
        if len(out) == n:
            return out
    raise SystemExit(f"found only {len(out)} of {n} windows with papyrus")


def get(a):
    p = Path(a.weights)
    if not net.usable(p):
        print("loading", net.URL)
        part = p.with_name(p.name + ".part")
        urllib.request.urlretrieve(net.URL, part)
        part.rename(p)
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(1 << 22):
            h.update(b)
    if h.hexdigest() != net.SHA256:
        raise SystemExit(f"{p}: the check sum is not the author's; delete the file and load it again")
    print(p, "is the author's file")


def build(a):
    import engine
    W = net.Weights(a.weights)
    t = time.time()
    engine.build(W, net.spreads(pick(load_stack(a.stack, a.first, a.flip), a.windows, 7), W), a.net)
    print(f"built {a.net} in {time.time() - t:.0f} s")


def show(windows, W, model):
    chance = lambda y: 1 / (1 + np.exp(-y[16:112, 16:112].astype(np.float64)))
    model(windows[0])  # the first call loads the net
    gaps, rs, te, tt, none = [], [], [], [], 0
    for v in windows:
        t = time.perf_counter()
        y = model(v)
        te.append(time.perf_counter() - t)
        t = time.perf_counter()
        z = net.log_odds(v, W)
        tt.append(time.perf_counter() - t)
        if y is None:
            none += 1
            continue
        p, q = chance(y), chance(z)
        gaps.append(abs(p - q).max())
        rs.append(np.corrcoef(y[16:112, 16:112].ravel(), z[16:112, 16:112].ravel())[0, 1])
    print(f"{len(windows)} windows, {none} without an answer (16 bit was not enough)")
    if gaps:
        print(f"largest difference of a chance {max(gaps):.4f} (middle window {np.median(gaps):.4f}); lowest agreement r {min(rs):.6f}")
    print(f"seconds a window: engine {np.median(te):.3f}, PyTorch on {net.torch.get_num_threads()} processor thread(s) {np.median(tt):.2f}")
    return gaps


def compare(a):
    import engine
    show(pick(load_stack(a.stack, a.first, a.flip), a.windows, 11), net.Weights(a.weights), engine.Engine(a.net))


def run(a):
    import engine
    V, model = load_stack(a.stack, a.first, a.flip), engine.Engine(a.net)
    h, w = V.shape[1:]
    k = .5 - .5 * np.cos(2 * np.pi * (np.arange(96) + .5) / 96)
    k = np.outer(k, k).astype(np.float32)
    P = np.pad(V, ((0, 0), (16, 112), (16, 112)), mode="reflect" if min(h, w) > 112 else "symmetric")
    s, g, lost = np.zeros((h, w), np.float32), np.zeros((h, w), np.float32), 0
    starts = lambda n: sorted({*range(0, n, 64), max(n - 96, 0)})
    for y in starts(h):
        for x in starts(w):
            v = P[:, y:y + 128, x:x + 128]
            if not v[:, 16:112, 16:112].any():
                continue
            o = model(v)
            if o is None:
                lost += 1
                continue
            hh, ww = min(96, h - y), min(96, w - x)
            s[y:y + hh, x:x + ww] += (1 / (1 + np.exp(-o[16:112, 16:112])))[:hh, :ww] * k[:hh, :ww]
            g[y:y + hh, x:x + ww] += k[:hh, :ww]
    out = np.where((g > 0) & V.any(0), s / np.maximum(g, 1e-12), np.nan)
    np.save(a.map, out.astype(np.float32))
    print(f"{a.map}: {h} x {w} px, {np.isfinite(out).mean():.0%} with an answer, {lost} windows lost to 16 bit; nan = no answer")


def tiny(a):
    import engine
    folder = Path(a.folder)
    folder.mkdir(parents=True, exist_ok=True)
    g = np.random.default_rng(3)
    base = g.normal(size=(16, 40, 40)).repeat(8, 1).repeat(8, 2)
    stack = np.clip(100 + 25 * base + 10 * g.normal(size=base.shape), 1, 255).astype(np.uint8)
    np.save(folder / "stack.npy", stack)
    W = net.random_weights()
    engine.build(W, net.spreads(pick(stack, 2, 7), W), folder / "tiny.mlpackage")
    gaps = show(pick(stack, a.windows, 11), W, engine.Engine(folder / "tiny.mlpackage", a.units))
    if not gaps or max(gaps) > .02:
        raise SystemExit("the engine's answers are too far from the ordinary run")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(required=True)
    for f, names, n in ((get, ["weights"], 0), (build, ["weights", "stack", "net"], 6), (compare, ["weights", "stack", "net"], 8),
                        (run, ["stack", "net", "map"], 0), (tiny, ["folder"], 2)):
        q = sub.add_parser(f.__name__)
        for a in names:
            q.add_argument(a)
        if n:
            q.add_argument("--windows", type=int, default=n)
        if "stack" in names:
            q.add_argument("--first", type=int, help="first of the 16 layers (default: the middle 16)")
            q.add_argument("--flip", action="store_true", help="turn the order of the layers round")
        if f is tiny:
            q.add_argument("--units", choices=("ne", "cpu"), default="ne", help="cpu: Core ML on the processor")
        q.set_defaults(run=f)
    a = p.parse_args(argv)
    a.run(a)


if __name__ == "__main__":
    sys.exit(main())

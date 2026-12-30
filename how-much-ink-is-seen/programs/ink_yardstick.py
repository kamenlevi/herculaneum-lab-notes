"""ink_yardstick.py: how much of the ink, and how many letter-sized pieces of it, does an ink map show?

It holds the ink map of a coarse scan against a "truth" map of the same papyrus, for instance the public ink map of a finer scan. "Ink" is then what another network marks on that finer scan.

    python ink_yardstick.py WINDOWS MAP.npy [--move 8 8] [--false 5] [--out scores.json]
    python ink_yardstick.py --example                 two made-up windows, no data needed

WINDOWS is a folder that holds one folder for each window, and in each of these:
    truth.npy     the truth map, 0 to 255, brought to the pixels of the coarse scan
    papyrus.npy   true where there is papyrus
    MAP.npy       the ink map to be measured (.npy, .png or .tif), 0 to 1 or 0 to 255, same size

What is counted in each window (a rim of 72 px is left out):
    ink           truth map 128 or more
    bare papyrus  truth map 64 or less, and at least 8 px away from anything of 64 or more
    
                  and a map that only guesses shows 5 % of the ink
    ink area      share of the ink pixels above the threshold
    piece         a connected piece of ink, cut by a grid of 192 px (1.8 mm at 9.4 um a px). That is about the size of a Greek letter,
                  but it is no letter: a cell can hold part of one, or parts of two. Pieces with under 150 px of ink, or under
                  20 px of middle line, are left out
    seen          70 % or more of the piece's middle line has a mark within 2 px
    by luck       the same after all marks were pushed aside by 397 and 211 px

Truth maps drawn on a finer scan often lie 7 to 9 px too far down and right. --move DOWN RIGHT moves the ink map onto them.
The threshold needs the truth. On a scroll without a truth map you have to choose it in another way.

Needs numpy, scipy, opencv-python-headless. MIT licence.
"""
import argparse, glob, json, os
import cv2, numpy as np
from scipy import ndimage as ndi

GRID, RIM, LUCK = 192, 72, (397, 211)


def moved(m, down, right):
    """The map moved down and right by whole pixels; what comes in from outside is 'not known' (nan)."""
    out = np.full_like(m, np.nan); h, w = m.shape
    out[max(down, 0):h + min(down, 0), max(right, 0):w + min(right, 0)] = m[max(-down, 0):h - max(down, 0), max(-right, 0):w - max(right, 0)]
    return out


def measure(ink_map, truth, papyrus, move=(8, 8), false=5, rim=RIM):
    m = ink_map.astype(np.float32); m = m[..., 0] if m.ndim == 3 else m; m = m / 255 if m.max() > 1.5 else m
    m = moved(cv2.GaussianBlur(m, (0, 0), 1.5), *move); truth = truth.astype(np.float32)
    inner = np.zeros(truth.shape, bool); inner[rim:-rim, rim:-rim] = True
    use = papyrus.astype(bool) & inner & np.isfinite(m)
    ink = (truth >= 128) & use
    bare = (truth <= 64) & (ndi.distance_transform_edt(truth < 64) >= 8) & use
    if ink.sum() < 500 or bare.sum() < 5000: return None                     # too little to count
    marked = np.nan_to_num(m, nan=-1) > np.percentile(m[bare], 100 - false)

    # connected ink, cut by the grid; each letter-sized piece gets a number of its own
    blob, _ = ndi.label(ndi.binary_closing(ink, iterations=3) & ink)
    row, col = np.indices(truth.shape) // GRID
    piece = np.where(blob > 0, blob.astype(np.int64) * 10**6 + row * 1000 + col, 0)
    # the middle line of the strokes: ink pixels that lie deeper in the ink than their neighbours
    depth = ndi.distance_transform_edt(ink); line = ink & (depth >= ndi.maximum_filter(depth, 3)) & (depth >= 1)
    near = ndi.maximum_filter(marked, 5); luck = np.roll(near, LUCK, (0, 1))

    names, which = np.unique(piece[ink], return_inverse=True); at = np.searchsorted(names, piece[line])
    count = lambda x=None: np.bincount(at, weights=x, minlength=len(names))
    n_ink, n_line = np.bincount(which), count()
    keep = np.flatnonzero((names > 0) & (n_ink >= 150) & (n_line >= 20))
    values = truth[ink]
    return dict(ink_area=float(marked[ink].mean()), false_marks=float(marked[bare].mean()),
                pieces=[dict(strokes_marked=float(count(near[line].astype(float))[i] / n_line[i]), by_luck=float(count(luck[line].astype(float))[i] / n_line[i]),
                              strength=float(np.median(values[which == i]))) for i in keep])


def report(windows):
    L = [x for w in windows for x in w['pieces']]; share = lambda key: sum(x[key] >= .7 for x in L)
    print(f"{len(windows)} windows. Ink area shown: {100 * np.mean([w['ink_area'] for w in windows]):.1f} % (mean of the windows; guessing gives {100 * np.mean([w['false_marks'] for w in windows]):.0f} %)")
    if L: print(f"Letter-sized pieces seen: {share('strokes_marked')} of {len(L)}. By luck: {share('by_luck')}. Missed whole (under .10 marked): {sum(x['strokes_marked'] < .1 for x in L)}. "
                f"Nearly whole (.80 or more): {sum(x['strokes_marked'] >= .8 for x in L)}")


def made_up(seed, size=1024):
    """A made-up window: strokes of different strength, and a map that sees the strong ones better than the faint ones."""
    r = np.random.default_rng(seed); truth = r.uniform(0, 40, (size, size)).astype(np.float32); seen = np.zeros((size, size), np.float32)
    for y in range(150, size - 150, 170):
        for x in range(150, size - 150, 150):
            s = np.zeros((size, size), np.uint8); value = r.uniform(130, 255); c = np.array([x, y])
            for _ in range(3): cv2.line(s, tuple(map(int, c + r.integers(-45, 46, 2))), tuple(map(int, c + r.integers(-45, 46, 2))), 1, int(r.integers(6, 14)))
            truth[s > 0] = value; seen[s > 0] = max(0, (value - 120) / 135 + r.normal(0, .35))
    clean = cv2.GaussianBlur(seen, (0, 0), 3) + cv2.GaussianBlur(r.normal(0, 1, seen.shape).astype(np.float32), (0, 0), 4) * 1.5
    return np.clip(moved(clean, -8, -8), 0, 1), truth, np.ones(truth.shape, bool)


if __name__ == '__main__':
    A = argparse.ArgumentParser(description='Holds an ink map against a truth map: ink area, and letter-sized pieces seen.')
    A.add_argument('windows', nargs='?'); A.add_argument('map', nargs='?'); A.add_argument('--move', nargs=2, type=int, default=(8, 8), metavar=('DOWN', 'RIGHT'))
    A.add_argument('--false', type=float, default=5, help='false marks on bare papyrus, in percent'); A.add_argument('--out'); A.add_argument('--example', action='store_true'); a = A.parse_args()
    if a.example: report([measure(*made_up(s)) for s in (1, 2)]); raise SystemExit
    if not a.map: A.error('give the folder of windows and the name of the map, or --example')
    read = lambda p: np.load(p) if p.endswith('.npy') else cv2.imread(p, cv2.IMREAD_UNCHANGED); done = {}
    for d in sorted(glob.glob(os.path.join(a.windows, '*', ''))):
        if os.path.exists(d + a.map):
            r = measure(read(d + a.map), np.load(d + 'truth.npy'), np.load(d + 'papyrus.npy'), a.move, a.false)
            if r: done[os.path.basename(d[:-1])] = r
    if not done: raise SystemExit('no window with enough ink and enough bare papyrus was found')
    report(list(done.values()))
    if a.out: json.dump(done, open(a.out, 'w'), indent=1)

"""blind-check: does an ink map look like writing to somebody who doesn't know what they are looking at?

It mixes squares of the map you ask about with squares where the answer is known, hands
each judge the pile in another order, and counts the marks.

    python blind_check.py deal  squares.tsv OUT        makes the sheets, the empty answer files and the key
    python blind_check.py count OUT                    reads the filled answer files and prints the table

squares.tsv has a header line and these columns, separated by tabs:
    kind    front      the map you ask about
            back       the SAME squares read with the layers in the opposite order, so no front writing can be there
            bare       papyrus known to carry no writing (from another place or another scroll)
            known      places where writing has been read before
            dark       places where the map is quiet; they catch a judge who marks everything
    sheet   name of the surface the square was cut from (squares of one sheet are counted together)
    square  name of the square; a front and its back carry the same name
    file    the map, a .npy or an image, relative to squares.tsv
    y, x    upper left corner of the square, in px of the map

A judge may be a person or an AI model. Nobody who saw the key may judge.
"""
import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

KINDS = ("front", "back", "bare", "known", "dark")
GRID = (4, 3)  # squares across and down on one sheet
TEXT = """Every sheet shows {n} numbered squares cut from ink maps of carbonised papyrus. Dark = the program answered 'ink'.
Give each square a whole number from 0 to 10:
   0   nothing, or spots without any order
   5   perhaps strokes
  10   strokes of letters, no doubt
Some squares carry writing for certain and some carry none for certain. You are not told which, nor how many.
Judge each square by itself. Write the number in the column 'mark' of {file}. Leave no line empty.
"""


def load_map(path):
    if path.suffix == ".npy":
        a = np.load(path, mmap_mode="r")
    else:
        Image.MAX_IMAGE_PIXELS = None
        a = np.asarray(Image.open(path))
    if a.ndim != 2:
        raise SystemExit(f"{path}: a map must have two dimensions, this one has {a.ndim}")
    return a


def read_squares(tsv):
    rows = list(csv.DictReader(open(tsv, newline=""), delimiter="\t"))
    for i, r in enumerate(rows, 2):
        if r["kind"] not in KINDS:
            raise SystemExit(f"{tsv} line {i}: kind '{r['kind']}' is not one of {', '.join(KINDS)}")
        r["y"], r["x"] = int(r["y"]), int(r["x"])
    fronts = [(r["sheet"], r["square"]) for r in rows if r["kind"] == "front"]
    backs = [(r["sheet"], r["square"]) for r in rows if r["kind"] == "back"]
    if sorted(fronts) != sorted(backs) or len(set(fronts)) != len(fronts):
        raise SystemExit("every front needs exactly one back with the same sheet and square name")
    for kind, least in (("front", 1), ("bare", 1), ("known", 3), ("dark", 3)):
        if sum(r["kind"] == kind for r in rows) < least:
            raise SystemExit(f"at least {least} squares of kind '{kind}' are needed")
    return rows


def deal(args):
    tsv, out = Path(args.squares), Path(args.out)
    rows = read_squares(tsv)
    if (out / "key.json").exists():
        raise SystemExit(f"{out} already holds a deal; take a new folder")
    out.mkdir(parents=True, exist_ok=True)
    maps, tiles = {}, []
    for r in rows:
        m = maps.setdefault(r["file"], load_map(tsv.parent / r["file"]))
        q = np.asarray(m[r["y"]:r["y"] + args.size, r["x"]:r["x"] + args.size], np.float32)
        if q.shape != (args.size, args.size):
            raise SystemExit(f"{r['square']}: the square reaches over the edge of {r['file']}")
        tiles.append(q)
    # One grey scale for all maps: a scale of its own for each square would make quiet squares look lively.
    if args.range:
        lo, hi = args.range
    else:
        every = np.concatenate([t[::4, ::4].ravel() for t in tiles])
        lo, hi = np.percentile(every, [1, 99.5])
    if not hi > lo:
        raise SystemExit("all maps are flat, there is nothing to show")
    px = args.show
    pictures = [
        Image.fromarray((255 - 255 * np.clip((t - lo) / (hi - lo), 0, 1)).astype(np.uint8)).resize((px, px), Image.BILINEAR)
        for t in tiles
    ]
    rng = np.random.default_rng(args.seed)
    per, cell = GRID[0] * GRID[1], px + 26
    key = dict(seed=args.seed, grey=[float(lo), float(hi)], judges={}, squares=[
        {k: r[k] for k in ("kind", "sheet", "square", "file", "y", "x")} for r in rows])
    for j in range(1, args.judges + 1):
        order = rng.permutation(len(rows))
        folder = out / f"judge_{j}"
        folder.mkdir()
        for s in range(0, len(order), per):
            page = Image.new("L", (GRID[0] * cell + 10, GRID[1] * (cell + 14) + 10), 255)
            pen = ImageDraw.Draw(page)
            for n, i in enumerate(order[s:s + per]):
                x, y = 18 + n % GRID[0] * cell, 24 + n // GRID[0] * (cell + 14)
                page.paste(pictures[i], (x, y))
                pen.rectangle([x - 1, y - 1, x + px, y + px], outline=120)
                pen.text((x, y - 14), str(s + n + 1), fill=0)
            page.save(folder / f"sheet_{s // per + 1:02d}.png")
        with open(folder / "answers.tsv", "w") as f:
            f.write("number\tmark\n" + "".join(f"{n + 1}\t\n" for n in range(len(order))))
        (folder / "READ_ME_FIRST.txt").write_text(TEXT.format(n=per, file="answers.tsv"))
        key["judges"][f"judge_{j}"] = [int(i) for i in order]
    (out / "key.json").write_text(json.dumps(key, indent=1))
    print(f"{len(rows)} squares for {args.judges} judges in {out}. Give each judge only their own folder, never key.json.")


def turn_sheets(leads, draws=200000, seed=1):
    """Chance of a sum this great if front and back of whole sheets were swapped by coin toss."""
    v = np.array(leads, np.float64)
    if len(v) <= 18:  # few sheets: every way of swapping
        signs = ((np.arange(2 ** len(v))[:, None] >> np.arange(len(v))) & 1) * 2 - 1
        return float((signs @ v >= v.sum() - 1e-9).mean())
    g, hit = np.random.default_rng(seed), 0
    for _ in range(draws // 5000):
        hit += int(((g.integers(0, 2, (5000, len(v))) * 2 - 1) @ v >= v.sum() - 1e-9).sum())
    return (1 + hit) / (1 + draws)


def swap_groups(a, b, draws=100000, seed=2):
    """a, b: lists of sheets, each a list of marks. Chance of a difference of the means this great if sheets fell into the groups by lot."""
    total = np.array([sum(s) for s in a + b], float)
    number = np.array([len(s) for s in a + b], float)
    base = np.r_[np.ones(len(a)), np.zeros(len(b))]
    lead = lambda p: (p @ total) / (p @ number) - ((1 - p) @ total) / ((1 - p) @ number)
    own, g, hit = float(lead(base[None])[0]), np.random.default_rng(seed), 0
    for _ in range(draws // 5000):
        hit += int((lead(g.permuted(np.tile(base, (5000, 1)), axis=1)) >= own - 1e-9).sum())
    return own, (1 + hit) / (1 + draws)


def summarise(rows, bar=6.0):
    """rows: list of (kind, sheet, square, mean mark). Returns the table and the two chances."""
    marks = {k: [r for r in rows if r[0] == k] for k in KINDS}
    out = {k: dict(marked=sum(r[3] >= bar - 1e-9 for r in v), of=len(v), mean=round(float(np.mean([r[3] for r in v])), 2) if v else None)
           for k, v in marks.items()}
    out["scale_holds"] = out["known"]["marked"] >= .75 * out["known"]["of"] and out["dark"]["marked"] <= .25 * out["dark"]["of"]
    if not out["scale_holds"]:
        return out
    back = {(r[1], r[2]): r[3] for r in marks["back"]}
    leads = {}
    for _, sheet, square, m in marks["front"]:
        leads[sheet] = leads.get(sheet, 0.0) + m - back[sheet, square]
    group = lambda v: [[r[3] for r in v if r[1] == s] for s in sorted({r[1] for r in v})]
    out["front_sheets_marked"] = [len({r[1] for r in marks["front"] if r[3] >= bar - 1e-9}), len(leads)]
    out["chance_front_against_back"] = turn_sheets(list(leads.values()))
    out["front_above_bare"], out["chance_front_above_bare"] = swap_groups(group(marks["front"]), group(marks["bare"]))
    return out


def count(args):
    out = Path(args.out)
    key = json.loads((out / "key.json").read_text())
    marks = [[] for _ in key["squares"]]
    for judge, order in key["judges"].items():
        given = {int(r["number"]): r["mark"] for r in csv.DictReader(open(out / judge / "answers.tsv", newline=""), delimiter="\t")}
        for n, i in enumerate(order, 1):
            try:
                m = int(given[n])
                if not 0 <= m <= 10:
                    raise ValueError
            except (KeyError, ValueError, TypeError):
                raise SystemExit(f"{judge}: square {n} has no whole mark from 0 to 10; nothing is counted before all marks stand")
            marks[i].append(m)
    o = summarise([(q["kind"], q["sheet"], q["square"], float(np.mean(m))) for q, m in zip(key["squares"], marks)], args.bar)
    print(f"{'kind':8}{'marked ' + format(args.bar, 'g') + '+':>12}{'of':>5}{'mean':>7}")
    for k in KINDS:
        print(f"{k:8}{o[k]['marked']:>12}{o[k]['of']:>5}{o[k]['mean'] if o[k]['mean'] is not None else '-':>7}")
    if not o["scale_holds"]:
        print("THE SCALE FAILS: too few known places were marked, or too many dark ones. This pile says nothing.")
    else:
        print(f"fronts marked on {o['front_sheets_marked'][0]} of {o['front_sheets_marked'][1]} sheets")
        print(f"front against its own back, whole sheets swapped: chance {o['chance_front_against_back']:.4f}")
        print(f"front above bare papyrus by {o['front_above_bare']:+.2f}: chance {o['chance_front_above_bare']:.4f}")
        print("A small chance is a first sign, not a finding. Repeat it on NEW squares before you tell anybody.")
    (out / "result.json").write_text(json.dumps(o, indent=1))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(required=True)
    d = sub.add_parser("deal", help="make the sheets")
    d.add_argument("squares")
    d.add_argument("out")
    d.add_argument("--size", type=int, default=512, help="side of a square in px of the map (default 512)")
    d.add_argument("--show", type=int, default=256, help="side of a square on the sheet (default 256)")
    d.add_argument("--judges", type=int, default=3)
    d.add_argument("--seed", type=int, default=1)
    d.add_argument("--range", type=float, nargs=2, metavar=("LOW", "HIGH"), help="grey range shared by all squares (default: 1 and 99.5 %% of all)")
    d.set_defaults(run=deal)
    c = sub.add_parser("count", help="count the answers")
    c.add_argument("out")
    c.add_argument("--bar", type=float, default=6.0, help="a square is 'marked' from this mean mark on (default 6)")
    c.set_defaults(run=count)
    a = p.parse_args(argv)
    a.run(a)


if __name__ == "__main__":
    sys.exit(main())

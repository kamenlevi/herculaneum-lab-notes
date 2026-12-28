"""label-shift: moves an ink label that was drawn on a finer scan back onto the ink of a coarser one.

    python label_shift.py IN.png OUT.png --label-um 2.399 --scan-um 9.362      by the rule
    python label_shift.py IN.png OUT.png --scroll 0139 --label-um 2.399        by our table (offsets.tsv)
    python label_shift.py --table                                              prints the table

IN is the label already brought to the size of the coarse scan's picture (one px = one px of its surface volume).
Two files come out: OUT, and OUT with '_known' before the ending: 255 where the moved label says something, 0 in the
strip at the edge that nobody labelled. Treat that strip as 'not known', never as 'no ink'.

The rule: the label lies 10 x (1 - fine / coarse) px too far DOWN and RIGHT (20 px a mesh node). If you made IN smaller
yourself with a resize that counts px centres (cv2.resize, PIL), give the factor with --shrunk, and half a px less
(times 1 - 1 / factor) is taken. The cause and the rule were first published by evilaliv3 on 22 October 2026:
https://github.com/ScrollPrize/villa/issues/2243
"""
import argparse
import csv
import sys
from pathlib import Path

import numpy as np
from PIL import Image

TABLE = Path(__file__).with_name("offsets.tsv")


def rule(label_um, scan_um, shrunk=1.0):
    """how many px the label lies down and right of the ink; below 0: up and left"""
    return 10 * (1 - label_um / scan_um) - .5 * (1 - 1 / shrunk)


def table():
    lines = [l for l in open(TABLE) if not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def look_up(scroll, label_um, shrunk=1.0):
    for r in table():
        if r["scroll"] == scroll and abs(float(r["label_um"]) - label_um) < .01:
            less = .5 * (1 - 1 / shrunk)
            return float(r["down_px"]) - less, float(r["right_px"]) - less
    have = ", ".join(f"{r['scroll']} from {r['label_um']} um" for r in table())
    raise SystemExit(f"no row for {scroll} from {label_um} um; the table has: {have}. Use the rule: --scan-um")


def move(label, down, right):
    """Takes the label from (y + down, x + right) to (y, x), whole px. Returns the moved label and where it is known."""
    dy, dx = int(round(down)), int(round(right))
    h, w = label.shape[:2]
    out = np.zeros_like(label)
    known = np.zeros((h, w), np.uint8)
    y0, y1, x0, x1 = max(0, -dy), min(h, h - dy), max(0, -dx), min(w, w - dx)
    if y1 > y0 and x1 > x0:
        out[y0:y1, x0:x1] = label[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
        known[y0:y1, x0:x1] = 255
    return out, known


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("label", nargs="?")
    p.add_argument("out", nargs="?")
    p.add_argument("--label-um", type=float, help="px size of the scan the label was drawn on")
    p.add_argument("--scan-um", type=float, help="px size of the scan you train on")
    p.add_argument("--scroll", help="take the measured numbers of this scroll, e.g. 0139")
    p.add_argument("--shrunk", type=float, default=1.0, help="factor by which you made the label smaller with cv2 or PIL (default 1: not at all)")
    p.add_argument("--table", action="store_true")
    a = p.parse_args(argv)
    if a.table:
        print(open(TABLE).read(), end="")
        return
    if not (a.label and a.out and a.label_um and (a.scroll or a.scan_um)):
        p.error("needed: IN, OUT, --label-um and either --scan-um or --scroll")
    if a.shrunk < 1:
        p.error("--shrunk is 1 or more")
    down, right = look_up(a.scroll, a.label_um, a.shrunk) if a.scroll else (rule(a.label_um, a.scan_um, a.shrunk),) * 2
    Image.MAX_IMAGE_PIXELS = None
    label = np.asarray(Image.open(a.label))
    moved, known = move(label, down, right)
    out = Path(a.out)
    Image.fromarray(moved).save(out)
    Image.fromarray(known).save(out.with_name(out.stem + "_known" + out.suffix))
    print(f"the label lay {down:.2f} px down and {right:.2f} px right of the ink; moved {round(down)} up, {round(right)} left")


if __name__ == "__main__":
    sys.exit(main())

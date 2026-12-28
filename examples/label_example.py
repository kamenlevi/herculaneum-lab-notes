"""Draws a made-up label, puts it 7 px too far down and right (the fault of a 2.399 um label on a 9.362 um scan), and moves it back.

    python examples/label_example.py OUT
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "label-shift"))
import label_shift  # noqa: E402


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    ink = Image.new("L", (200, 160), 0)
    pen = ImageDraw.Draw(ink)
    for x in (30, 80, 130):
        pen.line([x, 40, x + 25, 110], fill=255, width=8)
        pen.line([x + 25, 40, x, 110], fill=255, width=8)
    ink = np.asarray(ink)
    crooked = np.zeros_like(ink)
    crooked[7:, 7:] = ink[:-7, :-7]
    Image.fromarray(crooked).save(out / "label.png")
    label_shift.main([str(out / "label.png"), str(out / "moved.png"), "--label-um", "2.399", "--scan-um", "9.362"])
    moved = np.asarray(Image.open(out / "moved.png"))
    share = lambda a: ((a > 0) & (ink > 0)).sum() / (ink > 0).sum()
    print(f"ink px that the label covers: {share(crooked):.0%} before, {share(moved):.0%} after")


if __name__ == "__main__":
    main(*sys.argv[1:])

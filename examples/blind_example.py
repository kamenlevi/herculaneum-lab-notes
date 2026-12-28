"""Makes made-up ink maps, deals them to three toy judges and counts. Everything here is drawn by this program; no scroll is shown.

    python examples/blind_example.py OUT [written|empty]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "blind-check"))
import blind_check  # noqa: E402

SIZE = 128


def papyrus(g, loud=.25):
    a = Image.fromarray(g.normal(size=(SIZE // 8, SIZE // 8)).astype(np.float32)).resize((SIZE, SIZE), Image.BICUBIC)
    return np.clip(.15 + loud * .3 * np.asarray(a), 0, 1)


def strokes(g):
    m = Image.new("L", (SIZE, SIZE), 0)
    pen = ImageDraw.Draw(m)
    for row in range(2):
        for col in range(3):
            x, y = 10 + col * 40, 14 + row * 58
            for _ in range(3):
                p = g.integers(0, 30, 4)
                pen.line([x + p[0], y + p[1], x + p[2], y + p[3]], fill=255, width=5)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255


def toy_judge(picture, g):
    """no judge at all: counts very dark px and adds a little chance"""
    dark = (np.asarray(picture, np.float32) < 130).mean()
    return int(np.clip(round(110 * dark + g.normal(0, .8)), 0, 10))


def main(out, story="written"):
    out, g = Path(out), np.random.default_rng(4)
    (out / "maps").mkdir(parents=True, exist_ok=True)
    rows = ["kind\tsheet\tsquare\tfile\ty\tx"]

    def add(kind, sheet, square, a):
        f = f"maps/{square}_{kind}.npy"
        np.save(out / f, a.astype(np.float32))
        rows.append(f"{kind}\t{sheet}\t{square}\t{f}\t0\t0")

    for i in range(20):
        a = papyrus(g)
        if story == "written" and i % 2 == 0:
            a = np.maximum(a, .8 * strokes(g))
        add("front", f"sheet{i // 2}", f"f{i:02d}", a)
        add("back", f"sheet{i // 2}", f"f{i:02d}", papyrus(g))
        add("bare", f"other{i // 2}", f"b{i:02d}", papyrus(g))
    for i in range(4):
        add("known", "k", f"k{i}", np.maximum(papyrus(g), .9 * strokes(g)))
        add("dark", "d", f"d{i}", papyrus(g, .1))
    (out / "squares.tsv").write_text("\n".join(rows) + "\n")
    pile = out / "pile"
    blind_check.main(["deal", str(out / "squares.tsv"), str(pile), "--size", str(SIZE), "--show", "128", "--range", "0", "1"])
    key = json.loads((pile / "key.json").read_text())
    lo, hi = key["grey"]
    for judge, order in key["judges"].items():
        lines = ["number\tmark"]
        for n, i in enumerate(order, 1):
            a = np.load(out / key["squares"][i]["file"])
            lines.append(f"{n}\t{toy_judge(255 - 255 * np.clip((a - lo) / (hi - lo), 0, 1), g)}")
        (pile / judge / "answers.tsv").write_text("\n".join(lines) + "\n")
    blind_check.main(["count", str(pile)])


if __name__ == "__main__":
    main(*sys.argv[1:])

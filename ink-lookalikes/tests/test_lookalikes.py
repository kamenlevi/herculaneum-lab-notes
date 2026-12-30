"""Run: python tests/test_lookalikes.py   (or: pytest)"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lookalikes import count, data  # noqa: E402


def test_the_counts_give_the_numbers_of_the_report():
    r = count.count()
    got = [round(float(v), 2) for v in (r["gap"][0], *(x[1][0] for x in r["smooth"] + r["skin"]))]
    assert got == [1.81, .77, 0, .51, .13, .8, .41, .02], got


def test_every_crop_has_its_answer():
    c, p = data.crops(), data.answers()
    assert len(c) == 180 and set(c) == set(p)
    assert all(v.shape == (16, 128, 128) and v.dtype == np.uint8 for v in c.values())


def test_smoothing_changes_only_the_place_of_the_stroke():
    c = data.crops()
    for n, arm in list(c):
        if arm not in ("evened_A", "evened_B"):
            continue
        same = (c[n, arm] == c[n, "bare" + arm[-2:]]).all(0)
        assert .2 < same.mean() < .95      # a part is changed, the rest keeps every byte


def test_answers_and_scores_agree():
    """a louder answer map must go with a higher score"""
    p, s = data.answers(), count.table()[0]
    a = np.array([p[n, k].mean() for n, k in p])
    b = np.array([s[k][n] for n, k in p])
    assert np.corrcoef(np.argsort(np.argsort(a)), np.argsort(np.argsort(b)))[0, 1] > .8


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
            print("PASS", name[5:].replace("_", " "))

"""The counts of the report, from data/scores.tsv.

A score is the network's mean answer (log odds of ink) over the pixels inside a
stroke's outline. All shares are parts of ONE GAP: the answer to a real stroke,
less the answer to the same stroke after its outer 25 um were exchanged for the
skin of bare papyrus from elsewhere."""
import csv
import os

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def table(column="inside"):
    """-> {arm: scores of the 13 places}, windows, bare hosts (A then B)"""
    with open(os.path.join(HERE, "data/scores.tsv")) as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    arms = {}
    for r in rows:
        arms.setdefault(r["arm"], []).append(float(r["inside"]) - (float(r["outside"]) if column == "inside less outside" else 0))
    first = lambda arm, k: np.array([r[k] for r in rows if r["arm"] == arm])
    hosts = np.r_[first("bare_A", "host"), first("bare_B", "host")]
    return {k: np.array(v) for k, v in arms.items()}, first("real", "window"), hosts


def share(x, gap, group, n=4000):
    """sum(x) / sum(gap), with a 95 % range: whole groups drawn again, widened for their small number"""
    r = np.random.default_rng(1)
    u = np.unique(group)
    at = [np.flatnonzero(group == g) for g in u]
    v = x.sum() / gap.sum()
    draws = []
    for _ in range(n):
        j = np.concatenate([at[i] for i in r.choice(len(u), len(u))])
        draws.append(x[j].sum() / gap[j].sum())
    lo, hi = np.percentile(draws, (2.5, 97.5))
    c = stats.t.ppf(.975, len(u) - 1) / 1.96 * np.sqrt(len(u) / (len(u) - 1))
    return v, v + c * (lo - v), v + c * (hi - v)


def count(column="inside"):
    a, window, host = table(column)
    strange = (a["real_strange_skin_A"] + a["real_strange_skin_B"]) / 2
    gap = a["real"] - strange

    def in_place(arm):
        return share((a[arm + "_A"] + a[arm + "_B"]) / 2 - strange, gap, window)

    def on_bare(arm, by_host=False):
        x, y = a[arm + "_A"] - a["bare_A"], a[arm + "_B"] - a["bare_B"]
        s = share((x + y) / 2, gap, window)
        if by_host:      # hosts drawn again as well; the wider range counts
            t = share(np.r_[x, y], np.r_[gap, gap], host)
            s = s[0], min(s[1], t[1]), max(s[2], t[2])
        return s

    return {
        "gap": share(gap, np.ones(len(gap)), window),
        "smooth": [("papyrus made wholly even, no ink", on_bare("evened", True)),
                   ("papyrus made as even as real ink leaves it, no ink", on_bare("evened_as_ink_does", True))],
        "skin": [("the stroke keeps only the RELIEF of its skin", in_place("ink_relief_only")),
                 ("the stroke keeps only the DENSITY of its skin", in_place("ink_density_only")),
                 ("the stroke gets a wholly EVEN skin, no ink", share(a["real_even_skin"] - strange, gap, window)),
                 ("ink's whole skin, laid on other bare papyrus", on_bare("ink_skin_on_bare")),
                 ("a bare skin, laid on other bare papyrus", on_bare("strange_skin_on_bare"))],
    }


def show(which):
    for column in ("inside", "inside less outside"):
        r = count(column)
        g = r["gap"]
        print(f"\ncounted {column} the outline; the gap is {g[0]:.2f} [{g[1]:.2f}, {g[2]:.2f}] log odds, {len(table()[1])} strokes")
        for name, (v, lo, hi) in r[which]:
            print(f"  {name:52s} {v:5.2f} [{lo:.2f}, {hi:.2f}] of the gap")

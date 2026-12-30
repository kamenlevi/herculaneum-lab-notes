"""Draw the two pictures of the README from the shipped data (needs matplotlib)."""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from lookalikes import count, data  # noqa: E402

C, P = data.crops(), data.answers()
ARMS = [("real", "real ink"), ("bare_A", "bare papyrus"), ("evened_A", "the same, made smooth\n(no ink)"),
        ("evened_as_ink_does_A", "as smooth as real ink\nleaves it (no ink)")]
PLACES = [n for n in range(13) if all((n, arm) in C for arm, _ in ARMS)][:5]      # the first five that are whole, not picked
fig, ax = plt.subplots(len(PLACES), 8, figsize=(13, 8.9), layout="constrained")
for r, n in enumerate(PLACES):
    for c, (arm, name) in enumerate(ARMS):
        a, b = ax[r, 2 * c], ax[r, 2 * c + 1]
        a.imshow(C[n, arm][7, 16:112, 16:112], cmap="gray", vmin=40, vmax=190)
        im = b.imshow(P[n, arm], cmap="magma", vmin=0, vmax=1)
        if r == 0:
            a.set_title(name, fontsize=10)
            b.set_title("network", fontsize=10)
    ax[r, 0].set_ylabel(f"place {n}")
for q in ax.ravel():
    q.set_xticks([]), q.set_yticks([])
fig.colorbar(im, ax=ax, shrink=.4, label="chance of ink, as the network says")
fig.savefig(os.path.join(HERE, "side_by_side.png"), dpi=110)

R = count.count()
rows = [("a real stroke", (1., 1., 1.))] + R["smooth"] + R["skin"]
fig, q = plt.subplots(figsize=(9, 3.4), layout="constrained")
for i, (name, (v, lo, hi)) in enumerate(rows):
    ink = "no ink" not in name and not name.startswith("a bare")
    col = "#B87400" if ink else "#0072B2"
    q.plot([lo, hi], [-i, -i], color=col, lw=2)
    q.plot(v, -i, "o", color=col, ms=8)
    q.text(1.25, -i, f"{v:.2f}", va="center")
q.set_yticks([-i for i in range(len(rows))], [n for n, _ in rows])
q.set_xlim(-.05, 1.35)
q.set_xlabel("share of what the skin of real ink is worth to the network")
q.set_title("orange: something of real ink is in it.   blue: no ink at all", loc="left", fontsize=9, color="#444444")
q.axvline(0, color="#999999", lw=.8)
q.spines[["top", "right", "left"]].set_visible(False)
q.tick_params(axis="y", length=0)
fig.savefig(os.path.join(HERE, "shares.png"), dpi=130)
print("wrote side_by_side.png, shares.png")

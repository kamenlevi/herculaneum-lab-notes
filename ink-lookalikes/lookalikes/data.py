"""The crops as the network read them, and what it answered."""
import os

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def crops():
    """-> {(place, arm): uint8 [16, 128, 128]}. Changed crops are stored as differences from the crop they came from."""
    z = np.load(os.path.join(HERE, "data/crops.npz"))
    names = dict((int(n.split(":")[0]), n.split(":")[1]) for n in z["names"])
    base, change = iter(z["base"]), iter(z["change"])
    out = {}
    key = [(int(n), names[int(a)]) for n, a in z["key"]]
    whole = ("real", "bare_A", "bare_B")
    for k in key:
        out[k] = next(base).astype(np.uint8) if k[1] in whole else next(change)
    for n, arm in key:
        if arm not in whole:
            source = "real" if arm.startswith(("real_", "ink_relief", "ink_density")) else "bare_" + arm[-1]
            out[n, arm] = (out[n, source].astype(np.int16) + out[n, arm]).astype(np.uint8)
    return out


def answers():
    """-> {(place, arm): chance of ink [96, 96], the inner part of the crop}"""
    z, p = np.load(os.path.join(HERE, "data/crops.npz")), np.load(os.path.join(HERE, "data/answers.npz"))["p"]
    names = dict((int(n.split(":")[0]), n.split(":")[1]) for n in z["names"])
    return {(int(n), names[int(a)]): q.astype(np.float32) for (n, a), q in zip(z["key"], p)}

"""Command line. See `python -m lookalikes -h`."""
import argparse
import os

import numpy as np

from . import count, data


def ask(a):
    try:
        from . import model
    except ImportError:
        raise SystemExit("asking the network needs one more package: pip install torch")
    S = model.load(model.get_weights(a.weights))
    C, P = data.crops(), data.answers()
    known = sorted({arm for _, arm in C})
    if set(a.arms) - set(known):
        raise SystemExit("arms are: " + ", ".join(known))
    print("mean chance of ink over the inner 96 x 96 px; about 6 seconds a crop on one core")
    for n in a.places:
        for arm in a.arms:
            if (n, arm) not in C:
                print(f"place {n:2d}  {arm:26s} this crop isn't shipped")
                continue
            p = model.ask(C[n, arm][None], S)[0]
            print(f"place {n:2d}  {arm:26s} now {p.mean():.3f}, in the report {P[n, arm].mean():.3f}, largest gap of a pixel {np.abs(p - P[n, arm]).max():.4f}", flush=True)


def main():
    p = argparse.ArgumentParser(prog="lookalikes", description="What a strong ink network answers to besides ink.")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("smooth", help="test 1: papyrus made smooth, without ink").set_defaults(run=lambda a: count.show("smooth"))
    sub.add_parser("skin", help="test 2: which part of real ink's skin the network hears").set_defaults(run=lambda a: count.show("skin"))
    q = sub.add_parser("ask", help="ask the network again (needs torch, fetches 0.9 GB once, uses about 5 GB of memory)")
    q.add_argument("--places", type=int, nargs="+", default=[1], help="0 to 12")
    q.add_argument("--arms", nargs="+", default=["real", "bare_A", "evened_A", "evened_as_ink_does_A"])
    q.add_argument("--weights", default=os.path.join("weights", "studio-softloss-20261023-ema.safetensors"))
    q.set_defaults(run=ask)
    a = p.parse_args()
    a.run(a)


if __name__ == "__main__":
    main()

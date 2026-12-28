"""python -m unittest discover tests        (no download; the Neural Engine part needs coremltools and is left out without it)"""
import itertools
import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / d) for d in ("blind-check", "label-shift", "neural-engine", "examples")]
import blind_check  # noqa: E402
import label_shift  # noqa: E402


def pile(hot=(), lively=0, known=9.0, dark=2.0, seed=5):
    g = np.random.default_rng(seed)
    low = lambda: float(g.integers(4, 13)) / 3
    r = [("known", "k", f"k{i}", known) for i in range(4)] + [("dark", "d", f"d{i}", dark) for i in range(4)]
    for i in range(24):
        r += [("front", f"s{i % 18}", f"q{i}", 8.0 if i in hot else low()), ("back", f"s{i % 18}", f"q{i}", low())]
    return r + [("bare", f"b{i}", f"m{i}", 7.0 if i < lively else low()) for i in range(35)]


class Blind(unittest.TestCase):
    def test_sheet_swap_is_exact(self):
        g = np.random.default_rng(1)
        for n in (1, 2, 7, 11):
            v = g.integers(-9, 12, n).tolist()
            slow = np.mean([sum(a * b for a, b in zip(e, v)) >= sum(v) for e in itertools.product((1, -1), repeat=n)])
            self.assertAlmostEqual(blind_check.turn_sheets(v), slow)

    def test_writing_is_found_and_nothing_is_not(self):
        o = blind_check.summarise(pile(hot=range(12)))
        self.assertLess(o["chance_front_against_back"], .001)
        self.assertLess(o["chance_front_above_bare"], .001)
        few = [blind_check.summarise(pile(seed=s))["chance_front_against_back"] <= .05 for s in range(40)]
        self.assertLessEqual(sum(few), 6)

    def test_lively_bare_papyrus_takes_the_finding_away(self):
        self.assertGreater(blind_check.summarise(pile(hot=range(8), lively=18))["chance_front_above_bare"], .02)

    def test_a_broken_scale_says_nothing(self):
        for p in (pile(hot=range(12), known=3.0), pile(hot=range(12), dark=8.0)):
            o = blind_check.summarise(p)
            self.assertFalse(o["scale_holds"])
            self.assertNotIn("chance_front_against_back", o)

    def test_missing_answer_stops_the_count(self):
        with tempfile.TemporaryDirectory() as t:
            import blind_example
            blind_example.main(t)
            self.assertTrue(json.loads((Path(t) / "pile/result.json").read_text())["scale_holds"])
            f = Path(t) / "pile/judge_2/answers.tsv"
            f.write_text(f.read_text().replace("\n5\t", "\n5\tx"))
            with self.assertRaisesRegex(SystemExit, "judge_2: square 5 has no whole mark"):
                blind_check.main(["count", str(Path(t) / "pile")])


class Label(unittest.TestCase):
    def test_rule(self):
        self.assertAlmostEqual(label_shift.rule(2.399, 9.362), 7.4375, 3)
        self.assertAlmostEqual(label_shift.rule(9.362, 9.362), 0)
        self.assertLess(label_shift.rule(7.91, 2.4), 0)  # a label from a coarser scan lies the other way

    def test_table_agrees_with_rule(self):
        for r in label_shift.table():
            self.assertAlmostEqual(label_shift.rule(float(r["label_um"]), float(r["scan_um"])), float(r["rule_px"]), 1)
            self.assertLess(abs(float(r["down_px"]) - float(r["rule_px"])), 1)

    def test_move_there_and_back(self):
        a = np.random.default_rng(0).integers(1, 255, (60, 70), np.uint8)
        for dy, dx in ((7, 7), (-23, -23), (0, 5)):
            m, k = label_shift.move(a, dy, dx)
            b, k2 = label_shift.move(m, -dy, -dx)
            q = label_shift.move(k, -dy, -dx)[0] > 0
            self.assertTrue((b[q] == a[q]).all())
            self.assertEqual((k == 0).sum(), 60 * 70 - (60 - abs(dy)) * (70 - abs(dx)))


class Engine(unittest.TestCase):
    def test_plain_net_against_torch_modules(self):
        try:
            import torch
            import net
        except ImportError:
            self.skipTest("torch is not installed")
        g = torch.Generator().manual_seed(0)
        x, w = torch.randn(1, 8, 6, 12, 12, generator=g), torch.randn(5, 6, 3, 3, 3, generator=g)
        for s in ((1, 1), (1, 2), (2, 2)):
            want = torch.nn.functional.conv3d(x.transpose(1, 2), w, stride=(s[0], s[1], s[1]), padding=1).transpose(1, 2)
            self.assertLess(float((net.conv3(x, w, s) - want).abs().max()), 1e-4)
        a, b = torch.rand(6, generator=g), torch.rand(6, generator=g)
        want = torch.nn.functional.group_norm(x.transpose(1, 2), 2, a, b).transpose(1, 2)
        self.assertLess(float((net.group_norm(x, a, b) - want).abs().max()), 1e-4)
        want = torch.nn.functional.interpolate(x.transpose(1, 2), scale_factor=2, mode="trilinear").transpose(1, 2)
        self.assertLess(float((net.double(x, 16) - want).abs().max()), 1e-4)

    def test_map_is_put_together_in_the_right_place(self):
        """a stand-in net that answers with layer 8 itself: the joined map must be layer 8 again, px by px"""
        try:
            import winner_on_mac
        except ImportError:
            self.skipTest("torch is not installed")
        import types
        old = sys.modules.get("engine")
        sys.modules["engine"] = types.SimpleNamespace(Engine=lambda path: lambda v: v[8].astype(np.float32) / 50 - 2)
        try:
            for h, w in ((150, 333), (96, 70), (256, 128)):
                with tempfile.TemporaryDirectory() as t:
                    v = np.random.default_rng(1).integers(1, 200, (16, h, w), np.uint8)
                    v[:, :20, :30] = 0
                    np.save(f"{t}/v.npy", v)
                    winner_on_mac.main(["run", f"{t}/v.npy", "none", f"{t}/m.npy"])
                    m = np.load(f"{t}/m.npy")
                    self.assertTrue(np.isnan(m[:20, :30]).all())
                    want = 1 / (1 + np.exp(2 - v[8].astype(np.float32) / 50))
                    self.assertLess(float(np.nanmax(abs(m - want))), 1e-3)
                    self.assertEqual(int(np.isnan(m).sum()), 600)
        finally:
            sys.modules.pop("engine")
            if old is not None:
                sys.modules["engine"] = old

    def test_tiny_net_on_the_neural_engine(self):
        try:
            import coremltools  # noqa: F401
            import torch  # noqa: F401
        except ImportError:
            self.skipTest("coremltools is not installed")
        import winner_on_mac
        with tempfile.TemporaryDirectory() as t:
            winner_on_mac.main(["tiny", t])


if __name__ == "__main__":
    unittest.main()

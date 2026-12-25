"""Tests on made-up results only."""
import random, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import score_v0_96 as K, score2_v0_96 as K2, made_up_v0_96 as M, lock_v0_96 as LOCK

class T(unittest.TestCase):
    def test_credit(self):
        self.assertEqual(K.credit("NO or BETWEEN", "NO"), .5); self.assertEqual(K.credit("YES", "NO"), 0); self.assertEqual(K.credit("BETWEEN", "BETWEEN"), 1)
    def test_two_scorers_past(self):
        for i in range(150):
            w = M.world(*random.choice([(0, 0, 0), (.5, .5, .5), (1, 1, 0), (0, 1, 0)])); a = K.beats_yes(w); b = K2.past(w)
            self.assertEqual(a["label"], b[0]); [self.assertAlmostEqual(x, y, 4) for x, y in zip(a["difference"], b[1])]
    def test_two_scorers_next(self):
        r = random.Random(5)
        for i in range(150):
            keep = r.sample(sorted({k[0] for k in M.T}), r.choice([4, 5, 7]))
            out = {k: r.choice(list(M.F[k])) for k in M.T if k[0] in keep}; a = K.nxt(out)["H_Next"]; b = K2.nxt(out)
            self.assertEqual(a["label"], b[0]); [self.assertAlmostEqual(x, y, 4) for x, y in zip(a["gain"], b[1])]
    def test_perfect_and_useless(self):
        self.assertEqual(K.beats_yes(M.world(1, 1, 0))["label"], "CONFIRMED")
        self.assertEqual(K.beats_yes([{**r, "outcome": "YES"} for r in M.A])["label"], "FALSIFIED")
    def test_chances(self):
        f, _ = K.forecasts(); self.assertEqual(len(f), 24)
        for p in f.values(): self.assertAlmostEqual(sum(p.values()), 1); self.assertAlmostEqual(sum(K.base(list(p)).values()), 1) if any(K.ROLE.get(l) for l in p) else None
    def test_unknown_label_stops(self):
        with self.assertRaises(SystemExit): K.nxt({("v0.80", "H_One"): "MAYBE"})
    def test_refuses_before_lock(self):
        if not LOCK.ANCHOR.exists():
            with self.assertRaises(SystemExit): LOCK.guard()
    def test_columns(self):
        for x in "ab":
            rows = K.load(K.S / f"prereg/coding_{x}_v0_96.csv"); self.assertEqual(len(rows), 258)
            for r in rows:
                self.assertEqual(r["outcome"] == "", r["scope"] == "out")
                for l in r["expected"].split(" or "): self.assertIn(l, ["YES", "NO", "BETWEEN", "CAN'T TELL", "NONE", "DIRECTION"])

if __name__ == "__main__": unittest.main()

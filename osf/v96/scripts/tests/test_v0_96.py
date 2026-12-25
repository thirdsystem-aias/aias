"""Tests on made-up results only."""
import random, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import score_v0_96 as K, score2_v0_96 as K2, score3_v0_96 as K3, made_up_v0_96 as M, lock_v0_96 as LOCK

try: import score4_v0_96 as K4   # a scorer written blind by another session, if there is one
except ImportError: K4 = None
SCORERS = [k for k in (K2, K3, K4) if k]

class T(unittest.TestCase):
    def test_credit(self):
        self.assertEqual(K.credit("NO or BETWEEN", "NO"), .5); self.assertEqual(K.credit("YES", "NO"), 0); self.assertEqual(K.credit("BETWEEN", "BETWEEN"), 1)
    def test_two_scorers_past(self):
        for i in range(150):
            w = M.world(*random.choice([(0, 0, 0), (.5, .5, .5), (1, 1, 0), (0, 1, 0)])); a = K.beats_yes(w)
            for b in (k.past(w, w) for k in SCORERS):
                self.assertEqual(a["label"], b[0]); [self.assertAlmostEqual(x, y, 3) for x, y in zip(a["difference"], b[1])]
    def test_two_scorers_next(self):
        r = random.Random(5)
        for i in range(150):
            keep = r.sample(sorted({k[0] for k in M.T}), r.choice([4, 5, 7]))
            out = {k: r.choice(list(M.F[k])) for k in M.T if k[0] in keep}; a = K.nxt(out)["H_Next"]
            for b in (k.nxt(out) for k in SCORERS):
                self.assertEqual(a["label"], b[0]); [self.assertAlmostEqual(x, y, 3) for x, y in zip(a["gain"], b[1])]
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
    def real(self, seed):
        """The real expectations and scopes with drawn results; rows in another order in each file."""
        r = random.Random(seed); A = [{**x, "outcome": r.choice(["YES", "YES", "BETWEEN", "NO", "CAN'T TELL"]) if x["scope"] == "in" else ""} for x in K.load(K.S / "prereg/coding_a_v0_96.csv")]
        return A, K.load(K.S / "prereg/coding_c_v0_96.csv"), K.load(K.S / "prereg/coding_b_v0_96.csv"), {x["id"]: "Dec 2026" for x in A}
    def test_real_codes_three_scorers_any_order(self):
        for i in range(60):
            A, C, B, mo = self.real(i); a = K.past(A, C, B, mo); r = random.Random(i)
            for x in (A, B, C): r.shuffle(x)
            self.assertEqual(a["H_Beats_Yes"], K.past(A, C, B, mo)["H_Beats_Yes"]); self.assertEqual(a["beside"], K.past(A, C, B, mo)["beside"])
            for b in (k.past(A, C) for k in SCORERS):
                self.assertEqual(a["H_Beats_Yes"]["label"], b[0]); [self.assertAlmostEqual(x, y, 3) for x, y in zip(a["H_Beats_Yes"]["difference"], b[1])]
    def test_split_tests_are_out(self):
        A, C, _, _ = self.real(1); c = {x["id"]: x["expected"] for x in C}
        for x in K.main_set(K.joined(A, C)): self.assertTrue(K.same(x["expected"], c[x["id"]]))
    def test_nothing_in_the_file(self):
        for came in ({}, {("v0.80", "H_One"): "CONFIRMED"}):
            self.assertEqual({K.nxt(came)["H_Next"]["label"], *(k.nxt(came)[0] for k in SCORERS)}, {"UNDETERMINED"}); K.duel(came)
    def test_one_gate_stops(self):
        out = {k: "FALSIFIED" if "FALSIFIED" in M.F[k] else "CAN'T TELL" for k in M.T if k[0] != "v0.79"}; a = K.nxt(out)["H_Next"]
        self.assertEqual((a["tests"], a["studies"]), (9, 6)); self.assertEqual({a["label"]}, {k.nxt(out)[0] for k in SCORERS})
    def test_no_room(self): self.assertEqual(K.nxt({("v0.89", "check with a complaint"): "NO ROOM"})["beside"]["v0.89 check with a complaint"]["chance_given"], 0)
    def test_second_set(self):
        f, m = K.forecasts(); g, n = K.forecasts("forecasts_second_v0_96.csv"); self.assertEqual(m, n)
        for k in f: self.assertLessEqual(set(f[k]), set(g[k])); self.assertAlmostEqual(sum(g[k].values()), 1)
    def agree(self, A, C):
        a = K.beats_yes(K.joined(A, [{**x, "expected": x["expected"].replace("/", " or ")} for x in C]))   # K.load does this
        for k in SCORERS:
            b = k.past(A, C); self.assertEqual(a["label"], b[0], k.__name__)
            if a["studies"] > 1: [self.assertAlmostEqual(x, y, 3) for x, y in zip(a["difference"], b[1])]
        return a
    def test_four_scorers_with_studies_and_tests_missing(self):
        for i in range(150):
            A, C, _, _ = self.real(i); r = random.Random(i); st = sorted({x["study"] for x in A}); keep = set(r.sample(st, r.randint(0, len(st)))); p = r.choice([.5, .8, 1])
            ids = {x["id"] for x in A if x["study"] in keep and r.random() < p}; self.agree([x for x in A if x["id"] in ids], [x for x in C if x["id"] in ids])
    def flat(self, studies, tests, said, came):
        A = [{"id": f"i{n}", "study": f"s{n % studies}", "test": f"t{n}", "scope": "in", "known": "NEW", "expected": said(n), "outcome": came(n)} for n in range(tests)]
        return self.agree(A, [{**x, "expected": "/".join(reversed(x["expected"].split(" or ")))} for x in A])["label"]
    def test_ties_and_smallest_numbers(self):
        y, n = (lambda i: "YES"), (lambda i: "NO")
        self.assertEqual(self.flat(20, 60, y, y), "FALSIFIED")      # interval of no width at 0
        self.assertEqual(self.flat(20, 60, n, n), "CONFIRMED")      # no width at 1
        self.assertEqual(self.flat(20, 200, lambda i: "NO" if i < 20 else "YES", lambda i: "NO" if i < 20 else "YES"), "CONFIRMED")   # no width at 0.10
        self.assertEqual(self.flat(20, 400, lambda i: "NO" if i < 20 else "YES", lambda i: "NO" if i < 20 else "YES"), "CONFIRMED")   # 0.05: both rules hold, the first line wins
        self.assertEqual(self.flat(20, 60, lambda i: "NO or BETWEEN", lambda i: "BETWEEN"), "CONFIRMED")
        self.assertEqual([self.flat(15, 40, n, n), self.flat(15, 39, n, n), self.flat(14, 60, n, n)], ["CONFIRMED", "UNDETERMINED", "UNDETERMINED"])
    def test_holes_stop_every_scorer(self):
        A, C, _, _ = self.real(3); i = next(n for n, x in enumerate(A) if x["scope"] == "in")
        for bad in ("", "CONFIRMED"):
            B = [dict(x) for x in A]; B[i]["outcome"] = bad
            for f in [lambda: K.beats_yes(K.joined(B, C))] + [lambda k=k: k.past(B, C) for k in SCORERS]: self.assertRaises(SystemExit, f)
        for D in (C[1:], C + C[:1]):
            for f in [lambda: K.joined(A, D)] + [lambda k=k: k.past(A, D) for k in SCORERS]: self.assertRaises(SystemExit, f)
        for bad in ("", "MAYBE"):
            for k in [K] + SCORERS: self.assertRaises(SystemExit, k.nxt, {("v0.80", "H_One"): bad})
    def test_nothing_at_all(self):
        self.assertEqual(self.agree([], [])["label"], "UNDETERMINED"); K.past([], [], [], {})
    def test_next_any_tests_missing(self):
        r = random.Random(8)
        for i in range(200):
            out = {k: r.choice(list(M.F[k])) for k in M.F if r.random() < r.choice([.5, .9])}; a = K.nxt(out)["H_Next"]; K.duel(out)
            for k in SCORERS:
                b = k.nxt(out); self.assertEqual(a["label"], b[0])
                if a["studies"] > 1: [self.assertAlmostEqual(x, y, 3) for x, y in zip(a["gain"], b[1])]
    def test_columns(self):
        for x in "ab":
            rows = K.load(K.S / f"prereg/coding_{x}_v0_96.csv"); self.assertEqual(len(rows), 258)
            for r in rows:
                self.assertEqual(r["outcome"] == "", r["scope"] == "out")
                for l in r["expected"].split(" or "): self.assertIn(l, ["YES", "NO", "BETWEEN", "CAN'T TELL", "NONE", "DIRECTION"])

if __name__ == "__main__": unittest.main()

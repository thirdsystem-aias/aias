"""test_v1_46.py -- on made-up answers only. Run: python3 -B test_v1_46.py"""
import random
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config_v1_46 as K      # noqa: E402
import inputs_v1_46 as I      # noqa: E402
import measures_v1_46 as M    # noqa: E402
import score2_v1_46 as S2     # noqa: E402
import score_v1_46 as S       # noqa: E402


def world(seed, extra=0.0, cats=8, brands=14):
    r, out = random.Random(seed), {}
    for c in range(cats):
        bs = [f"b{i:02d}" for i in range(brands)]
        fame = {b: r.uniform(0.02, 0.85) for b in bs}
        sets = []
        for s, q in enumerate((6, 14)):
            st = []
            for _ in range(q):
                p = {b: min(max(fame[b] + r.gauss(0, 0.12) - s * extra * fame[b], 0), 1) for b in bs}
                st.append([[r.sample(x, len(x)) for x in ([b for b in bs if r.random() < p[b]] for _ in range(3))] for _ in range(3)])
            sets.append(st)
        out[f"c{c}"] = (bs, sets)
    return out


class T(unittest.TestCase):
    def test_two_scorers(self):
        seen = set()
        for i in range(60):
            d = world(i, extra=(i % 6) / 10, cats=(5, 6, 7, 8)[i % 4])
            a, b = S.result({c: S.category(*x) for c, x in d.items()}), S2.study(d)
            if a["categories"] >= 6:
                self.assertTrue(S2.same(a, b), (a, b))
            else:
                self.assertEqual((a["word"], b["word"]), ("UNDETERMINED",) * 2)
            seen.add(a["word"])
        self.assertLessEqual({"CONFIRMED", "UNDETERMINED"}, seen)

    def test_the_whole_report_runs(self):
        d = dict(zip([*K.SERVICES, *K.PRODUCTS], world(1, 0.3).values()))
        v = S.everything(d)
        self.assertEqual(len(v["beside"]), 11)
        self.assertEqual(v["beside"]["without headphones and cars"]["categories"], 6)
        self.assertAlmostEqual(v["all_seven_in_the_services"]["share"]["move_against_plain_share"], 1)

    def test_words_exclude_each_other(self):
        self.assertEqual(S.word(0.80, 0.70, 0.95, 0.0, 8), "CONFIRMED")
        self.assertEqual(S.word(0.90, 0.85, 0.95, 0.03, 8), "CONFIRMED")
        self.assertEqual(S.word(0.80, 0.70, 0.95, 0.04, 8), "UNDETERMINED")
        self.assertEqual(S.word(0.80, 0.60, 1.05, 0.0, 8), "UNDETERMINED")
        self.assertEqual(S.word(0.97, 0.91, 1.03, 0.0, 8), "FALSIFIED")
        self.assertEqual(S.word(0.97, 0.91, 1.03, 0.0, 5), "UNDETERMINED")

    def test_five_names_an_answer_make_the_two_ways_alike(self):
        r, bs = random.Random(3), [f"b{i}" for i in range(12)]
        sets = [[[[r.sample(bs, 5) for _ in range(3)] for _ in range(3)] for _ in range(q)] for q in (6, 14)]
        c = S.category(bs, sets)
        self.assertAlmostEqual(c["move"]["share"], c["move"]["mentions"], 12)

    def test_mentions_keep_the_order_inside_a_set(self):
        bs, sets = world(5)["c0"]
        t = M.table(sets[0], bs)
        self.assertEqual(list(np.argsort(M.value(t, "share"), kind="stable")), list(np.argsort(M.value(t, "mentions"), kind="stable")))
        self.assertAlmostEqual(M.value(t, "mentions").sum(), 1, 12)

    def test_values_by_hand(self):
        q = [[["a", "b"], ["a"]], [["b", "a"], []]]                          # one question, two AIs, two answers each
        t = M.table([q], ["a", "b", "c"])
        for k, want in (("share", [0.75, 0.5, 0]), ("first", [0.5, 0.25, 0]), ("mentions", [0.6, 0.4, 0]), ("peranswer", [0.5, 0.25, 0]), ("rank", [0.625, 0.375, 0])):
            np.testing.assert_allclose(M.value(t, k), want, atol=1e-12, err_msg=k)

    def test_reader(self):
        import re
        reg = {"x": [re.compile(r"(?<![^\W_])ACME(?![^\W_])", re.I)], "y": [re.compile(r"(?<![^\W_])Zed(?![^\W_])")]}
        self.assertEqual(I.ordered("**Zed** then acme, see [here](https://acme.com/a)", reg), ["y", "x"])
        self.assertEqual(I.ordered("zed and Acmes https://acme.com", reg), [])

    def test_missing_answer_stops(self):
        with self.assertRaises(SystemExit):
            I.nested({("q", "m1"): [[]] * 3, ("q", "m2"): [[]] * 3, ("q", "m3"): [[]] * 2})

    def test_result_is_locked_away(self):
        self.assertFalse((K.DATA / "v146_verdict.json").exists() and not (K.ANCHOR / "osf_anchor_v1_46.json").exists())


if __name__ == "__main__":
    unittest.main()

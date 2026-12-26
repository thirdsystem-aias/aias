"""Made-up answers only. python3 -B test_v1_05.py"""
import json
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config_v1_05 as K
import door_v1_05 as D
import power_v1_05 as P
import score2_v1_05 as S2
import score_v1_05 as S

KIND, SHAPE = S.kinds(), P.shape()
NAMES = {c: [q for q, r in KIND.items() if r["category"] == c and r["kind"] in (K.EVERYDAY, K.SPECIAL, K.MONEY, K.OTHER)] for c in SHAPE}


def made(world, seed=0, n=16):
    g = np.random.default_rng(seed)
    return {c: P.category(g, SHAPE[c], j, **dict(P.WORLDS)[world])[0] for j, c in enumerate(list(SHAPE)[:n])}


def rows(Y, drop=0, rng=None):
    return [{"category": c, "question": q, "model": m, "brands": [f"b{i:02d}" for i in np.flatnonzero(y[:, j, k])]}
            for c, y in Y.items() for j, q in enumerate(NAMES[c]) for k, m in enumerate(K.AIS) if not (drop and rng.random() < drop)]


def second(R):
    return S2.work({(r["category"], r["question"], r["model"]): r["brands"] for r in R}, {q: r["kind"] for q, r in KIND.items()})


class V105(unittest.TestCase):
    def test_usual_with_level_names(self):
        self.assertEqual(D.usual(np.array([.9, .8, .7, .6, .5, .5, .1])).tolist(), [1, 1, 1, 1, .5, .5, 0])
        self.assertEqual(D.usual(np.array([.9, .5, .5, 0])).tolist(), [1, 1, 1, 0])
        self.assertAlmostEqual(D.usual(np.array([.5] * 8)).sum(), 5)

    def test_by_hand(self):
        """Everyday answers always hold b0 to b4. A special question keeps two of them. Money questions keep four. The door is 3 places, and 2 against the same writers"""
        kinds = [K.EVERYDAY] * 8 + [K.SPECIAL] * 6 + [K.MONEY] * 3
        y = np.zeros((9, 17, 3))
        y[:5, :8] = 1
        y[:2, 8:14] = 1
        y[5:8, 8:14] = 1
        y[:4, 14:] = 1
        y[8, 14:] = 1
        z = D.category(y, kinds)
        self.assertAlmostEqual(z["door"], 3)
        self.assertAlmostEqual(z["same_writers"], 2)
        y[:, 8, 0] = 0                                                      # one AI names nobody: it leaves, and the question stands on the two others
        self.assertAlmostEqual(D.category(y, kinds)["door"], 3)
        y[5:8, 9, 0] = 0                                                    # an answer with two names, both usual, keeps all five places
        self.assertAlmostEqual(D.category(y, kinds)["special"], (2 * 5 + (5 + 2 + 2) / 3) / 6)
        y[:, 8] = 0                                                         # a question to which nobody names anybody leaves, and then five are too few
        self.assertIsNone(D.category(y, kinds))

    def test_everyday_question_isnt_held_against_itself(self):
        y = np.zeros((40, 14, 3))
        for q in range(8):
            y[5 * q:5 * q + 5, q] = 1                                       # every everyday question has five names of its own
        y[0:5, 8:] = 1
        z = D.category(y, [K.EVERYDAY] * 8 + [K.SPECIAL] * 6)
        self.assertEqual(z["everyday"], 0)

    def test_words(self):
        self.assertEqual([D.word(1.01, 2, 8), D.word(.2, .99, 8), D.word(1, 2, 8), D.word(.1, 1, 8), D.word(2, 3, 7), D.word(None, None, 0)],
                         ["THE DOOR OPENS", "THE DOOR STAYS NARROW"] + ["CAN'T TELL"] * 4)

    def test_a_yes_is_blocked(self):
        """The door is two places in every category (a little noise, so that there is an interval)"""
        by = {f"c{i}": 2 + (-1) ** i / 10 for i in range(12)}
        gap = lambda v, n=12: {c: v + (-1) ** i / 20 if i < n else None for i, c in enumerate(by)}
        for same, blocked in ((gap(1.5), False), (gap(1.0), False), (gap(.9), True), (gap(.01), True), (gap(-1), True), (gap(1.5, 8), False), (gap(1.5, 7), True), (gap(1.5, 0), True)):
            self.assertEqual(D.verdict(by, same)[:2], ("CAN'T TELL" if blocked else "THE DOOR OPENS", blocked))
        low = {c: v - 1.9 for c, v in by.items()}
        self.assertEqual(D.verdict(low, gap(0))[:2], ("THE DOOR STAYS NARROW", False))

    def test_known_worlds(self):
        for world, word, mark in (("Only fame and luck", "THE DOOR STAYS NARROW", False), ("Special needs, very strong", "THE DOOR OPENS", False), ("Only the writers differ, enormously", "CAN'T TELL", True), ("The writers differ a lot, and special needs are weak", "CAN'T TELL", True)):
            r, _ = S.score(rows(made(world)))
            self.assertEqual((r["word"], r["may_be_the_writer"]), (word, mark))

    def test_two_scorers(self):
        for i, (world, _) in enumerate(P.WORLDS):
            for drop in (0, .04):
                R = rows(made(world, i), drop, np.random.default_rng(i))
                self.assertEqual(S2.same(second(R), S.score(R)[0]), [], world)

    def test_nothing_missing_breaks_it(self):
        R = rows(made("Special needs, strong"))
        blank = lambda keep: [r if keep(r) else {**r, "brands": []} for r in R]
        for X in ([], [r for r in R if r["model"] != K.AIS[1]], [r for r in R if KIND[r["question"]]["set"] != "google"], [r for r in R if KIND[r["question"]]["set"] != "claude"],
                  [r for r in R if r["category"] != "jeans"], blank(lambda r: r["model"] != K.AIS[0]), blank(lambda r: False), blank(lambda r: r["category"] != "coffee")):
            a, _ = S.score(X)
            json.dumps(a, allow_nan=False)
            self.assertEqual(S2.same(second(X), a), [])
        few = [{**r, "brands": [b for b in r["brands"] if b < "b03"]} for r in R]
        self.assertEqual(S2.same(second(few), S.score(few)[0]), [])
        self.assertEqual(S.score(R, list(SHAPE)[:13])[0]["word"], "NO RESULT")
        self.assertEqual(S.score(R, list(SHAPE)[:14])[0]["categories"], 14)

    def test_order_of_rows_and_of_kinds_changes_nothing(self):
        R, g = rows(made("Special needs, middling")), np.random.default_rng(3)
        ks = list(KIND.items())
        self.assertEqual(S.score(R), S.score([R[i] for i in g.permutation(len(R))], kind=dict(ks[i] for i in g.permutation(len(ks)))))

    def test_the_kinds_file_is_what_the_program_writes_or_a_merge_of_it(self):
        import kinds_v1_05 as KK
        for a, b in zip(KK.build(), KIND.values()):
            self.assertTrue(a == b or {**a, "kind": K.UNCLEAR} == b)

    def test_the_anchor_has_to_be_older_than_the_first_call(self):
        raw = '{"started_utc": "2026-12-26T06:05:10+00:00"}\n{"started_utc": "2026-12-26T06:05:02Z"}\n{"status": "gap"}\n'
        self.assertEqual([S.anchored_first(t, raw) for t in ("2026-12-26T05:00:00+00:00", "2026-12-26T06:05:02+00:00", "2026-12-26T07:00:00+00:00")], [True, False, False])
        self.assertFalse(S.anchored_first("2026-12-26T05:00:00+00:00", ""))

    def test_no_brand_in_the_output(self):
        r, t = S.score(rows(made("Special needs, strong")))
        self.assertNotRegex(json.dumps([r, t]), r'"b\d\d"')


if __name__ == "__main__":
    unittest.main()

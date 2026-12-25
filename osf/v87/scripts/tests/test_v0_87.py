"""python3 -B tests/test_v0_87.py -- on made-up answers only."""
import inspect
import sys
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config_v0_87 as K      # noqa: E402
import inputs_v0_87 as I      # noqa: E402
import lock_v0_87 as G        # noqa: E402
import made_up_v0_87 as W     # noqa: E402
import own_v0_87 as O         # noqa: E402
import score_v0_87 as S       # noqa: E402
import score2_v0_87 as S2     # noqa: E402

T = I.types("types_v0_87.csv")


def flat(b=6, s=14, v=0.0):
    return np.full((3, b, s), v)


def one_owner(also=()):
    r = flat()
    r[:, [0, *also], 0] = 1
    return r, ["a"] * 6


class Statistics(unittest.TestCase):
    def test_owner_alone(self):
        f = O.finds(*one_owner())
        self.assertEqual([(x[0], x[1], x[2]) for x in f], [(0, 0, 0), (1, 0, 0), (2, 0, 0)])
        self.assertTrue(all(abs(x[4] - 1) < 1e-12 and abs(x[3] - 1) < 1e-12 for x in f))

    def test_a_rival_as_good_leaves_no_gap(self):
        self.assertTrue(all(abs(x[4]) < 1e-12 for x in O.finds(*one_owner(also=(1,)))))

    def test_whole_type(self):
        f = O.finds(*one_owner(also=(1, 2, 3, 4, 5)))
        self.assertEqual(len(f), 18)
        self.assertTrue(all(abs(x[4]) + abs(x[5]) < 1e-12 for x in f))

    def test_another_type_is_no_rival(self):
        r, _ = one_owner(also=(3, 4, 5))
        self.assertEqual({x[1]: round(x[4], 6) for x in O.finds(r, ["a"] * 3 + ["b"] * 3)}, {0: 1.0, 3: 0, 4: 0, 5: 0})

    def test_fame_alone_is_no_find(self):
        r = flat()
        r[:, 0] = 1
        self.assertEqual(O.finds(r, ["a"] * 6), [])

    def test_judge_is_not_a_finder(self):
        r, t = one_owner()
        r[2, 0, 0] = 0                                    # the third AI doesn't know of it: only found when AIs 0 and 1 look, and then the gap is zero
        f = O.finds(r, t)
        self.assertEqual({x[0] for x in f if x[4] > 0.4} | {2}, {0, 1, 2})
        self.assertTrue(all(x[4] < 1e-12 for x in f if x[0] == 2))

    def test_alone_in_its_type_or_with_one_mate(self):
        r, _ = one_owner()
        self.assertEqual(O.finds(r, ["a", "a", None, None, "b", "b"]), [])

    def test_plain_gap_sees_a_rival_named_everywhere(self):
        r, t = one_owner()
        r[:, 1] = 1
        f = O.finds(r, t)
        self.assertTrue(f and all(abs(x[4] - 1) < 1e-12 and abs(x[6]) < 1e-12 for x in f))

    def test_words_exclude_one_another(self):
        for lo, hi, w in ((.10, .5, "LIFTED ALONE"), (.09, .5, "UNDETERMINED"), (-.2, .0999, "NOT LIFTED ALONE"), (-.2, .10, "UNDETERMINED"), (None, None, "UNDETERMINED")):
            self.assertEqual(O.side({"low": lo, "high": hi, "categories": 13}), w)
        self.assertEqual(O.side({"low": .4, "high": .5, "categories": 7}), "UNDETERMINED")

    def test_both_label_sets_must_agree(self):
        a, b = ({"closest": {"low": x, "high": y, "categories": 13}} for x, y in ((.2, .4), (0, .05)))
        self.assertEqual((O.verdict(a), O.verdict(a, a), O.verdict(a, b), O.verdict(b, b)), ("LIFTED ALONE", "LIFTED ALONE", "UNDETERMINED", "NOT LIFTED ALONE"))

    def test_shuffle_keeps_each_brands_total(self):
        r = np.random.default_rng(1).integers(0, 4, (3, 6, 14)) / 3
        self.assertTrue(np.allclose(np.sort(O.shuffled(r, np.random.default_rng(2)), 2), np.sort(r, 2)))


class Worlds(unittest.TestCase):
    def test_second_scorer_agrees(self):
        for i, (name, w) in enumerate(W.WORLDS.items()):
            for j in range(3):
                cats = W.world(w, T, np.random.default_rng([5, i, j]))
                s = O.summary(cats)
                b = S2.score({c: np.rint(r * 3).astype(int).tolist() for c, (r, _) in cats.items()}, {c: t for c, (_, t) in cats.items()})
                self.assertEqual((O.verdict(s), sum(s["finds"].values())), (b[0], b[4]), name)
                for x, y in zip((s["closest"][k] for k in ("mean", "low", "high")), b[1:4]):
                    self.assertTrue((x is None and y is None) or abs(x - y) < 1e-5, name)

    def test_whole_scorer_on_made_up_answers(self):
        words = {}
        for name in ("few brands own, clearly", "the type wins, strongly", "only fame: situations change nothing"):
            cats = W.world(W.WORLDS[name], T, np.random.default_rng(9))
            with mock.patch.object(K, "SHUFFLES", 3):
                out, own = S.analyse(cats, {c: [f"P{int(i >= 14)}-{i}" for i in range(K.SITUATIONS[c])] for c in cats}, cats)
            words[name] = out["verdict"]
            self.assertNotIn("{", S.sentence(out))
            self.assertLess(abs(out["beside"]["control_shuffled"]["closest"]["mean"] or 0), 0.15)
        self.assertEqual((words["few brands own, clearly"], words["the type wins, strongly"]), ("LIFTED ALONE", "NOT LIFTED ALONE"))

    def test_nothing_found(self):
        cats = {c: (np.zeros((3, len(b), K.SITUATIONS[c])), [t for _, t in b]) for c, b in T.items()}
        with mock.patch.object(K, "SHUFFLES", 1):
            out, _ = S.analyse(cats)
        self.assertEqual(out["verdict"], "UNDETERMINED")
        self.assertIn("Too few brands", S.sentence(out))
        self.assertIn("Too few brands", S.sentence(dict(out)))


    def test_reviewers_scorer_agrees_with_both_sets(self):
        import check_reviewer_v0_87 as C
        for i, name in enumerate(W.WORLDS):
            raw = W.world(W.WORLDS[name], T, np.random.default_rng([6, i]))
            stored = {c: {"runs_named": np.rint(r * 3).astype(int).tolist(), "brands": [b for b, _ in T[c]]} for c, (r, _) in raw.items()}
            a, b = O.summary(raw), O.summary(S.retyped(raw, "types_second_v0_87.csv"))
            word, same = C.compare(stored, {"verdict": O.verdict(a, b), "main": a, "second_labels": b})
            self.assertTrue(same, name)
            z = S2.score({c: d["runs_named"] for c, d in stored.items()}, S2.read_types(K.PREREG / "types_second_v0_87.csv", {c: d["brands"] for c, d in stored.items()}))
            self.assertEqual((z[0], z[4]), (O.side(b["closest"]), sum(b["finds"].values())), name)

    def test_a_giant_rival_bars_the_word_own(self):
        s = O.summary(W.world(W.WORLDS["a giant in each type, situations lift lesser brands"], T, np.random.default_rng(3)))
        self.assertEqual((O.verdict(s), O.ahead(s)), ("LIFTED ALONE", "a rival is named there more often"))
        self.assertIn("doesn't own", S.sentence({"main": s, "verdict": O.verdict(s)}))

    def test_sizes_split_the_finds(self):
        c = W.world(W.WORLDS["few brands own, clearly"], T, np.random.default_rng(4))
        n = [sum(O.summary(c, size=x)["finds"].values()) for x in (None, "small", "large")]
        self.assertEqual(n[0], n[1] + n[2])
        self.assertTrue(n[1] and n[2])

    def test_named_everywhere_cannot_be_picked(self):
        r = flat()
        r[:, 0] = 1
        self.assertEqual(O.too_famous({"x": (r, ["a"] * 6)}), 1)


class Files(unittest.TestCase):
    def test_second_labels_are_matched_by_name(self):
        """The two files list the brands in different orders. Read by position, the second set would hand each brand another brand's type."""
        import csv
        raw = {(r["category"], r["brand"]): (r["type"] if r["in_test"] == "1" else None) for r in csv.DictReader((K.PREREG / "types_second_v0_87.csv").open(encoding="utf-8"))}
        two = I.types("types_second_v0_87.csv")
        self.assertEqual([[b for b, _ in v] for v in two.values()], [[b for b, _ in v] for v in T.values()])
        self.assertTrue(all(raw[c, b] == t for c, v in two.items() for b, t in v))
        self.assertEqual(S2.read_types(K.PREREG / "types_second_v0_87.csv", {c: [b for b, _ in v] for c, v in T.items()}), {c: [t for _, t in v] for c, v in two.items()})

    def test_reviewers_files_frozen(self):
        import hashlib
        for p, sha in ((K.PREREG / "types_second_v0_87.csv", "88fea8342da33187603f6edc9f453738d0dcd1da8747c237609a23a79cec7428"),
                       (K.STUDY / "scripts/score_reviewer_v0_87.py", "c353c87c41147238633befcd79db283cec640fb770c04a0daeab433ad9c97ac7")):
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), sha)

    def test_types_frozen(self):
        import hashlib
        self.assertEqual(hashlib.sha256((K.PREREG / "types_v0_87.csv").read_bytes()).hexdigest(), "d5463a764dceec92c77d15678c774530270e96c1cf3ae5601ac8fc7c5ae7e3bd")
        self.assertEqual(sum(map(len, T.values())), 271)

    def test_answers_to_rates(self):
        a = [dict(model=m, probe=q, run=r, named={"u1"} if q == "x" else set()) for m in "abc" for q in "xy" for r in (1, 2, 3)]
        r, s, _ = I.to_rates(a, {"u1": "One", "u2": "Two"}, ["Two", "One"])
        self.assertEqual((r[:, 1, 0].tolist(), r.sum(), s), ([1, 1, 1], 3, ["x", "y"]))
        with self.assertRaises(SystemExit):
            I.to_rates(a[1:], {"u1": "One"}, ["One"])

    def test_scorers_refuse_before_the_lock(self):
        with mock.patch.object(G, "git", return_value=(0, "")), mock.patch.object(I, "rates", side_effect=AssertionError("answers opened")):
            with self.assertRaises(SystemExit) as e:
                S.main()
        self.assertIn("REFUSED", str(e.exception))
        self.assertLess(inspect.getsource(S.main).index("G.guard()"), inspect.getsource(S.main).index("I.rates("))

    def test_refuses_without_an_anchor(self):
        with mock.patch.object(G, "lock_commit", return_value="x"), mock.patch.object(G, "ANCHOR", Path("/nonexistent")):
            with self.assertRaises(SystemExit):
                G.guard()


if __name__ == "__main__":
    unittest.main()

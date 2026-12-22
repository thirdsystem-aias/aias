"""Synthetic tests only: no archived answer, inclusion score or search figure is read."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np
from scipy.stats import spearmanr

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import score_brand_size as S  # noqa: E402


def rows_from(parts, est=None):
    out = []
    for cat, (y, x, z) in zip(("CAR", "QSR"), parts):
        for i in range(len(y)):
            out.append({"category": cat, "unit_id": f"{cat}{i:02d}", "inc_all": y[i], "inc_standing": y[i],
                        "inc_other": y[i], "search_52w": x[i], "search_4w": x[i], "index_4w": 10.0 if i % 7 else 2.0, "size": z[i],
                        "estimate": i % 5 == 0, "agency_tie": i % 11 == 0, "scored_before": i % 3 == 0})
    return out


def synth(rng, b, c, n=(46, 50)):
    out = []
    for m in n:
        z = rng.standard_normal(m)
        x = 0.6 * z + 0.8 * rng.standard_normal(m)
        out.append((b * z + c * x + 0.5 * rng.standard_normal(m), x, z))
    return out


class Registries(unittest.TestCase):
    def setUp(self):
        self.u = S.load_units()

    def test_counts(self):
        for cat, n, old in (("CAR", 46, 18), ("QSR", 50, 21)):
            us = [u for u in self.u if u["category"] == cat]
            self.assertEqual(len(us), n)
            self.assertEqual(sum(u["scored_before"] == "1" for u in us), old)
            self.assertEqual(len({u["unit_id"] for u in us}), n)
            self.assertEqual([int(u["size_rank"]) for u in us], list(range(1, n + 1)))

    def test_aliases_match_only_their_own_unit(self):
        for cat in ("CAR", "QSR"):
            us = [u for u in self.u if u["category"] == cat]
            for u in us:
                p = S.compile_unit(u)
                for v in us:
                    for a in v["aliases"].split("|"):
                        self.assertEqual(bool(p.search(S.normalize(a))), u is v, (u["brand"], a))


class Coding(unittest.TestCase):
    U = [{"unit_id": "a", "aliases": "Ram|RAM", "match_rule": "cs"},
         {"unit_id": "b", "aliases": "Papa John's", "match_rule": "ci"},
         {"unit_id": "c", "aliases": "Carl's Jr", "match_rule": "ci"}]

    def test_boundaries_apostrophes_links(self):
        t = ["The ram is an animal. PAPA JOHN\u2019S is named.", "**Ram** trucks", "Ramada",
             "[site](https://x.com/Ram) Carl\u2019s Jr."]
        ans = [{"frame_id": f, "text": x} for f, x in zip(("q1", "q2", "q4", "q5"), t)]
        inc = S.inclusion(self.U, ans)
        self.assertEqual(inc["a"], {"all": 0.25, "standing": 0.5, "other_three": 0.0})
        self.assertEqual(inc["b"]["all"], 0.25)
        self.assertEqual(inc["c"]["other_three"], 0.5)

    def test_read_answers_filters_and_dedupes(self):
        base = {"phase": "B", "substrate": "QSR", "condition": "S0", "status": "ok", "error": None, "frame_id": "q1"}
        recs = [dict(base, call_id="1", text="", status="error"), dict(base, call_id="1", text="x"),
                dict(base, call_id="2", text="y", condition="S1"), dict(base, call_id="3", text="z", phase="A"),
                dict(base, call_id="4", text="w", substrate="INS")]
        with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as f:
            f.write("\n".join(json.dumps(r) for r in recs))
        self.assertEqual([r["text"] for r in S.read_answers(f.name, "QSR")], ["x"])


class Statistics(unittest.TestCase):
    def test_one_category_equals_spearman_and_residual_partial(self):
        rng = np.random.default_rng(5)
        y, x, z = synth(rng, 0.5, 0.3)[0]
        r = S.pooled([np.array([y, x, z])[:, None, :]])
        self.assertAlmostEqual(float(r[1][0]), spearmanr(y, z)[0], 12)
        R = S.cranks(np.array([y, x, z]))
        e = [v - (v @ R[2]) / (R[2] @ R[2]) * R[2] for v in R[:2]]
        self.assertAlmostEqual(float(S.partial(*r)[0]), float(np.corrcoef(e[0], e[1])[0, 1]), 12)

    def test_category_level_shift_changes_nothing(self):
        rng = np.random.default_rng(6)
        p = [np.array(q) for q in synth(rng, 0.5, 0.3)]
        q = [p[0], p[1] + 100]
        self.assertEqual([float(v[0]) for v in S.pooled([a[:, None, :] for a in p])],
                         [float(v[0]) for v in S.pooled([a[:, None, :] for a in q])])

    def test_error_correction_recovers_a_zero_partial(self):
        # y and x depend on true size only; size is seen with reliability .8
        r_yt, r_xt, rel = 0.7, 0.6, 0.8
        ryx, ryz, rxz = r_yt * r_xt, r_yt * rel ** .5, r_xt * rel ** .5
        self.assertGreater(float(S.partial(ryx, ryz, rxz)), 0.1)
        self.assertAlmostEqual(float(S.partial(ryx, ryz, rxz, rel)), 0.0, 12)

    def test_permutation_p_is_uniform_when_search_is_unrelated(self):
        # When search and size are related, a partial of ranks is slightly above zero under the null
        # (see the registration, section 6), so the exact check uses an unrelated search variable.
        rng = np.random.default_rng(7)
        ps = []
        for _ in range(400):
            parts = [np.array(q) for q in synth(rng, 0.6, 0.0)]
            for p in parts:
                p[1] = rng.standard_normal(p.shape[1])
            obs = float(S.partial(*S.pooled([a[:, None, :] for a in parts]))[0])
            ps.append((1 + (S.perm_partial(parts, 199, rng) >= obs).sum()) / 200)
        self.assertLess(abs(np.mean(ps) - 0.5), 0.06)
        self.assertLess(np.mean(np.array(ps) <= 0.05), 0.085)


class Rules(unittest.TestCase):
    def test_edges(self):
        self.assertEqual(S.rule_size(0.40, 0.01), "met")
        self.assertEqual(S.rule_size(0.40, -0.01), "between")
        self.assertEqual(S.rule_size(0.19, -0.1), "failed")
        self.assertEqual(S.rule_share(0.51, 0.9), "size explains most of it")
        self.assertEqual(S.rule_share(0.1, 0.49), "size explains less than half")
        self.assertEqual(S.rule_share(0.3, 0.7), "unresolved")
        self.assertEqual(S.rule_beyond(0.01, 0.5), "passed")
        self.assertEqual(S.rule_beyond(0.01, 0.1), "passed")
        self.assertEqual(S.rule_beyond(0.0, 0.5), "inconclusive")
        self.assertEqual(S.rule_beyond(-0.2, 0.19), "ruled out at 0.20")
        self.assertEqual(S.rule_beyond(None, None), "inconclusive")
        self.assertEqual(S.grade_beyond("passed", 0.01), "firm")
        self.assertTrue(S.grade_beyond("passed", -0.01).startswith("holds only"))
        self.assertTrue(S.grade_beyond("passed", None).startswith("holds only"))
        self.assertIsNone(S.grade_beyond("inconclusive", 0.01))
        lo, hi = S.share_interval(0.6, 0.6)
        self.assertAlmostEqual(lo, 0.36 / 0.72)
        self.assertAlmostEqual(hi, 0.36 / (0.72 * 0.8))

    def test_planted_effect_and_planted_null(self):
        rng = np.random.default_rng(8)
        r = S.score(rows_from(synth(rng, 0.4, 0.9)), B=500)
        self.assertEqual(r["question_2_all"]["label"], "registered test")
        self.assertEqual(r["question_2_all"]["result"], "passed")
        self.assertLessEqual(r["question_2_all"]["above_zero_down_to_reliability"], 0.8)
        self.assertEqual(r["question_2_all"]["grade"], "firm")
        self.assertEqual(len(r["low_search_index"]["CAR"]), 7)
        self.assertEqual(r["secondary"]["without_low_search_index"]["n"], 96 - 15)
        self.assertEqual(r["question_1_cars"]["n"], 46)
        self.assertEqual(r["question_1_cars"]["result"], "met")
        r = S.score(rows_from(synth(rng, 0.9, 0.0)), B=500)
        self.assertNotEqual(r["question_2_all"]["result"], "passed")
        self.assertEqual(r["question_1_cars"]["share_result"], "size explains most of it")

    def test_primary_is_the_corrected_partial(self):
        r = S.score(rows_from(synth(np.random.default_rng(3), 0.6, 0.5)), B=300)["question_2_all"]
        self.assertEqual(r["partial"], r["by_reliability_of_size"]["0.8"]["partial"])
        self.assertLess(r["partial"], r["uncorrected"]["partial"])

    def test_small_sample_is_labeled_exploratory(self):
        rows = rows_from(synth(np.random.default_rng(9), 0.4, 0.5))
        for r in rows[:14]:
            r["search_4w"] = None
        out = S.score(rows, B=200)
        self.assertTrue(out["question_2_all"]["label"].startswith("exploratory"))
        self.assertTrue(out["question_1_cars"]["label"].startswith("exploratory"))
        self.assertEqual(len(out["dropped_units"]), 14)

    def test_same_seed_same_result(self):
        rows = rows_from(synth(np.random.default_rng(10), 0.4, 0.5))
        self.assertEqual(S.score(rows, B=200), S.score(rows, B=200))


class Guard(unittest.TestCase):
    def test_refuses_without_tag(self):
        with mock.patch.object(S.subprocess, "run", return_value=mock.Mock(returncode=0, stdout="")):
            with self.assertRaises(SystemExit):
                S.guard()

    def test_manifest_must_be_the_tagged_one_and_complete(self):
        with tempfile.TemporaryDirectory() as d:
            here = Path(d)
            for f in S.LOCKED + ["anchor/osf_anchor.json"]:
                (here / f).parent.mkdir(parents=True, exist_ok=True)
                (here / f).write_text(f)
            man = here / "prereg/LOCK_MANIFEST.sha256"
            full = "".join(f"{S.sha256(here / f)}  {f}\n" for f in S.LOCKED)

            def run(tagged, local="abc"):
                def fake(cmd, **kw):
                    if "ls-remote" in cmd:
                        return mock.Mock(returncode=0, stdout=f"abc\trefs/tags/{S.TAG}\n")
                    if "rev-parse" in cmd:
                        return mock.Mock(returncode=0, stdout=local + "\n")
                    return mock.Mock(returncode=0, stdout=tagged.encode())
                with mock.patch.object(S.subprocess, "run", side_effect=fake), mock.patch.object(S, "HERE", here):
                    S.guard()

            man.write_text(full)
            run(full)
            for text, tagged, local in ((full, full, "zzz"), (full, "", "abc"), ("", "", "abc"),
                                        (full[:-1].rsplit("\n", 1)[0] + "\n",) * 2 + ("abc",)):
                man.write_text(text)
                with self.assertRaises(SystemExit):
                    run(tagged, local)
            man.write_text(full)
            (here / S.LOCKED[0]).write_text("changed")
            with self.assertRaises(SystemExit):
                run(full)


class Archive(unittest.TestCase):
    """The whole path from raw answers to result, on invented answers."""

    def test_assemble(self):
        units = S.load_units()
        ans = {"CAR": [{"frame_id": "q1", "text": "**Toyota** and Land\u00a0Rover"}, {"frame_id": "q4", "text": "Kia"}],
               "QSR": [{"frame_id": "q1", "text": "Carl\u2019s Jr. and KFC"}, {"frame_id": "q6", "text": "none"}]}
        search = {(u["category"], u["unit_id"]): {"search_4w": 1.0, "search_52w": 2.0} for u in units}
        rows = {r["unit_id"]: r for r in S.assemble(units, ans, search)}
        name = {u["brand"]: u["unit_id"] for u in units}
        self.assertEqual(sum(r["inc_all"] > 0 for r in rows.values()), 5)
        self.assertEqual(rows[name["Kia"]]["inc_other"], 1.0)
        self.assertGreater(rows[name["Toyota"]]["size"], rows[name["McLaren"]]["size"])


if __name__ == "__main__":
    unittest.main()

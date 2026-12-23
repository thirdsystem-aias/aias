#!/usr/bin/env python3
"""test_v1_38.py -- made-up answers and the frozen inputs. No answer of v0.68 is read, no model is called, nothing is written."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config_v1_38 as K   # noqa: E402
import freeze_v1_38 as F   # noqa: E402
import lock_v1_38 as L   # noqa: E402
import power_v1_38 as W   # noqa: E402
import score_v1_38 as R   # noqa: E402
import stats_v1_38 as T   # noqa: E402

TABLE = R.brands()
WORLD = list(F.C68.brands().items())


def fake(rate=lambda s, b, m: 0.1, seed=1, models=tuple(K.NEW_MODELS + K.OLD_MODELS), runs=K.RUNS):
    """Coded rows in the form of v0.68's file."""
    rng, out = np.random.default_rng(seed), []
    for s, bl in WORLD:
        for m in models:
            for q in range(6):
                for r in range(1, runs + 1):
                    for k, _ in bl:
                        x = str(int(rng.random() < rate(s, k, m)))
                        out.append({"call_id": f"{s}|{q}|{m}|{r}", "substrate": s, "brand": k, "model": m, "run": str(r), "frame_id": str(q), "published": x, "mentioned": x})
    return out


ROWS = fake()
STAND = {(b["substrate"], b["key"]): float(b["standing"]) for b in TABLE}


class Inputs(unittest.TestCase):
    def test_files_are_what_the_archive_gives(self):
        for n, rows in F.build().items():
            self.assertEqual(F.FILES[n].read_text(encoding="utf-8"), F.text_of(rows), n)

    def test_standing_is_the_one_v0_70s_own_code_gives(self):
        with tempfile.TemporaryDirectory() as d:
            for f in ("score", "config", "lock"):
                (Path(d) / f"{f}_v0_70.py").write_bytes(F.git_bytes(K.V70[0], f"osf/v70/scripts/{f}_v0_70.py"))
            (Path(d) / "coded.csv").write_bytes(F.git_bytes(K.V70[0], K.V70[1]))
            code = ("import sys, json; sys.path.insert(0, sys.argv[1]); import score_v0_70 as S\n"
                    "v = S.measure(S.gather(S.read(S.K.Path(sys.argv[1]) / 'coded.csv'))[0])[3]\n"
                    "print(json.dumps({c + '|' + u: [x.get(m, (0, 0))[1] for m in S.K.MODELS] for (c, u), x in v.items()}))")
            out = json.loads(subprocess.run([sys.executable, "-B", "-c", code, d], capture_output=True, text=True, check=True).stdout)
        for b in TABLE:
            want = out.get("v0." + b["substrate"][1:] + "|" + b["key"], [0, 0, 0])
            np.testing.assert_allclose([float(b["standing_" + q]) for q in K.SEATS], want, atol=1e-8)

    def test_34_brands_none_closed_or_leaving(self):
        self.assertEqual(len(TABLE), 34)
        self.assertEqual({b["group"] for b in TABLE}, {"rarely", "never"})
        self.assertFalse({"Jaguar", "Polestar", "Fisker", "Mercury"} & {b["brand"] for b in TABLE})
        self.assertTrue(all(float(b["past_rate"]) < K.ONE_IN_SIX for b in TABLE))
        self.assertTrue(all(b["past_answers_" + q] == "36" for b in TABLE for q in K.SEATS))

    def test_questions_are_the_same_in_the_past_and_the_new_answers(self):
        new = {(p["substrate"], p["frame_id"]): p["prompt"] for p in map(json.loads, open(K.ROOT / "osf/v68/prereg/probes_v0_68.jsonl", encoding="utf-8"))}
        for w, (ref, path, _) in K.WAVES.items():
            wave = F.git_bytes(ref, path.split("/data/")[0] + f"/prereg/probes_v0_{path.split('/v')[1][:2]}.jsonl").decode("utf-8")
            old = {(p["substrate"], p["frame_id"]): p["prompt"] for p in map(json.loads, wave.splitlines()) if p["phase"] == "B"}
            for k in new:
                self.assertEqual(new[k], old[k], (w, k))

    def test_ties_and_notes_name_brands_of_the_table(self):
        names = {(b["substrate"], b["brand"]) for b in TABLE}
        self.assertTrue(set(K.TIED) <= names and set(K.NAME_NOTES) <= names)

    def test_skincare_and_makeup_are_never_mixed(self):
        got = {b["brand"]: b["category"] for b in TABLE}
        self.assertEqual((got["Dior Beauty"], got["Chanel Beauty"], got["Est\u00e9e Lauder"], got["Rare Beauty"], got["Tom Ford Beauty"]), ("skincare",) * 4 + ("cosmetics",))
        rows = fake(lambda s, b, m: 1.0 if s == "v21" else 0.0)          # every makeup brand named in every makeup answer
        N, _ = R.join(TABLE, rows, K.NEW_MODELS)
        self.assertEqual({b["brand"] for b, n in zip(TABLE, N) if n.sum() > 0}, {b["brand"] for b in TABLE if b["category"] == "cosmetics"})

    def test_every_registry_name_is_counted_by_both_coders(self):
        n = list(csv.DictReader(open(F.FILES["names"], encoding="utf-8")))
        for b in TABLE:
            self.assertTrue(any(x["spelling"] == b["brand"] and x["counted_in_v0_70_lists"] == x["counted_in_v0_68_answers"] == "1" for x in n if x["brand"] == b["brand"]), b["brand"])


class Statistic(unittest.TestCase):
    def test_partial_equals_the_correlation_of_residuals(self):
        rng = np.random.default_rng(3)
        g = np.repeat(["a", "b", "c"], [12, 10, 8])
        s, n, p = rng.normal(size=30), rng.normal(size=30), rng.normal(size=30).round(1)
        a, b, c = (T.centred(x, g) for x in (s, n, p))
        res = lambda y: y - c * (c @ y) / (c @ c)      # noqa: E731
        self.assertAlmostEqual(T.partial(s, n, p, g), np.corrcoef(res(a), res(b))[0, 1], places=10)

    def test_direction(self):
        S, P, g = R.arrays(TABLE)
        self.assertGreater(T.partial(S.mean(1), S.mean(1) + 1, P.mean(1), g), .99)
        self.assertLess(T.partial(S.mean(1), -S.mean(1), P.mean(1), g), -.99)

    def test_one_verdict_for_every_case(self):
        ok, bad = {"x": .3}, {"x": .15}
        for (r, p, c, n), want in {(.4, .01, 1, 34): "CONFIRMED", (.4, .06, 1, 34): "UNDETERMINED", (.4, .01, 0, 34): "UNDETERMINED", (.29, .01, 1, 34): "UNDETERMINED",
                                   (.09, .3, 1, 34): "FALSIFIED", (.10, .3, 1, 34): "UNDETERMINED", (.4, .01, 1, 27): "UNDETERMINED", (np.nan, np.nan, 1, 34): "UNDETERMINED"}.items():
            self.assertEqual(T.verdict(r, p, ok if c else bad, n, .25, 20), want)
        self.assertEqual(T.verdict(.4, .01, {"x": np.nan}, 34, .6, 20), "UNDETERMINED")
        self.assertEqual(T.verdict(.09, .3, ok, 34, .45, 20), "UNDETERMINED")      # a low estimate with a wide interval
        self.assertEqual(T.verdict(.09, .3, ok, 34, np.nan, 20), "UNDETERMINED")
        self.assertEqual((T.verdict(-.3, .9, ok, 34, .1, 11), T.verdict(.6, .001, ok, 34, .8, 11)), ("UNDETERMINED",) * 2)      # too few brands named at all

    def test_interval_equals_the_slow_way(self):
        S, P, g = R.arrays(TABLE)
        s, p, n, rng, idx = S.mean(1), P.mean(1), np.random.default_rng(5).binomial(216, .03, 34) / 216, np.random.default_rng(9), [np.where(g == k)[0] for k in np.unique(g)]
        out = []
        I = [q[rng.integers(0, len(q), (300, len(q)))] for q in idx]
        for d in range(300):
            i = np.concatenate([x[d] for x in I])
            out.append(T.partial(s[i], n[i], p[i], g[i]))
        np.testing.assert_allclose(T.interval(s, n, p, g, 300, 9), np.nanpercentile(out, [2.5, 97.5]), atol=1e-9)

    def test_self_agreement_alone_fails_the_other_models_check(self):
        g, rng = np.repeat(["a", "b"], 200), np.random.default_rng(2)
        S, P = rng.normal(size=(400, 3)), rng.normal(size=(400, 3))
        ch = T.checks(S, P, S + 0, g)
        self.assertGreater(ch["the two unchanged models"], .9)
        self.assertLess(abs(ch["the other models"]), .1)

    def test_power_file_is_from_this_rule(self):
        p = json.loads((K.PREREG / "power_v1_38.json").read_text(encoding="utf-8"))
        self.assertEqual([r["world"] for r in p["rows"]], [w[0] for w in W.WORLDS])
        rng, D, i = np.random.default_rng([W.SEED, 0]), W.real(), 0
        self.assertLess(max(r["confirmed"] for r in p["rows"] if r["a_confirmed_would_be_wrong"] and "Google" not in r["world"] and "itself" not in r["world"]), .06)
        self.assertEqual(T.test(*W.part_a(rng, D), draws=99)["brands"], 34 + i)


class Join(unittest.TestCase):
    def test_a_full_run(self):
        res, rows = R.score(TABLE, ROWS, draws=200)
        self.assertEqual(set(res["answers"].values()), {72})
        self.assertIn(res["H_Bench_Next"]["verdict"], ("CONFIRMED", "FALSIFIED", "UNDETERMINED"))
        self.assertEqual(len(rows), 34)
        self.assertEqual(res["described_without_a_verdict"]["older_models_of_v0_68"]["brands"], 34)
        json.dumps(R.clean(res), allow_nan=False)

    def test_a_strong_link_confirms_and_none_does_not(self):
        rows = fake(lambda s, b, m: .02 + .6 * STAND.get((s, b), 0))
        self.assertEqual(R.score(TABLE, rows, draws=500)[0]["H_Bench_Next"]["verdict"], "CONFIRMED")
        rows = fake(lambda s, b, m: .4 - .4 * STAND.get((s, b), 0))
        self.assertEqual(R.score(TABLE, rows, draws=500)[0]["H_Bench_Next"]["verdict"], "FALSIFIED")

    def test_the_rate_is_the_share_of_answers(self):
        N, n = R.join(TABLE, ROWS, K.NEW_MODELS)
        b = next(i for i, x in enumerate(TABLE) if x["brand"] == "Nissan")
        want = np.mean([int(r["mentioned"]) for r in ROWS if r["substrate"] == "v22" and r["brand"] == "Nissan" and r["model"] == K.NEW_MODELS[1]])
        self.assertAlmostEqual(N[b, 1], want)

    def test_a_missing_or_renamed_brand_stops(self):
        for change in (lambda r: None if r["brand"] == "Goop" else r, lambda r: {**r, "brand": "Bacardi"} if r["brand"] == "S06" else r,
                       lambda r: None if r["brand"] == "Lucid" and r["run"] == "3" else r):
            with self.assertRaises(SystemExit) as e:
                R.join(TABLE, [x for x in map(change, ROWS) if x], K.NEW_MODELS)
            self.assertIn("STOP: name mismatch", str(e.exception))

    def test_a_changed_brand_table_stops(self):
        with self.assertRaises(SystemExit):
            R.join(TABLE[1:], ROWS, K.NEW_MODELS)

    def test_a_short_category_leaves_and_too_few_brands_give_no_verdict(self):
        few = [r for r in ROWS if not (r["substrate"] == "v22" and r["model"] == K.NEW_MODELS[0] and int(r["run"]) > 10)]      # cars: 60 of 72
        res, _ = R.score(TABLE, few, draws=100)
        self.assertEqual((res["categories_left_out"], res["H_Bench_Next"]["brands"]), (["cars"], 31))
        few = [r for r in ROWS if not (r["substrate"] == "v20" and r["model"] == K.NEW_MODELS[0] and int(r["run"]) > 10)]
        self.assertEqual(R.score(TABLE, few, draws=100)[0]["H_Bench_Next"]["verdict"], "UNDETERMINED")
        gone = [r for r in ROWS if r["model"] != K.NEW_MODELS[2]]
        self.assertEqual(R.score(TABLE, gone, draws=100)[0]["H_Bench_Next"]["verdict"], "UNDETERMINED")

    def test_older_seat_empty_is_no_problem(self):
        res, _ = R.score(TABLE, [r for r in ROWS if r["model"] != "gpt-4o"], draws=100)
        self.assertEqual(res["described_without_a_verdict"]["older_models_of_v0_68"]["models"], ["claude-opus-4-5", "gemini-2.5-flash-lite"])

    def test_codes_must_match_the_locked_coder(self):
        a = ROWS[:500]
        self.assertTrue(R.same_codes(a, [dict(r) for r in a]))
        self.assertFalse(R.same_codes(a, [{**r, "mentioned": 1 - int(r["mentioned"])} if i == 7 else r for i, r in enumerate(a)]))
        self.assertFalse(R.same_codes(a, a[:-1]))
        self.assertFalse(R.same_codes(a + a[:1], a))


class Guard(unittest.TestCase):
    """Each condition alone is enough to refuse."""
    def world(self, tags, anchor="c1", done=False, branch=True):
        d = Path(tempfile.mkdtemp())
        (d / "anchor.json").write_text(json.dumps({"commit": anchor})) if anchor else None
        (d / "out.json").write_text("{}") if done else None
        g = lambda *a: subprocess.CompletedProcess(a, 0, "abc\trefs/heads/v0.68\n" if branch else "", "")      # noqa: E731
        return mock.patch.multiple(R, OUT=d / "out.json", TABLE=d / "t.csv", ANCHOR_FILE=d / "anchor.json", lock_commit=lambda: "c1", on_origin=tags.get, git=g)

    def test_guard(self):
        good = {K.V68_LOCK: K.V68_LOCK_COMMIT + "9", K.V68_ACQ: "acq"}
        with self.world(good):
            self.assertEqual(R.guard()[:3], ("c1", "acq", "abc"))
        for w, say in ((self.world(good, done=True), "already run"), (self.world(good, anchor=None), "anchor file is missing"), (self.world(good, anchor="c2"), "doesn't name"),
                       (self.world({K.V68_LOCK: good[K.V68_LOCK]}), K.V68_ACQ), (self.world({**good, K.V68_LOCK: "ffff"}), K.V68_LOCK), (self.world(good, branch=False), "branch")):
            with w, self.assertRaises(SystemExit) as e:
                R.guard()
            self.assertIn(say, str(e.exception))

    def test_a_missing_coded_file_refuses(self):
        with self.assertRaises(SystemExit) as e:
            R.show(K.V68_LOCK_COMMIT, K.V68_CODED, "v0.68's coded file")
        self.assertIn("is missing", str(e.exception))

    def test_no_tag_no_lock(self):
        with mock.patch.object(L, "on_origin", lambda t: None), self.assertRaises(SystemExit):
            L.lock_commit()

    def test_timing(self):
        a = {"written_utc": "2026-12-23T14:00:00+00:00"}
        self.assertTrue(R.timing(a, [{"started_utc": "2026-12-23T14:00:01+00:00"}, {"started_utc": None}])["locked_before_the_first_answer"])
        self.assertFalse(R.timing(a, [{"started_utc": "2026-12-23T14:30:00Z"}, {"started_utc": "2026-12-23T13:59:59+00:00"}])["locked_before_the_first_answer"])

    def test_nothing_private_in_the_kit(self):
        bad = ["/Us" + "ers/", "_work" + "trees", "_runner" + "_tmp", "Sam" + "sung", "sk" + "-ant", "AI" + "za"]
        for p in K.STUDY.rglob("*"):
            if p.is_file() and "__pycache__" not in p.parts and p.suffix in (".py", ".csv", ".json", ".md"):
                t = p.read_text(encoding="utf-8")
                t = t.split("## 9. Declarations")[0] if p.name.startswith("PRE_REG") else t
                self.assertFalse([x for x in bad if x in t], p.name)


if __name__ == "__main__":
    unittest.main()

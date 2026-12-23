#!/usr/bin/env python3
"""test_v1_39.py -- made-up answers and the frozen inputs. No answer of v0.68 is read, no model is called, nothing is written."""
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
import config_v1_39 as K   # noqa: E402
import freeze_v1_39 as F   # noqa: E402
import lock_v1_39 as L   # noqa: E402
import power_v1_39 as W   # noqa: E402
import score_v1_39 as R   # noqa: E402
import stats_v1_39 as T   # noqa: E402

TABLE = R.brands()
WORLD = list(F.C68.brands().items())
ALL = K.OLD + [K.STAND_IN] + K.NEW


def fake(rate, seed=1):
    rng, out = np.random.default_rng(seed), []
    for s, bl in WORLD:
        for m in ALL:
            for q in range(6):
                for r in range(1, K.RUNS + 1):
                    for k, _ in bl:
                        x = str(int(rng.random() < rate(s, k, m)))
                        out.append({"call_id": f"{s}|{q}|{m}|{r}", "substrate": s, "brand": k, "model": m, "run": str(r), "frame_id": str(q), "published": x, "mentioned": x})
    return out


RATE = {}
for _b in TABLE:
    for _i, _m in enumerate(K.OLD + [K.STAND_IN]):
        RATE[(_b["substrate"], _b["key"], _m)] = (int(_b[f"november|{_m}"]) + int(_b[f"december|{_m}"])) / 12
    for _m, _p in zip(K.NEW, K.NEW_PAST):
        RATE[(_b["substrate"], _b["key"], _m)] = (int(_b[f"november|{_p}"]) + int(_b[f"december|{_p}"])) / 36
ROWS = fake(lambda *k: RATE[k])                                              # v0.68 repeats the archive
SAME = fake(lambda s, k, m: RATE[(s, k, K.NEW[0])], 2)                      # no jump at all


class Inputs(unittest.TestCase):
    def test_files_are_what_the_archive_gives(self):
        for n, rows in F.build().items():
            self.assertEqual(F.FILES[n].read_text(encoding="utf-8"), F.text_of(rows), n)

    def test_brands(self):
        self.assertEqual((len(TABLE), sum(b["in_the_test"] == "1" for b in TABLE), sum(b["tie"] == "1" for b in TABLE)), (112, 97, 25))
        self.assertEqual(next(b["in_the_test"] for b in TABLE if b["brand"] == "Mercury"), "0")

    def test_every_archived_answer_came_from_the_model_asked_for(self):
        m = list(csv.DictReader(open(F.FILES["models"], encoding="utf-8")))
        self.assertEqual(len(m), 14)
        self.assertEqual({x["answers_used"] for x in m if x["generation"] == "older"}, {"30"})
        self.assertEqual({x["answers_used"] for x in m if x["generation"] == "newest"}, {"90"})
        self.assertTrue(all(x["answered_as"].startswith(x["asked_for"]) and ";" not in x["answered_as"] for x in m))

    def test_the_two_archived_dates_share_no_answer_file(self):
        self.assertEqual(len({v[1] for v in K.OLD_ROUNDS.values()} | {v[1] for v in K.NEW_ROUNDS.values()}), 4)


class Statistic(unittest.TestCase):
    def setUp(self):
        self.o, self.n, self.g = W.data()

    def test_perfect_return(self):
        t = T.test(self.o, self.n, self.o, self.n, self.g, draws=50)
        self.assertAlmostEqual(t["H_Jump_Travels"]["r"], 1)
        self.assertAlmostEqual(t["H_Jump_Travels"]["checks"]["size"], 1)
        self.assertAlmostEqual(t["H_Own_Jump_Helps"]["gain"], 1)
        self.assertEqual({t[h]["verdict"] for h in t}, {"CONFIRMED"})

    def test_a_scale_change_alone_leaves_nothing(self):
        o = np.repeat(np.linspace(.02, .98, 97)[:, None], 3, 1)
        n = o + .5 * (o - .5) * o * (1 - o)                                   # a cubic stretch
        self.assertLess(np.abs(T.left(n.mean(1) - o.mean(1), o.mean(1), self.g)).max(), 1e-9)
        w = np.array([{"v19": .9, "v20": -.6, "v21": 1.2, "v22": 0, "v23": -.9}[c] for c in self.g])[:, None]
        n = o + w * (o - .5) * o * (1 - o)                                    # another stretch in every category
        self.assertLess(np.abs(T.left(n.mean(1) - o.mean(1), o.mean(1), self.g)).max(), 1e-9)

    def test_one_vendor_alone_is_not_enough(self):
        for i, v in enumerate(("Anthropic", "OpenAI", "Google")):
            n2 = self.o.copy()
            n2[:, i] = self.n[:, i]                                           # only this vendor's models jump again
            t = T.test(self.o, self.n, self.o, n2, self.g, draws=50)["H_Jump_Travels"]
            self.assertTrue(np.isnan(t["checks"]["without " + v]))
            self.assertNotEqual(t["verdict"], "CONFIRMED")

    def test_one_verdict_for_every_case(self):
        ok = {"x": .3, K.STRICT[0]: .5, "size": .5}
        self.assertEqual(T.verdict_jump(.29, .5, ok, 97), "UNDETERMINED")       # low, and the interval still reaches the bar
        for r, ch, n, want in ((.5, ok, 97, "CONFIRMED"), (.49, ok, 97, "UNDETERMINED"), (.29, ok, 97, "FALSIFIED"), (.9, {**ok, "x": .29}, 97, "UNDETERMINED"), (.9, {**ok, "size": .49}, 97, "UNDETERMINED"),
                               (.9, {**ok, K.STRICT[0]: .4}, 97, "UNDETERMINED"), (.9, ok, 59, "UNDETERMINED"), (np.nan, ok, 97, "UNDETERMINED")):
            self.assertEqual(T.verdict_jump(r, .49, ch, n), want)
        for x, lo, hi, n, want in ((.2, .01, .4, 97, "CONFIRMED"), (.2, -.01, .4, 97, "UNDETERMINED"), (.15, .1, .19, 97, "UNDETERMINED"), (.09, .05, .19, 97, "FALSIFIED"), (.09, .05, .2, 97, "UNDETERMINED"), (.3, .1, .4, 59, "UNDETERMINED"), (np.nan, 0, 0, 97, "UNDETERMINED")):
            self.assertEqual(T.verdict_gain(x, lo, hi, n), want)

    def test_intervals_equal_the_slow_way(self):
        a, b, _, _ = T.jumps(self.o, self.n, self.o, self.n[:, [1, 2, 0]] * .8)
        g, rng, d = self.g, np.random.default_rng(5), []
        I = [q[rng.integers(0, len(q), (200, len(q)))] for q in (np.where(g == c)[0] for c in np.unique(g))]
        for k in range(200):
            i = np.concatenate([x[k] for x in I])
            d.append((T.corr(a[i], b[i], g[i]), T.gain(a[i], b[i], g[i])))
        np.testing.assert_allclose(T.intervals(a, b, g, 5, 200), np.percentile(d, [2.5, 97.5], axis=0).T, atol=1e-9)

    def test_the_strict_checks_exist(self):
        self.assertTrue(set(K.STRICT) <= set(T.checks(self.o, self.n, self.o, self.n, self.g)))

    def test_power_file(self):
        p = json.loads((K.PREREG / "power_v1_39.json").read_text(encoding="utf-8"))["rows"]
        self.assertEqual([r["world"] for r in p], [w[0] for w in W.WORLDS])
        text = (K.PREREG / "PRE_REGISTRATION_v1_39.md").read_text(encoding="utf-8")
        for r in p:                                                           # every row of section 6 is the file's
            self.assertIn("| " + " | ".join([r["world"], f"{r['r']:.2f}"] + [f"{100 * r[k]:.0f}%" for k in ("confirmed", "undetermined", "falsified", "confirmed_by_the_draft_rule", "gain", "gain_confirmed", "gain_falsified")]) + " |", text)
        hard = ("very much", "in its own way", "stretched too")
        self.assertLess(max(r["confirmed"] for r in p if r["a_confirmed_would_be_wrong"] and not r["world"].endswith(hard)), .05)


class Join(unittest.TestCase):
    def test_a_repeat_confirms_and_no_jump_falsifies(self):
        res, rows = R.score(TABLE, ROWS, draws=200)
        self.assertEqual((res["H_Jump_Travels"]["verdict"], res["H_Own_Jump_Helps"]["verdict"], len(rows)), ("CONFIRMED", "CONFIRMED", 97))
        json.dumps(R.clean(res), allow_nan=False)
        res, _ = R.score(TABLE, SAME, draws=200)
        self.assertEqual((res["H_Jump_Travels"]["verdict"], res["H_Own_Jump_Helps"]["verdict"]), ("FALSIFIED", "FALSIFIED"))

    def test_the_jump_is_newest_minus_older(self):
        _, rows = R.score(TABLE, ROWS, draws=50)
        x = next(r for r in rows if r["brand"] == "Rhode")
        self.assertGreater(x["archive_jump"], .3)
        self.assertAlmostEqual(x["v0_68_jump"], x["v0_68_newest"] - x["v0_68_older"], places=3)

    def test_the_stand_in_takes_the_seat_on_both_sides(self):
        few = [r for r in ROWS if not (r["model"] == "gpt-4o" and int(r["run"]) > 10)]
        res, rows = R.score(TABLE, few, draws=50)
        self.assertEqual(res["older_models"], ["claude-opus-4-5", "gpt-4o-mini", "gemini-2.5-flash-lite"])
        self.assertAlmostEqual(next(r["archive_older"] for r in rows if r["brand"] == "Rhode"), np.mean([RATE[("v20", "Rhode", m)] for m in res["older_models"]]), places=3)
        for gone in (["gpt-4o", "gpt-4o-mini"], ["claude-opus-4-5"], ["gemini-4-carbon"]):
            res, _ = R.score(TABLE, [r for r in ROWS if r["model"] not in gone], draws=50)
            self.assertEqual((res["H_Jump_Travels"]["verdict"], res["H_Own_Jump_Helps"]["verdict"]), ("UNDETERMINED",) * 2)

    def test_a_short_category_leaves(self):
        few = [r for r in ROWS if not (r["substrate"] == "v22" and r["model"] == K.NEW[0] and int(r["run"]) > 10)]
        res, rows = R.score(TABLE, few, draws=50)
        self.assertEqual(res["categories_left_out"], ["cars"])
        self.assertFalse([r for r in rows if r["category"] == "cars"])

    def test_a_missing_renamed_or_new_brand_stops(self):
        for change in (lambda r: None if r["brand"] == "Goop" else r, lambda r: {**r, "brand": "Bacardi"} if r["brand"] == "S06" else r, lambda r: None if r["brand"] == "Sony" and r["run"] == "3" else r):
            with self.assertRaises(SystemExit) as e:
                R.join(TABLE, [x for x in map(change, ROWS) if x], ALL)
            self.assertIn("STOP: name mismatch", str(e.exception))

    def test_codes_must_match_the_locked_coder(self):
        a = ROWS[:500]
        self.assertTrue(R.same_codes(a, [dict(r) for r in a]))
        self.assertFalse(R.same_codes(a, [{**r, "mentioned": 1 - int(r["mentioned"])} if i == 7 else r for i, r in enumerate(a)]))
        self.assertFalse(R.same_codes(a, a[:-1]))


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

    def test_no_tag_no_lock(self):
        with mock.patch.object(L, "on_origin", lambda t: None), self.assertRaises(SystemExit):
            L.lock_commit()

    def test_timing(self):
        a = {"written_utc": "2026-12-23T14:00:00+00:00"}
        self.assertTrue(R.timing(a, [{"started_utc": "2026-12-23T14:00:01+00:00"}])["locked_before_the_first_answer"])
        self.assertFalse(R.timing(a, [{"started_utc": "2026-12-23T13:59:59Z"}])["locked_before_the_first_answer"])

    def test_nothing_private_in_the_kit(self):
        bad = ["/Us" + "ers/", "_work" + "trees", "_runner" + "_tmp", "Sam" + "sung", "sk" + "-ant", "AI" + "za"]
        for p in K.STUDY.rglob("*"):
            if p.is_file() and "__pycache__" not in p.parts and p.suffix in (".py", ".csv", ".json", ".md"):
                t = p.read_text(encoding="utf-8")
                t = t.split("## 9. Declarations")[0] if p.name.startswith("PRE_REG") else t
                self.assertFalse([x for x in bad if x in t], p.name)


if __name__ == "__main__":
    unittest.main()

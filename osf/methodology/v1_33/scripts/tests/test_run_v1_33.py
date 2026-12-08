"""v1.33 tests of the run script (section 7, "Code written after the lock"): the fixture oracle of
dryrun/expected_v1_33.json (1e-9), S-SPLIT's halves, the exactly-once guard (second run, missing tags, scorer
mismatch, run condition), PG1b, the local null loop against the scorer's, S-CAP5's cap, and an end-to-end run on
synthetic v1.21-shaped outputs written by v1.21's own functions (fixtures_v1_33.py). No real data is read.

Run from the repository root:
    python3 -m unittest discover -s osf/methodology/v1_33/scripts/tests -p 'test_*.py'
"""
import csv
import io
import json
import math
import sys
import unittest
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import fixtures_v1_33 as F  # noqa: E402
import io_v1_33 as IO  # noqa: E402
import run_v1_33 as R  # noqa: E402
import score_v1_33 as M  # noqa: E402

OK_SCORER = lambda: (True, "a" * 64, "a" * 64)  # noqa: E731
DEV = "# DEVIATIONS\n\n## Entry 9 (test)\nPablo's decision to run (synthetic test).\n"


def synthetic_reader(fx):
    """v0.45-shaped files built from the synthetic fixture: the two unit tables, the flips files and the coded
    Phase B tables (substrate, brand, condition, frame_id, mentioned)."""
    cmap = M.load_channel_map()
    flips = json.dumps({"by_cell": {"B|v0.20|B1|gpt-6-astra|S0": 3, "B|v0.21|B2|gemini-4-argon|S0": 2,
                                    "B|v0.20|B1|gpt-6-astra|S1": 4}}).encode()
    coded = {}
    stems = {"v0.19": "v19", "v0.20": "v20", "v0.21": "v21", "v0.22": "v22", "v0.23": "v23"}
    for cat, stem in stems.items():
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator="\n")
        w.writerow(["call_id", "substrate", "brand", "model", "condition", "run", "probe_id", "frame_id", "mentioned"])
        for r in F.make_wave(7, "t5", lambda *a: 0, cats=[cat])[1]:
            w.writerow([r["answer_id"], cat, r["brand"], r["model"], "S0", r["run_idx"], r["frame"], r["frame"], "1"])
        coded[f"{R.V45_CODED_T5}/{stem}_phase_b.csv"] = buf.getvalue().encode()

    def reader(ref, rel):
        if rel in (IO.V45_LOCKED_REL, IO.V45_SQ_REL):
            return fx["presence_locked"]
        if rel.endswith("flips_t5_SQ.json") or rel.endswith("flips_t4_SQ.json"):
            return flips
        return coded[rel]
    return reader


class Oracle(unittest.TestCase):
    """Section 7: every number of dryrun/expected_v1_33.json reproduced to 1e-9 through the real loading path."""

    def test_expected_record_reproduced(self):
        res = R.check_expected(R.FIXTURES, workers=4)
        self.assertEqual(res["mismatches"], [])
        self.assertTrue(res["passes"])
        self.assertLessEqual(res["max_abs_diff"], 1e-9)
        self.assertGreater(res["n_numbers"], 1000)


class Split(unittest.TestCase):
    """Section 7 property test: S-SPLIT's halves are disjoint, cover every answer and differ in size by at most one
    per stratum (half A takes the rounded-up half)."""

    def test_halves(self):
        rows, _ = F.make_wave(11, "t5", F.valence_fn_random(11, 6)[0])
        cmap = M.load_channel_map()
        ach = {r["answer_id"]: cmap[r["category"]][r["answer_id"].split("|")[1]] for r in rows}
        # drop some answers so that strata have odd sizes
        drop = {a for i, a in enumerate(sorted(ach)) if i % 7 == 0}
        rows = [r for r in rows if r["answer_id"] not in drop]
        half = R.split_halves(rows, ach)
        answers = {r["answer_id"] for r in rows}
        self.assertEqual(set(half), answers)                       # cover every answer
        self.assertTrue(set(half.values()) <= {"A", "B"})          # one half each (disjoint)
        strata = defaultdict(Counter)
        for r in rows:
            strata[(r["category"], r["model"], ach[r["answer_id"]])]
        per = defaultdict(lambda: Counter())
        for a in answers:
            r = next(x for x in rows if x["answer_id"] == a)
            per[(r["category"], r["model"], ach[a])][half[a]] += 1
        odd = 0
        for k, c in per.items():
            self.assertIn(c["A"] - c["B"], (0, 1), k)
            odd += (c["A"] + c["B"]) % 2
        self.assertGreater(odd, 0)
        self.assertEqual(R.split_halves(rows, ach), half)          # seeded


class Guard(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = F.build_v121_outputs()

    def _run(self, out, **kw):
        args = dict(reader=synthetic_reader(self.fx), out_dir=out, draws=5, refs=3, tag_check=lambda t: True,
                    scorer_check=OK_SCORER, t4_units_pin=self.fx["units_sha256"]["t4"], deviations_text=DEV,
                    decision_entry="9", pg0=lambda: {"passes": True, "synthetic": True}, with_sensitivities=False)
        args.update(kw)
        return R.run_study(self.fx["out"], **args)

    def test_refuses_missing_tags(self):
        for missing in IO.REQUIRED_TAGS:
            out = F.tmp_root() / "outputs"
            with self.assertRaises(M.Halt) as cm:
                self._run(out, tag_check=lambda t, m=missing: t != m)
            self.assertIn(missing, str(cm.exception))
            self.assertFalse((out / IO.SCORED_ONCE_NAME).exists())

    def test_refuses_scorer_mismatch(self):
        out = F.tmp_root() / "outputs"
        with self.assertRaises(M.Halt):
            self._run(out, scorer_check=lambda: (False, "b" * 64, "a" * 64))
        self.assertFalse(out.exists() and any(out.iterdir()))

    def test_real_scorer_matches_manifest(self):
        ok, got, want = IO.scorer_matches_manifest()
        self.assertTrue(ok)
        self.assertEqual(got, want)

    def test_not_run_without_pass_or_decision(self):
        out = F.tmp_root() / "outputs"
        vd = json.loads((self.fx["out"] / M._v121().VERDICTS_NAME).read_text())
        doc = self._run(out, decision_entry=None)
        if vd.get("GATE") == "PASS":
            self.assertNotEqual(doc["STUDY_VERDICT"], "NOT RUN")
        else:
            self.assertEqual(doc["STUDY_VERDICT"], "NOT RUN")
            self.assertFalse((out / IO.SCORED_ONCE_NAME).exists())

    def test_end_to_end_then_refuses_second_run(self):
        out = F.tmp_root() / "outputs"
        doc = self._run(out, with_sensitivities=True)
        self.assertIn(doc["STUDY_VERDICT"], M.VERDICTS)
        for g in ("PG1", "PG1b", "PG2", "PG4", "PG5"):
            self.assertTrue(doc["gates"][g]["passes"], g)
        self.assertTrue((out / IO.SCORED_ONCE_NAME).exists())
        rec = json.loads((out / IO.VERDICTS_V133).read_text())
        for k in ("H24_Lean_Replication", "H24_Lean_CrossQuestion", "H24_Lean_Presence", "H24_Structure",
                  "H24_Lean_J2", "sensitivities", "descriptives", "checks"):
            self.assertIn(k, rec)
        for s in ("S-APOS", "S-TIE", "S-COI", "SD", "S-NO19", "S-PLAINLEAN", "S-RAWLEAN", "S-PERM", "S_floor_2",
                  "S_floor_6", "S_w", "S_prior_0.1", "S_prior_10", "TONE_NV", "SU", "S-CAP5", "S-T4STRUCT",
                  "S-RAWSTRUCT", "S-V119NULL", "S-PCPERM", "S-LOCO"):
            self.assertIn(s, rec["sensitivities"])
        for d in ("per_wave_channel", "per_category_R_T", "per_fold_rho", "cross_channel_rho",
                  "tone_presence_map_t5", "lean_by_presence_tier_t5", "naming_balance", "S_SPLIT", "bootstrap_R_T"):
            self.assertIn(d, rec["descriptives"])
        self.assertTrue((out / IO.UNIT_TABLE_V133).exists())
        # S-NO19 leaves v0.19 out of U
        self.assertNotIn("v0.19", rec["sensitivities"]["S-NO19"]["H24_Lean_Replication"]["units_per_category"])
        # the scorer's switches are restored after the sensitivities
        self.assertEqual(float(M.round9([0.1234567891234])[0]), round(0.1234567891234, 9))
        with self.assertRaises(M.Halt):
            self._run(out)                                           # exactly once
        out2 = F.tmp_root() / "outputs"
        out2.mkdir(parents=True)
        (out2 / IO.VERDICTS_V133).write_text("{}")
        with self.assertRaises(M.Halt):
            self._run(out2)                                          # verdict file exists


class Pieces(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = F.build_v121_outputs(seed=133950)
        cls.L = IO.load_v121_outputs(cls.fx["out"], t4_units_pin=cls.fx["units_sha256"]["t4"])

    def test_pg1b(self):
        rec = R.pg1b(self.L["rows"], self.L["answer_channel"])
        self.assertTrue(rec["passes"])
        bad = {w: dict(v) for w, v in self.L["answer_channel"].items()}
        bad["t5"].pop(sorted(bad["t5"])[0])
        self.assertFalse(R.pg1b(self.L["rows"], bad)["passes"])

    def test_local_null_loop_equals_scorer(self):
        rows, ach = self.L["rows"], self.L["answer_channel"]
        p = R.lean_stats(rows, ach, "J1", 0, 0, 0)
        U = p["_U"]
        self.assertGreaterEqual(len(U), 3)
        B = {w: M.banks(rows[w], ach[w]) for w in R.WAVES}
        for kind in ("label", "shuffle"):
            a = R.null_p(kind, B["t4"], B["t5"], U, p["R_T"], 7, 15)
            b = R.null_p(kind, B["t4"], B["t5"], U, p["R_T"], 7, 15, force_local=True)
            self.assertEqual(a[0], b[0])
            self.assertLessEqual(abs(a[1] - b[1]), 1e-12)

    def test_cap5(self):
        units = {u["unit_id"]: u for u in self.fx["units"]["t5"]}
        keep = R.cap5_keep(units)
        per = Counter((units[k]["set"], units[k]["wave"], units[k]["brand"]) for k in keep)
        n = Counter((u["set"], u["wave"], u["brand"]) for u in units.values())
        self.assertEqual(dict(per), {k: min(v, 36) for k, v in n.items()})    # at most 36, all where n <= 36
        self.assertGreater(len(units), len(keep))
        models = Counter(units[k]["model"] for k in keep)
        self.assertEqual(len(models), 3)
        # the oracle: a table whose judged column is the cap's result gives 0 kept-not-judged, 0 judged-not-kept
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=F.UNIT_HEADER, lineterminator="\n")
        w.writeheader()
        for u in self.fx["units"]["t5"]:
            w.writerow({**u, "judged": "1" if u["unit_id"] in keep else "0"})
        rec = R.cap_oracle(buf.getvalue().encode())
        self.assertEqual((rec["kept"], rec["kept_not_judged"], rec["judged_not_kept"]), (len(keep), 0, 0))
        self.assertFalse(rec["passes"])               # counts differ from v1.15's 1,644 / 1,547

    def test_compare(self):
        acc = R.compare({"a": [1.0, None, "x"], "b": {"c": True}}, {"a": [1.0 + 5e-10, None, "x"], "b": {"c": True}})
        self.assertEqual(acc["mismatches"], [])
        acc = R.compare({"a": 1.0}, {"a": 1.0 + 2e-9})
        self.assertEqual(len(acc["mismatches"]), 1)
        acc = R.compare({"a": 1.0}, {"b": 1.0})
        self.assertEqual(len(acc["mismatches"]), 1)


if __name__ == "__main__":
    unittest.main()

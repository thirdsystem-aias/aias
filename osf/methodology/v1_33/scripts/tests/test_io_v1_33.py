"""v1.33 kit tests: the loader of v1.21's outputs, the run condition, PG0, PG1, PG2, PG4, PG5, the added-window
merge and the exactly-once guard, on synthetic outputs written by v1.21's own functions (fixtures_v1_33.py).

Run from the repository root (set V133_TEST_TMP to keep the temporary files in a chosen folder):
    python3 -m unittest discover -s osf/methodology/v1_33/scripts/tests -p 'test_*.py'
"""
import copy
import hashlib
import json
import math
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import fixtures_v1_33 as F  # noqa: E402
import io_v1_33 as IO  # noqa: E402
import score_v1_33 as M  # noqa: E402

MAP = json.loads((HERE.parent.parent / "prereg" / "channel_map_v1_33.json").read_text(encoding="utf-8"))


class Loader(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = F.build_v121_outputs()
        cls.L = IO.load_v121_outputs(cls.fx["out"], t4_units_pin=cls.fx["units_sha256"]["t4"])

    def test_rows_and_channels(self):
        for wn in IO.WAVES:
            self.assertEqual(len(self.L["rows"][wn]), len(self.fx["rows"][wn]))
            self.assertEqual(len(self.L["answer_channel"][wn]), 5 * 54)
            for c, rec in self.L["MC_Channel"][wn]["per_category"].items():
                self.assertTrue(rec["full"], (wn, c))
        a = self.fx["rows"]["t5"][0]
        self.assertEqual(self.L["answer_channel"]["t5"][a["answer_id"]],
                         M.channel_of(M.load_channel_map(), a["category"], a["answer_id"].split("|")[1]))

    def test_files_recorded(self):
        f = self.L["files"]
        for k in ("stage_j_sha256", "v1_21_verdicts_sha256", "units_t4_sha256", "units_t5_sha256"):
            self.assertEqual(len(f[k]), 64)
        self.assertEqual(f["units_t5_sha256"], self.fx["units_sha256"]["t5"])

    def test_refuses_t4_pin_mismatch(self):
        with self.assertRaises(M.Halt):
            IO.load_v121_outputs(self.fx["out"])          # synthetic t4 table is not v1.21's real T4 pin

    def test_refuses_changed_unit_table(self):
        fx = F.build_v121_outputs(seed=133910)
        p = fx["dirs"]["t5"] / M._v121().WAVE_FILES["t5"][0]
        p.write_bytes(p.read_bytes() + b"\n")
        with self.assertRaises(M.Halt):
            IO.load_v121_outputs(fx["out"], t4_units_pin=fx["units_sha256"]["t4"])

    def test_refuses_changed_outcome_table(self):
        fx = F.build_v121_outputs(seed=133911)
        p = fx["out"] / M._v121().OUTCOMES_NAME["t4"]
        p.write_bytes(p.read_bytes().replace(b",VALID,2,", b",VALID,1,", 1))
        with self.assertRaises(M.Halt):
            IO.load_v121_outputs(fx["out"], t4_units_pin=fx["units_sha256"]["t4"])

    def test_refuses_missing_gate_record(self):
        fx = F.build_v121_outputs(seed=133912)
        (fx["out"] / M._v121().VERDICTS_NAME).unlink()
        with self.assertRaises(M.Halt):
            IO.load_v121_outputs(fx["out"], t4_units_pin=fx["units_sha256"]["t4"])

    def test_join_halts_on_unmapped_frame_and_two_frames(self):
        rows = self.fx["rows"]["t5"][:2]
        units = {u["unit_id"]: {k: u[k] for k in IO.UNIT_STRUCT_COLS} for u in self.fx["units"]["t5"]}
        bad = copy.deepcopy(units)
        bad[rows[0]["unit_id"]]["frame"] = "q7"
        with self.assertRaises(M.Halt):
            IO.join_frames(rows[:1], bad, M.load_channel_map(), "t5")
        two = copy.deepcopy(units)
        r0, r1 = rows[0], rows[1]
        self.assertEqual(r0["answer_id"], r1["answer_id"])
        two[r1["unit_id"]]["frame"] = "q6" if two[r0["unit_id"]]["frame"] != "q6" else "q5"
        with self.assertRaises(M.Halt):
            IO.join_frames([r0, r1], two, M.load_channel_map(), "t5")

    def test_pg1_passes_and_detects_changes(self):
        rec = IO.pg1(self.L)
        self.assertTrue(rec["passes"], rec)
        self.assertEqual(rec["H4"]["rho_recomputed"], rec["H4"]["rho_published"])
        L2 = dict(self.L)
        L2["stage_j"] = copy.deepcopy(self.L["stage_j"])
        k = next(k for k, v in L2["stage_j"]["values"]["t5"]["TONE"].items() if v["rated"])
        L2["stage_j"]["values"]["t5"]["TONE"][k]["value"] += 2e-9
        self.assertFalse(IO.pg1(L2)["passes"])
        L3 = dict(self.L)
        L3["stage_j"] = copy.deepcopy(self.L["stage_j"])
        L3["stage_j"]["values"]["t4"]["TONE"][k]["rated"] = False
        self.assertFalse(IO.pg1(L3)["waves"]["t4"]["same_rated_set"])
        L4 = dict(self.L)
        L4["verdicts"] = copy.deepcopy(self.L["verdicts"])
        L4["verdicts"]["H4_Retest_t4_t5"]["rho"] += 1e-11
        self.assertFalse(IO.pg1(L4)["H4"]["passes"])

    def test_pg2(self):
        self.assertTrue(IO.pg2(MAP, self.L["units"])["passes"])
        bad = copy.deepcopy(self.L["units"])
        uid = next(iter(bad["t5"]))
        bad["t5"][uid]["frame"] = "q9"
        rec = IO.pg2(MAP, bad)
        self.assertFalse(rec["passes"])
        self.assertEqual(rec["waves"]["t5"]["unmapped"], [(bad["t5"][uid]["category"], "q9")])
        m2 = copy.deepcopy(MAP)
        m2["source_sha256"] = "0" * 64
        self.assertFalse(IO.pg2(m2, self.L["units"])["passes"])


class RunCondition(unittest.TestCase):
    DEV = ("# DEVIATIONS\n\n## Entry 1 (lock)\n\ntext\n\n## Entry 2 (ex ante)\n\nPablo's decision to run after a "
           "MARGINAL gate, recorded 2026-12-10.\n\n## Entry 10 (other)\n\nnothing\n")

    def test_cases(self):
        self.assertEqual(IO.run_condition({"GATE": "PASS"})[0], True)
        self.assertEqual(IO.run_condition({"GATE": "FAIL"})[0], False)
        self.assertEqual(IO.run_condition({"GATE": "MARGINAL"}, self.DEV, "2")[0], True)
        self.assertEqual(IO.run_condition({"GATE": "MARGINAL"}, self.DEV, "1")[0], False)
        self.assertEqual(IO.run_condition({"GATE": "MARGINAL"}, self.DEV, "10")[0], False)
        self.assertEqual(IO.run_condition({"GATE": "UNDETERMINED"}, self.DEV, "3")[0], False)
        self.assertEqual(IO.run_condition({}, self.DEV)[0], False)


class PG0(unittest.TestCase):
    def test_pins_with_a_reader(self):
        data = {("r", "a"): b"alpha", ("r", "b"): b"beta"}
        pins = tuple((r, p, hashlib.sha256(b).hexdigest()) for (r, p), b in data.items())
        rec = IO.pg0(pins=pins, reader=lambda r, p: data[(r, p)])
        self.assertTrue(rec["passes"])
        self.assertEqual(len(rec["archived_inputs"]), 2)
        with self.assertRaises(M.Halt):
            IO.pg0(pins=pins, reader=lambda r, p: b"changed")


class PG4(unittest.TestCase):
    def setUp(self):
        P = {"t4": {("v0.20", "Paula's Choice"): 1.0, ("v0.21", "L'Oréal Paris"): 2.0, ("v0.19", "B0"): 3.0},
             "t5": {("v0.20", "Paula's Choice"): 1.5, ("v0.21", "L'Oréal Paris"): 2.5, ("v0.19", "B0"): 3.5}}
        self.P = P
        self.locked = F.presence_table_bytes(P)
        self.v = {"inputs": {"t5_presence_sha256": hashlib.sha256(self.locked).hexdigest()}}

    def test_touched_rows_only(self):
        sq = F.presence_table_bytes(self.P, {("v0.20", "Paula's Choice"): 9.0, ("v0.21", "L'Oréal Paris"): 8.0})
        rec = IO.pg4(self.v, self.locked, sq)
        self.assertTrue(rec["passes"])
        self.assertEqual(rec["differing_rows"], ["v0.20|Paula's Choice", "v0.21|L'Oréal Paris"])
        self.assertEqual(rec["other_differences_listed"], [])

    def test_other_difference_is_listed(self):
        sq = F.presence_table_bytes(self.P, {("v0.19", "B0"): 7.0})
        rec = IO.pg4(self.v, self.locked, sq)
        self.assertTrue(rec["passes"])
        self.assertEqual(rec["other_differences_listed"], ["v0.19|B0"])

    def test_failures(self):
        self.assertFalse(IO.pg4({"inputs": {"t5_presence_sha256": "0" * 64}}, self.locked, self.locked)["passes"])
        P2 = copy.deepcopy(self.P)
        P2["t4"][("v0.22", "X")] = 1.0
        P2["t5"][("v0.22", "X")] = 1.0
        self.assertFalse(IO.pg4(self.v, self.locked, F.presence_table_bytes(P2))["passes"])


class PG5(unittest.TestCase):
    def test_cases(self):
        h = "a" * 64
        inputs = {k: h for k in ("stage_j_sha256", "v1_21_verdicts_sha256", "units_t4_sha256", "units_t5_sha256",
                                 "channel_map_sha256", "presence_sq_sha256", "presence_locked_sha256")}
        self.assertTrue(IO.pg5(MAP, inputs)["passes"])
        self.assertTrue(IO.pg5(MAP, inputs, {"units_sha256": h, "outcomes_sha256": h})["passes"])
        self.assertFalse(IO.pg5(MAP, inputs, {"units_sha256": h})["passes"])
        bad = dict(inputs)
        bad.pop("units_t5_sha256")
        rec = IO.pg5(MAP, bad)
        self.assertFalse(rec["passes"])
        self.assertEqual(rec["verdict_inputs_missing"], ["units_t5_sha256"])
        self.assertFalse(IO.pg5({"source_sha256": "x"}, inputs)["passes"])


class Added(unittest.TestCase):
    def test_read_and_merge(self):
        T = M._v121()
        fx = F.build_v121_outputs(seed=133920)
        L = IO.load_v121_outputs(fx["out"], t4_units_pin=fx["units_sha256"]["t4"])
        stored = {(r["answer_id"], r["brand"]) for r in fx["rows"]["t5"]}
        r0 = fx["rows"]["t5"][0]
        new_brand = next(f"B{b}" for b in range(6) if (r0["answer_id"], f"B{b}") not in stored)
        row = copy.deepcopy(r0)
        row["unit_id"], row["brand"] = "added|1", new_brand
        unit = dict(next(u for u in fx["units"]["t5"] if u["unit_id"] == r0["unit_id"]))
        unit["unit_id"], unit["brand"] = "added|1", new_brand
        ub, ob = F.unit_table_bytes([unit]), T.unit_rows_csv_bytes([row])
        pins = {"units_sha256": hashlib.sha256(ub).hexdigest(), "outcomes_sha256": hashlib.sha256(ob).hexdigest()}
        A = IO.read_canonical_added(ub, ob, pins, M.load_channel_map())
        self.assertEqual(len(A["rows"]["t5"]), 1)
        self.assertEqual(len(A["rows"]["t4"]), 0)
        merged = IO.merge_added(L, A)
        self.assertEqual(merged["n_added"], {"t4": 0, "t5": 1})
        self.assertEqual(len(merged["rows"]["t5"]), len(L["rows"]["t5"]) + 1)
        with self.assertRaises(M.Halt):
            IO.read_canonical_added(ub, ob, {**pins, "units_sha256": "0" * 64}, M.load_channel_map())
        dup = copy.deepcopy(A)
        dup["rows"]["t5"][0]["brand"] = r0["brand"]
        with self.assertRaises(M.Halt):
            IO.merge_added(L, dup)
        self.assertEqual(IO.merge_added(L, None)["n_added"], {"t4": 0, "t5": 0})


OKS = lambda: (True, "a" * 64, "a" * 64)  # noqa: E731


class ExactlyOnce(unittest.TestCase):
    def test_guard(self):
        out = F.tmp_root() / "outputs"
        inputs = {"stage_j_sha256": "b" * 64}
        with self.assertRaises(M.Halt):
            IO.begin_scoring(out, inputs, (True, "PASS"), tag_check=lambda t: False, scorer_check=OKS)
        with self.assertRaises(M.Halt):
            IO.begin_scoring(out, inputs, (False, "GATE FAIL"), tag_check=lambda t: True, scorer_check=OKS)
        with self.assertRaises(M.Halt):
            IO.begin_scoring(out, {"x": "not a sha"}, (True, "PASS"), tag_check=lambda t: True, scorer_check=OKS)
        rec = IO.begin_scoring(out, inputs, (True, "PASS"), tag_check=lambda t: True, scorer_check=OKS, commit=lambda: "c" * 40,
                               now=lambda: "2026-12-08T00:00:00+00:00")
        self.assertEqual(rec["commit"], "c" * 40)
        self.assertEqual(json.loads((out / IO.SCORED_ONCE_NAME).read_text())["inputs_sha256"], inputs)
        with self.assertRaises(M.Halt):
            IO.begin_scoring(out, inputs, (True, "PASS"), tag_check=lambda t: True, scorer_check=OKS)

    def test_not_run_record(self):
        out = F.tmp_root() / "outputs"
        rec = IO.write_not_run(out, "v1.21 GATE = FAIL", {"stage_j_sha256": "b" * 64}, now=lambda: "t")
        self.assertEqual(rec["STUDY_VERDICT"], "NOT RUN")
        with self.assertRaises(M.Halt):
            IO.write_not_run(out, "again", {})
        with self.assertRaises(M.Halt):
            IO.begin_scoring(out, {"a": "b" * 64}, (True, "PASS"), tag_check=lambda t: True, scorer_check=OKS)


if __name__ == "__main__":
    unittest.main()

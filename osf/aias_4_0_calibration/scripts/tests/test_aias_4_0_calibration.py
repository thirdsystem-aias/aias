"""Tests for the AIAS(TM) 4.0 calibration scorer, world builder, dry run and manifest tools. Standard library only.

    python3 -I -m unittest discover -s osf/aias_4_0_calibration/scripts/tests -v     (from the repository root)
"""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import config_aias_4_0_calibration as CFG  # noqa: E402
import score_aias_4_0_calibration as S  # noqa: E402
import world_aias_4_0_calibration as W  # noqa: E402
import dryrun_aias_4_0_calibration as D  # noqa: E402
import lock_manifest_aias_4_0_calibration as LM  # noqa: E402

ROOT = S.DEFAULT_ROOT
SEEN_OUT = ROOT / CFG.PREREG_DIR / "seen_checks" / "seen_checks_aias_4_0_calibration_out.json"
SEEN_OUT_SHA = "7bed7f52ab95b4fdfa3fe559543099d9e18b75a8713eca3c44ff62c6d0ff46e6"
A = S.load_v113(ROOT)


class Pins(unittest.TestCase):
    def test_v113_pin(self):
        self.assertEqual(S.sha256(S.git_blob(ROOT, CFG.V113_BLOB)), CFG.V113_SHA)

    def test_domains_pin(self):
        self.assertEqual(S.sha256(S.git_blob(ROOT, CFG.DOMAINS_BLOB)), CFG.DOMAINS_SHA)

    def test_profile_and_tables(self):
        self.assertEqual(S.sha256(S.git_show(ROOT, CFG.PROFILE_REF, CFG.PROFILE_PATH)), CFG.PROFILE_SHA)
        self.assertEqual(S.sha256(S.git_show(ROOT, CFG.V112_REF, CFG.V112_PATH)), CFG.V112_SHA)
        self.assertEqual(S.sha256(S.git_show(ROOT, CFG.STAGE0_REF, CFG.STAGE0_PATH)), CFG.STAGE0_SHA)

    def test_profile_shape(self):
        p = S.read_profile(ROOT)
        self.assertEqual((len(p["units"]), len(p["P"]), len(p["C"]), len(p["Cov"])), (112, 112, 70, 51))

    def test_cov_matches_v112(self):
        p, ut = S.read_profile(ROOT), S.read_unit_table(ROOT)
        for k, v in p["Cov"].items():
            self.assertAlmostEqual(v, ut["cov_star_N3"][k], delta=CFG.PARITY_TOL)

    def test_seen_output_pin(self):
        self.assertEqual(hashlib.sha256(SEEN_OUT.read_bytes()).hexdigest(), SEEN_OUT_SHA)

    def test_no_random_import(self):
        src = (SCRIPTS / "score_aias_4_0_calibration.py").read_text(encoding="utf-8")
        self.assertNotIn("import random", src)


class Routing(unittest.TestCase):
    def test_every_row(self):
        r = S.route("PASS", "NOT FALSIFIED")
        self.assertEqual((r["row"], r["released"], r["aias_4_0"], r["writes_profile"]), ("PASS", True, CFG.RELEASE, True))
        r = S.route("PASS", "FALSIFIED")
        self.assertEqual((r["row"], r["released"], r["aias_4_0"], r["headline_key"]),
                         ("PASS_PCC_FALSIFIED", False, CFG.NO_RELEASE, "CLOSED"))
        for w in ("MARGINAL", "FAIL", "UNDETERMINED"):
            r = S.route(w)
            self.assertEqual((r["row"], r["released"], r["headline_key"], r["runs_pcc"]), (w, False, "CLOSED", False))
        r = S.route("NOT RUN")
        self.assertEqual((r["row"], r["released"], r["headline_key"]), ("NOT_RUN", False, "NOT_RUN"))

    def test_non_pass_never_releases(self):
        for w in CFG.GR_WORDS:
            if w != "PASS":
                self.assertFalse(S.route(w, "NOT FALSIFIED")["released"])

    def test_refusals(self):
        with self.assertRaises(S.Refused):
            S.route("pass")
        with self.assertRaises(S.Refused):
            S.route("PASS")

    def test_where_recorded(self):
        w = S.where_recorded(S.route("FAIL"))
        self.assertEqual(w["t6_remeasurement"], "t6's own paper")
        self.assertEqual(w["grounding_record"], "v1.34's paper")
        self.assertEqual(w["current_version"], CFG.CURRENT_VERSION)

    def test_stage1_reading(self):
        d = Path(tempfile.mkdtemp())
        self.assertEqual(S.read_stage1(d / "none.json")[0], "NOT RUN")
        (d / "bad.json").write_text("{x", encoding="utf-8")
        with self.assertRaises(S.Refused):
            S.read_stage1(d / "bad.json")
        (d / "odd.json").write_text(json.dumps({"GR": "Pass"}), encoding="utf-8")
        with self.assertRaises(S.Refused):
            S.read_stage1(d / "odd.json")
        (d / "dict.json").write_text(json.dumps({"GR": {"GR": "PASS"}, "labels": "model changed"}), encoding="utf-8")
        self.assertEqual(S.read_stage1(d / "dict.json")[:2], ("PASS", ["model changed"]))

    def test_write_once(self):
        p = Path(tempfile.mkdtemp()) / "x.json"
        S.write_once(p, "a")
        with self.assertRaises(S.Refused):
            S.write_once(p, "b")


class Math(unittest.TestCase):
    def test_add4_mod4(self):
        self.assertAlmostEqual(S.add4(50, 90, None, 10), 50.0)
        self.assertAlmostEqual(S.add4(40, None, None, None), 40.0)
        self.assertAlmostEqual(S.mod4(80, None, None, None), 80 * 0.5 * 0.5 * 0.5)
        self.assertAlmostEqual(S.mod4(80, 100, 100, 100), 80.0)
        # a rated zero and a not rated part give the same factor
        self.assertAlmostEqual(S.mod4(60, 50, 40, 0.0), S.mod4(60, 50, 40, None))

    def test_radj_perfect(self):
        keys = [(s, f"b{i}") for s in ("a", "b", "c") for i in range(10)]
        P = {k: float(i) for i, k in enumerate(keys)}
        C = {k: float((i * 7) % 10) for i, k in enumerate(keys)}
        Cov = {k: float((i * 3) % 10) for i, k in enumerate(keys)}
        G = {k: P[k] for k in keys}                        # G is P itself
        r = S.radj(A, G, P, C, Cov)
        self.assertEqual((r["n"], r["n_categories"], r["floor_met"]), (30, 3, True))
        self.assertGreater(r["R_adj"], 0.99)
        self.assertEqual(r["bands"], "none (descriptive)")

    def test_radj_formula(self):
        keys = [(s, f"b{i}") for s in ("a", "b", "c") for i in range(10)]
        P = {k: float(i) for i, k in enumerate(keys)}
        C = {k: float((i * 7) % 10) for i, k in enumerate(keys)}
        Cov = {k: float((i * 3) % 10) for i, k in enumerate(keys)}
        G = {k: float((i * 13) % 10) for i, k in enumerate(keys)}
        r = S.radj(A, G, P, C, Cov)
        n, c = 30, 3
        self.assertAlmostEqual(r["R2_adj"], 1 - (1 - r["R2"]) * (n - c) / (n - c - 3), places=12)

    def test_radj_floor(self):
        keys = [(s, f"b{i}") for s in ("a", "b") for i in range(6)]
        d = {k: float(i) for i, k in enumerate(keys)}
        r = S.radj(A, d, d, {k: v * 2 for k, v in d.items()}, {k: -v for k, v in d.items()})
        self.assertFalse(r["floor_met"])

    def test_pcc_no_draws_and_deterministic(self):
        p = S.read_profile(ROOT)
        G = {k: float((hash_i * 7) % 29) for hash_i, k in enumerate(p["units"])}
        a, b = S.pcc(A, G, p["P"], p["C"], p["Cov"]), S.pcc(A, G, p["P"], p["C"], p["Cov"])
        self.assertEqual(a, b)
        self.assertEqual(a["draws"], {"permutation": 0, "bootstrap": 0})


class SeenReproduction(unittest.TestCase):
    """The checks computed before the plan was fixed (section 7) reproduce through the scorer's own functions."""

    @classmethod
    def setUpClass(cls):
        st0 = json.loads(S.git_show(ROOT, CFG.STAGE0_REF, CFG.STAGE0_PATH).decode("utf-8"))
        ckey = S.read_coder_keys(ROOT)
        cls.G = {}
        for k, v in st0["g_star_cite"].items():
            s, b = k.split("|", 1)
            cls.G[S.unit_key(s, b, ckey)] = v
        cls.prof = S.read_profile(ROOT)
        cls.res = S.pcc(A, cls.G, cls.prof["P"], cls.prof["C"], cls.prof["Cov"])

    def test_rated_and_zero_share(self):
        vals = [v for v in self.G.values() if v is not None]
        self.assertEqual(len(vals), 44)
        self.assertEqual(sum(v == 0 for v in vals), 28)

    def test_legs(self):
        L = self.res["legs"]
        self.assertAlmostEqual(L["PCC1_P"]["rho_w"], 0.1507, places=4)
        self.assertEqual(L["PCC1_P"]["n"], 44)
        self.assertAlmostEqual(L["PCC2_C_star"]["rho_w"], 0.0877, places=4)
        self.assertEqual(L["PCC2_C_star"]["n"], 43)
        self.assertAlmostEqual(L["PCC3_Cov_star"]["rho_w"], -0.3886, places=4)
        self.assertEqual(L["PCC3_Cov_star"]["n"], 30)
        self.assertEqual([L[k]["reading"] for k in ("PCC1_P", "PCC2_C_star", "PCC3_Cov_star")],
                         ["CONFIRMED", "CONFIRMED", "MARGINAL"])
        self.assertEqual(self.res["pcc"], "NOT FALSIFIED")

    def test_overlap(self):
        r = S.radj(A, self.G, self.prof["P"], self.prof["C"], self.prof["Cov"])
        self.assertEqual(r["n"], 30)
        self.assertEqual(r["n_categories"], 4)
        self.assertTrue(r["floor_met"])

    def test_matches_committed_seen_output(self):
        seen = json.loads(SEEN_OUT.read_text(encoding="utf-8"))["D3_cross_wave_legs"]["legs"]
        for mine, theirs in (("PCC1_P", "P"), ("PCC2_C_star", "C_star"), ("PCC3_Cov_star", "Cov_star")):
            self.assertAlmostEqual(self.res["legs"][mine]["rho_w"], seen[theirs]["rho_w"], delta=CFG.PARITY_TOL)


class Worlds(unittest.TestCase):
    def test_dry_run_all_worlds(self):
        for name in W.WORLDS:
            got = D.run_world(ROOT, name)
            exp = D.EXPECTED[name]
            self.assertEqual((got["row"], got["released"], got["files"]), (exp["row"], exp["released"], exp["files"]), name)

    def test_pass_world_writes_four_scores_and_descriptives(self):
        d = Path(tempfile.mkdtemp())
        s1, units = W.build(ROOT, "pass", d / "w")
        res = S.run(ROOT, s1, units, d / "o")
        head = (d / "o" / "aias_4_0_calibration_profile.csv").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(head), 113)
        self.assertIn("G_star_cite_t6", head[0])
        self.assertIn("P_S0_t6_desc", head[0])
        t = res["table"]
        self.assertFalse(t["adopted"])
        self.assertIsNone(t["calibration"]["composite"]["selected"])
        self.assertIn(t["calibration"]["outcome"], ("NO COMPOSITE", "CANDIDATE COMPOSITE"))
        self.assertEqual(t["D_J"]["bands"], "none (descriptive)")
        self.assertTrue(res["record"]["released"])

    def test_non_pass_world_has_no_profile_and_points_elsewhere(self):
        d = Path(tempfile.mkdtemp())
        s1, units = W.build(ROOT, "fail", d / "w")
        res = S.run(ROOT, s1, units, d / "o")
        self.assertFalse((d / "o" / "aias_4_0_calibration_profile.csv").exists())
        rec = res["record"]
        self.assertFalse(rec["released"])
        self.assertEqual(rec["aias_4_0"], CFG.NO_RELEASE)
        self.assertEqual(rec["where_recorded"]["current_version"], CFG.CURRENT_VERSION)

    def test_pcc_falsified_world_names_the_leg(self):
        d = Path(tempfile.mkdtemp())
        s1, units = W.build(ROOT, "pass_pcc_falsified", d / "w")
        res = S.run(ROOT, s1, units, d / "o")
        self.assertEqual(res["pcc"]["legs"]["PCC1_P"]["reading"], "FALSIFIED")
        self.assertEqual(res["row"]["aias_4_0"], CFG.NO_RELEASE)

    def test_row_equals_table_selection(self):
        d = Path(tempfile.mkdtemp())
        s1, units = W.build(ROOT, "pass", d / "w")
        res = S.run(ROOT, s1, units, d / "o")
        self.assertTrue(res["checks"]["MQ_Row"]["equals_table_selection"])


class Manifest(unittest.TestCase):
    def test_upload_checks(self):
        d = Path(tempfile.mkdtemp())
        (d / "ok.txt").write_text("plain text\n", encoding="utf-8")
        self.assertEqual(LM.upload_problems(d), [])
        (d / "bad.txt").write_text("path " + "/" + "Users" + "/x and v0." + "38", encoding="utf-8")
        (d / CFG.FORBIDDEN_NAME).write_text("x", encoding="utf-8")
        probs = LM.upload_problems(d)
        self.assertEqual(len(probs), 3)
        self.assertTrue(all("/" + "Users" not in p for p in probs))

    def test_header_lines_read_git(self):
        h = LM.header_lines()
        self.assertEqual(len(h), len(CFG.PINNED_BLOBS) + len(CFG.FROZEN_INPUTS))
        self.assertTrue(all(x.startswith("# ") for x in h))


class Text(unittest.TestCase):
    def test_headlines_carry_no_release_claim_on_closure(self):
        for k in ("CLOSED", "NOT_RUN"):
            self.assertIn("AIAS 3.0 stays the current version", CFG.HEADLINES[k])
        self.assertNotIn("validated.", CFG.HEADLINES["PASS"].replace("isn't validated.", ""))


if __name__ == "__main__":
    unittest.main()

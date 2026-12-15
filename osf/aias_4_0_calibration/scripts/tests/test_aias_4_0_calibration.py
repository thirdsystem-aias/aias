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
                         ("PASS_PCC_FALSIFIED", False, CFG.NO_RELEASE, "PCC_CLOSED"))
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
        with self.assertRaises(S.Refused):                                   # D2: a missing file refuses
            S.read_stage1(d / "none.json")
        (d / "nr.json").write_text(json.dumps({"GR": "NOT RUN", "status": "NOT RUN"}), encoding="utf-8")
        self.assertEqual(S.read_stage1(d / "nr.json")[0], "NOT RUN")             # only v1.34's own record reads NOT RUN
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
        self.assertEqual(len(h), len(CFG.PINNED_BLOBS) + len(CFG.FROZEN_INPUTS) + len(CFG.UPLOAD_EXCLUDE))
        self.assertTrue(all(x.startswith("# ") for x in h))


class Text(unittest.TestCase):
    def test_headlines_carry_no_release_claim_on_closure(self):
        for k in ("CLOSED", "NOT_RUN"):
            self.assertIn("AIAS 3.0 stays the current version", CFG.HEADLINES[k])
        self.assertNotIn("validated.", CFG.HEADLINES["PASS"].replace("isn't validated.", ""))



REHEARSAL = S.git_show(ROOT, CFG.REHEARSAL_REF, CFG.REHEARSAL_PATH)


class SchemaGuard(unittest.TestCase):
    """The guard of the per-unit table (v1.34 r3 section 9.1 columns): stops on a missing column, a unit count other than 112, a
    unit key that does not match the registry, a duplicate, a bad rated flag or a rated unit with no value."""

    @classmethod
    def setUpClass(cls):
        cls.ck = S.read_coder_keys(ROOT)
        cls.units = set(S.read_profile(ROOT)["units"])
        cls.lines = REHEARSAL.decode("utf-8").splitlines()

    def parse(self, lines):
        return S.parse_units(("\n".join(lines) + "\n").encode("utf-8"), self.ck, self.units)

    def test_rehearsal_pin_and_parse(self):
        self.assertEqual(S.sha256(REHEARSAL), CFG.REHEARSAL_SHA)
        self.assertEqual(self.lines[0], ",".join(CFG.V134_UNIT_COLUMNS))
        g = self.parse(self.lines)
        self.assertEqual(len(g), 112)
        self.assertEqual(sum(v["rated"] for v in g.values()), 44)

    def test_missing_column(self):
        head = self.lines[0].replace("Cstar_S1", "Cstar_X")
        with self.assertRaises(S.Refused):
            self.parse([head] + self.lines[1:])

    def test_unit_count(self):
        with self.assertRaises(S.Refused):
            self.parse(self.lines[:-1])

    def test_key_not_in_registry(self):
        rows = list(self.lines)
        rows[1] = rows[1].replace("v19|Sennheiser", "v19|Nobody")
        with self.assertRaises(S.Refused):
            self.parse(rows)

    def test_key_prefix_mismatch(self):
        rows = list(self.lines)
        rows[1] = rows[1].replace("v19|Sennheiser", "v20|Sennheiser", 1)
        with self.assertRaises(S.Refused):
            self.parse(rows)

    def test_duplicate_unit(self):
        rows = list(self.lines)
        rows[2] = rows[1]
        with self.assertRaises(S.Refused):
            self.parse(rows)

    def test_rated_without_value_and_bad_flag(self):
        rows = list(self.lines)
        f = rows[1].split(",")
        f[2] = ""
        rows[1] = ",".join(f)
        with self.assertRaises(S.Refused):
            self.parse(rows)
        f = self.lines[1].split(",")
        f[5] = "yes"
        rows = list(self.lines)
        rows[1] = ",".join(f)
        with self.assertRaises(S.Refused):
            self.parse(rows)

    def test_non_numeric(self):
        f = self.lines[1].split(",")
        f[6] = "abc"
        rows = list(self.lines)
        rows[1] = ",".join(f)
        with self.assertRaises(S.Refused):
            self.parse(rows)


class RehearsalEndToEnd(unittest.TestCase):
    """The whole calibration on v1.34 r3's rehearsal copy of the t5 per-unit table, read as if it were t6's. The Stage 1 document is
    built from the table by the scorer's own functions (world_aias_4_0_calibration.stage1_doc_from_units)."""

    @classmethod
    def setUpClass(cls):
        cls.d = Path(tempfile.mkdtemp())
        (cls.d / "u.csv").write_bytes(REHEARSAL)
        prof = S.read_profile(ROOT)
        g6 = S.parse_units(REHEARSAL, S.read_coder_keys(ROOT), set(prof["units"]))
        (cls.d / "s1.json").write_text(json.dumps(W.stage1_doc_from_units(A, g6, prof, units_sha256=S.sha256(REHEARSAL))),
                                    encoding="utf-8")
        cls.res = S.run(ROOT, cls.d / "s1.json", cls.d / "u.csv", cls.d / "o")
        cls.g6, cls.prof = g6, prof

    def test_row_and_parity(self):
        c = self.res["checks"]
        self.assertEqual(self.res["row"]["row"], "PASS")
        self.assertTrue(c["PG1"]["ok"] and c["PG2"]["ok"] and c["PG3"]["ok"])
        self.assertEqual(c["PG1"]["rated_unit_file"], 44)

    def test_zero_mass_facts(self):
        z = self.res["table"]["D_Z"]
        self.assertEqual((z["rated"], z["at_zero"]), (44, 28))
        self.assertAlmostEqual(z["share_at_zero"], 0.6364, places=4)

    def test_pcc_equals_seen_values(self):
        L = self.res["pcc"]["legs"]
        self.assertAlmostEqual(L["PCC1_P"]["rho_w"], 0.1507, places=4)
        self.assertAlmostEqual(L["PCC3_Cov_star"]["rho_w"], -0.3886, places=4)
        self.assertEqual(self.res["pcc"]["pcc"], "NOT FALSIFIED")

    def test_calibration_reads_and_does_not_adopt(self):
        c = self.res["table"]["calibration"]
        self.assertFalse(c["adopted"])
        self.assertTrue(c["candidates"]["ADD4"]["passes_all"])
        self.assertFalse(c["candidates"]["MOD4"]["K2_4"])
        self.assertEqual(c["outcome"], "CANDIDATE COMPOSITE")

    def test_zero_read_as_not_rated_does_not_move_the_outcome(self):
        t = self.res["table"]
        self.assertEqual(t["D_Z"]["calibration_zero_read_as_not_rated"]["outcome"], t["calibration"]["outcome"])

    def test_add4_penalises_rated_zero_and_mod4_does_not(self):
        sh = self.res["table"]["D_Z"]["shift_when_G_enters"]
        self.assertLess(sh["ADD4"]["rated_zero"]["mean_shift"], -10)
        self.assertEqual(sh["MOD4"]["rated_zero"]["mean_shift"], 0.0)
        self.assertEqual(sh["ADD4"]["not_rated"]["mean_shift"], 0.0)

    def test_d_s_leaves_out_six_units(self):
        self.assertEqual(self.res["table"]["D_S"]["excluded_units"], 6)

    def test_score_distribution(self):
        G = [v["G"] for v in self.g6.values() if v["G"] is not None]
        self.assertEqual((len(G), sum(x == 0 for x in G)), (44, 28))
        self.assertAlmostEqual(max(G), 28.5714, places=4)

    def test_profile_rows(self):
        rows = (self.d / "o" / "aias_4_0_calibration_profile.csv").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(rows), 113)

    def test_pg2_catches_a_changed_leg(self):
        doc = json.loads((self.d / "s1.json").read_text(encoding="utf-8"))
        doc["results"]["HG1"]["legs"][0]["n"] += 1
        (self.d / "bad.json").write_text(json.dumps(doc), encoding="utf-8")
        with self.assertRaises(S.Refused):
            S.run(ROOT, self.d / "bad.json", self.d / "u.csv", self.d / "o2")

    def test_pass_with_one_provider_refused(self):
        doc = json.loads((self.d / "s1.json").read_text(encoding="utf-8"))
        doc["labels"] = ["one provider", "reduced panel"]
        (self.d / "op.json").write_text(json.dumps(doc), encoding="utf-8")
        with self.assertRaises(S.Refused):
            S.run(ROOT, self.d / "op.json", self.d / "u.csv", self.d / "o3")


class R3Mechanics(unittest.TestCase):
    """r3: D-S at 106 units (B1), reading v1.34's files at a commit (B2), and the smaller review items."""

    @classmethod
    def setUpClass(cls):
        cls.d = Path(tempfile.mkdtemp())
        (cls.d / "u.csv").write_bytes(REHEARSAL)
        prof = S.read_profile(ROOT)
        cls.g6 = S.parse_units(REHEARSAL, S.read_coder_keys(ROOT), set(prof["units"]))
        cls.prof = prof
        (cls.d / "s1.json").write_text(json.dumps(W.stage1_doc_from_units(A, cls.g6, prof, units_sha256=S.sha256(REHEARSAL))),
                                    encoding="utf-8")
        cls.res = S.run(ROOT, cls.d / "s1.json", cls.d / "u.csv", cls.d / "o")

    def test_d_s_reads_candidate_composite_at_106_units(self):          # B1
        ds = self.res["table"]["D_S"]
        self.assertEqual((ds["excluded_units"], ds["analysis_units"]), (6, 106))
        self.assertEqual(ds["calibration_outcome"], "CANDIDATE COMPOSITE")
        self.assertEqual(ds["candidates"]["ADD4"]["n"], 106)
        self.assertTrue(ds["candidates"]["ADD4"]["K2_4"])
        self.assertLess(ds["candidates"]["ADD4"]["rho_w_A_P"], 0.95)
        self.assertLess(ds["pcc_legs"]["PCC3_Cov_star"]["n"], 30)       # the Coverage leg falls below the floor

    def test_primary_still_needs_the_full_analysis_set(self):
        self.assertEqual(self.res["table"]["calibration"]["candidates"]["ADD4"]["n"], 112)

    def test_not_rated_reasons(self):                                   # S8
        rows = (self.d / "o" / "aias_4_0_calibration_profile.csv").read_text(encoding="utf-8").splitlines()
        reasons = {}
        for r in __import__("csv").DictReader(rows):
            reasons[r["G_not_rated_reason"]] = reasons.get(r["G_not_rated_reason"], 0) + 1
        self.assertEqual(reasons.get("no own domain"), 5)               # the five defunct automotive brands
        self.assertNotIn("no cited answer", reasons)

    def test_blank_o_b_stays_none(self):
        self.assertTrue(all(v["o_b"] is None for k, v in self.g6.items() if k[0] == "v0.22" and k[1].startswith("D.")))

    def test_non_integer_counts_refuse(self):                           # N6
        ck, units = S.read_coder_keys(ROOT), self.prof["units"]
        lines = REHEARSAL.decode("utf-8").splitlines()
        f = lines[1].split(",")
        f[3] = "x"
        with self.assertRaises(S.Refused):
            S.parse_units(("\n".join([lines[0], ",".join(f)] + lines[2:]) + "\n").encode(), ck, set(units))

    def test_profile_spelling_of_a_unit_is_refused(self):               # N6
        with self.assertRaises(S.Refused):
            S.unit_key("v0.19", "Audeze", S.read_coder_keys(ROOT))

    def test_pg2_accepts_v134_own_legs(self):                           # S9 (review probe 3, seen t5 data)
        l3 = json.loads(S.git_show(ROOT, "4f5d5a16", "osf/methodology/v1_34/prereg/l3/l3_archived_counts_v1_34_out.json"))["t5"]
        doc = {"GR": "PASS", "labels": ["reduced panel"],
               "results": {"rated_t6": 44, "HG1": l3["HG1_like"], "HG2": l3["HG2_like"], "HG4": l3["HG4_like"]}}
        recs, ok = S.parity(A, doc, self.g6, self.prof, S.read_unit_table(ROOT), self.prof["units"])
        self.assertTrue(ok, recs["PG2"])
        for v in recs["PG2"]["legs"].values():
            if isinstance(v, dict):
                self.assertLessEqual(abs(v["recomputed"] - v["stage1"]), CFG.STAGE1_RHO_TOL)

    def test_pg2_matches_legs_by_condition(self):                       # S9
        doc = json.loads((self.d / "s1.json").read_text(encoding="utf-8"))
        doc["results"]["HG1"]["legs"].reverse()
        recs, ok = S.parity(A, doc, self.g6, self.prof, S.read_unit_table(ROOT), self.prof["units"])
        self.assertTrue(ok)

    def test_mq_row_compares_with_the_literal_table(self):              # N4
        self.assertTrue(self.res["checks"]["MQ_Row"]["equals_table_selection"])
        self.assertEqual(S.ROWS_TABLE[("PASS", "FALSIFIED")], ("PASS_PCC_FALSIFIED", False))

    def test_unknown_label_is_flagged(self):                            # N5
        doc = json.loads((self.d / "s1.json").read_text(encoding="utf-8"))
        doc["labels"] = ["reduced panel", "surprise"]
        (self.d / "lab.json").write_text(json.dumps(doc), encoding="utf-8")
        res = S.run(ROOT, self.d / "lab.json", self.d / "u.csv", self.d / "o_lab")
        self.assertEqual(res["checks"]["MQ_Labels"]["unknown"], ["surprise"])

    def test_pcc_closed_headline_names_the_part(self):                  # S3
        d = Path(tempfile.mkdtemp())
        s1, units = W.build(ROOT, "pass_pcc_falsified", d / "w")
        res = S.run(ROOT, s1, units, d / "o")
        self.assertIn("Presence", res["record"]["headline"])
        self.assertIn("passed its one-time test", res["record"]["headline"])
        self.assertIn("three t\u2084-week scores", CFG.CANDIDATE_SENTENCE)

    def test_decision_record_has_lock_go_only(self):                    # S5
        rec = json.loads((ROOT / CFG.DECISION_FILE).read_text(encoding="utf-8"))
        self.assertNotIn("go", rec)
        self.assertIn("lock_go", rec)
        self.assertIsNone(rec["lock_go"])

    def test_verify_stage1_doc(self):                                   # B2
        good = {"GR": "PASS", "prereg_tag": "t", "score_v1_34_sha256": "abc", "units_sha256": "r"}
        ok = S.verify_stage1_doc(good, "t", "abc", "r")
        self.assertTrue(ok["checked"])
        with self.assertRaises(S.Refused):
            S.verify_stage1_doc(dict(good, prereg_tag="x"), "t", "abc", "r")
        with self.assertRaises(S.Refused):
            S.verify_stage1_doc(dict(good, score_v1_34_sha256="zzz"), "t", "abc", "r")
        with self.assertRaises(S.Refused):                                   # D4: differs
            S.verify_stage1_doc(dict(good, units_sha256="q"), "t", "abc", "r")
        with self.assertRaises(S.Refused):                                   # D4: absent
            S.verify_stage1_doc({k: v for k, v in good.items() if k != "units_sha256"}, "t", "abc", "r")
        with self.assertRaises(S.Refused):                                   # D4: table missing
            S.verify_stage1_doc(good, "t", "abc", None)
        self.assertFalse(S.verify_stage1_doc({"GR": "NOT RUN"}, "t", "abc")["checked"])

    def test_v134_refused_and_lock_slip_records(self):                 # v1.34 section 10: no table, tag and scorer checked
        for status in CFG.V134_NO_TABLE_STATUSES:
            doc = {"phase": "v1.34", "stage": 1, "status": status, "GR": "UNDETERMINED", "prereg_tag": "t",
                   "score_v1_34_sha256": "abc", "reason_text": "x"}
            rec = S.verify_stage1_doc(doc, "t", "abc", None)
            self.assertTrue(rec["checked"])
            self.assertEqual(rec["status"], status)
            for bad in (dict(doc, prereg_tag="x"), dict(doc, score_v1_34_sha256="zzz")):
                with self.assertRaises(S.Refused):
                    S.verify_stage1_doc(bad, "t", "abc", None)
            with self.assertRaises(S.Refused):                           # a table beside the record
                S.verify_stage1_doc(doc, "t", "abc", "r")
            with self.assertRaises(S.Refused):                           # a recorded units_sha256
                S.verify_stage1_doc(dict(doc, units_sha256="r"), "t", "abc", "r")
        with self.assertRaises(S.Refused):                               # a scored UNDETERMINED still needs its table
            S.verify_stage1_doc({"GR": "UNDETERMINED", "status": "RUN", "prereg_tag": "t", "score_v1_34_sha256": "abc"},
                                "t", "abc", None)
        d = Path(tempfile.mkdtemp())
        (d / "u.json").write_text(json.dumps({"GR": "UNDETERMINED", "status": "LOCK SLIP", "prereg_tag": "t",
                                              "score_v1_34_sha256": "abc"}), encoding="utf-8")
        res = S.run(ROOT, d / "u.json", d / "none.csv", d / "o")
        self.assertEqual((res["row"]["row"], res["row"]["released"]), ("UNDETERMINED", False))

    def test_run_from_ref_logs_ref_blob_and_sha(self):                  # B2 (git mechanics on real v1.34 r3 commits)
        d = Path(tempfile.mkdtemp())
        tmp, prov = S.fetch_from_ref(ROOT, "4f5d5a16", "3b1b4cdb", stage1_path="osf/methodology/v1_34/none.json",
                                     units_path=CFG.REHEARSAL_PATH)
        self.assertEqual(prov["files"]["units"]["sha256"], CFG.REHEARSAL_SHA)
        self.assertEqual(len(prov["files"]["units"]["blob"]), 40)
        self.assertFalse(prov["files"]["stage1"]["present"])
        with self.assertRaises(S.Refused):                           # D2: a missing Stage 1 file refuses
            S.run_from_ref(ROOT, "4f5d5a16", "3b1b4cdb", d / "o", stage1_path="osf/methodology/v1_34/none.json",
                           units_path=CFG.REHEARSAL_PATH)

    def test_ref_must_descend_from_the_tag_and_be_on_origin(self):      # B2
        d = Path(tempfile.mkdtemp())
        with self.assertRaises(S.Refused):
            S.run_from_ref(ROOT, "c79f4f5d", "3b1b4cdb", d / "o", units_path=CFG.REHEARSAL_PATH)
        with self.assertRaises(S.Refused):
            S.run_from_ref(ROOT, "nonexistent-ref", "3b1b4cdb", d / "o2")

    def test_no_switches_remain(self):                                  # D2, D4: one pipeline, no toggles
        self.assertFalse(hasattr(CFG, "MISSING_STAGE1_READS_NOT_RUN"))
        self.assertFalse(hasattr(CFG, "REQUIRE_UNITS_SHA"))

    def test_units_sha256_required_on_a_pass(self):                     # D4, synthetic documents
        doc = json.loads((self.d / "s1.json").read_text(encoding="utf-8"))
        self.assertEqual(doc["units_sha256"], S.sha256(REHEARSAL))
        del doc["units_sha256"]
        (self.d / "nosha.json").write_text(json.dumps(doc), encoding="utf-8")
        with self.assertRaises(S.Refused):
            S.run(ROOT, self.d / "nosha.json", self.d / "u.csv", self.d / "o_nosha")
        doc["units_sha256"] = "0" * 64
        (self.d / "badsha.json").write_text(json.dumps(doc), encoding="utf-8")
        with self.assertRaises(S.Refused):
            S.run(ROOT, self.d / "badsha.json", self.d / "u.csv", self.d / "o_badsha")

    def test_add3_values_on_the_rehearsal_table(self):                  # D1
        c = self.res["table"]["calibration"]
        a3 = c["add3_comparison"]
        self.assertEqual(a3["n"], 112)
        self.assertAlmostEqual(a3["rho_w_A_P"], 0.813, delta=0.002)
        self.assertTrue(a3["K2_4"] and a3["K3_4"] and a3["passes_K2_K3"])
        self.assertTrue(0.0 < a3["rho_w_ADD4_ADD3"] < 1.0)
        self.assertEqual(a3["n_ADD4_ADD3"], 112)

    def test_add4_caveat_in_table_candidates_record_and_descriptives(self):   # D1
        t = self.res["table"]
        want = CFG.ADD4_CAVEAT.format(verdict="passes")
        self.assertTrue(want.endswith("The same average without Grounding passes these constraints."))
        self.assertEqual(t["calibration"]["add4_caveat"], want)
        self.assertEqual(t["calibration"]["candidates"]["ADD4"]["caveat"], want)
        self.assertEqual(t["D_S"]["add4_caveat"], t["D_S"]["candidates"]["ADD4"]["caveat"])
        self.assertEqual(t["D_Z"]["calibration_zero_read_as_not_rated"]["candidates"]["ADD4"]["caveat"],
                         t["D_Z"]["calibration_zero_read_as_not_rated"]["add4_caveat"])
        rec = json.loads((self.d / "o" / "aias_4_0_release_record.json").read_text(encoding="utf-8"))
        self.assertEqual(rec["add4_caveat"], want)
        self.assertEqual(rec["add3_comparison"], t["calibration"]["add3_comparison"])
        tj = json.loads((self.d / "o" / "aias_4_0_calibration_table.json").read_text(encoding="utf-8"))
        self.assertEqual(tj["calibration"]["add4_caveat"], want)

    def test_caveat_slot_reads_doesnt_pass_when_add3_fails(self):       # D1, both ways
        keys = sorted(self.prof["units"])
        P = {k: float(i % 7) for i, k in enumerate(keys)}
        C = {k: P[k] for k in keys}
        Cov = {k: P[k] for k in keys}
        ment = {k: (1 if i % 2 else 0) for i, k in enumerate(keys)}
        a3 = S.add3_comparison(A, keys, P, C, Cov, ment, {k: P[k] for k in keys})
        self.assertFalse(a3["passes_K2_K3"])                         # ADD3 equals P, so rho_w is 1
        cal = S.calibration(A, keys, P, C, Cov, {}, ment, {"legs": {}})
        self.assertTrue(cal["add4_caveat"].endswith("The same average without Grounding doesn't pass these constraints."))
        self.assertEqual(cal["candidates"]["ADD4"]["caveat"], cal["add4_caveat"])

    def test_upload_set_leaves_out_earlier_revisions(self):             # N11
        listed = LM.files()
        texts = [p for p in listed if "/PRE_REGISTRATION_" in p]
        self.assertFalse(any(p.endswith(("_r0.md", "_r1.md", "_r2.md", "_r3.md", "_r4.md", "_r5.md")) for p in texts))
        self.assertTrue(any(p.endswith("_r6.md") for p in texts))


class R5Review(unittest.TestCase):
    """Final pre-lock review of r4: tag pin, not-scored sentence, two candidates, output paths, W10, lock checks, upload scan."""

    def _git(self, repo, *a, env=None):
        import os
        import subprocess
        e = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid", GIT_COMMITTER_NAME="t",
                 GIT_COMMITTER_EMAIL="t@example.invalid", **(env or {}))
        r = subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, env=e)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout.strip()

    def test_v134_tag_must_be_the_pinned_one(self):
        import types
        tag, commit = "aias-4-0-prereg-r1", S._git(ROOT, "rev-parse", "aias-4-0-prereg-r1^{commit}").stdout.strip()
        good = types.SimpleNamespace(V134_PREREG_TAG=tag, V134_LOCK_COMMIT=commit)
        self.assertTrue(S.check_v134_tag(ROOT, tag, good))
        for cfg, t in ((good, "v1.34-prereg-r9"), (types.SimpleNamespace(V134_PREREG_TAG=tag, V134_LOCK_COMMIT="0" * 40), tag),
                       (types.SimpleNamespace(V134_PREREG_TAG="v1.34-prereg-rN", V134_LOCK_COMMIT=None), "v1.34-prereg-rN")):
            with self.assertRaises(S.Refused):
                S.check_v134_tag(ROOT, t, cfg)

    def test_not_scored_records_take_their_own_sentence(self):
        d = Path(tempfile.mkdtemp())
        for status, cause in CFG.V134_STATUS_CAUSE.items():
            (d / "s.json").write_text(json.dumps({"GR": "UNDETERMINED", "status": status, "prereg_tag": "t",
                                                  "score_v1_34_sha256": "abc"}), encoding="utf-8")
            res = S.run(ROOT, d / "s.json", d / "none.csv", d / ("o_" + status.replace(" ", "_")))
            self.assertEqual((res["row"]["row"], res["row"]["released"]), ("UNDETERMINED", False))
            self.assertIn(f"was not scored ({cause}", res["record"]["headline"])
            self.assertNotIn("was tested once", res["record"]["headline"])
            self.assertEqual(res["row"]["v134_status"], status)
        r = S.route("UNDETERMINED", None, "RUN")
        self.assertEqual(r["headline_key"], "CLOSED")

    def test_two_passing_candidates_get_the_plural_sentence(self):
        keys = sorted(S.read_profile(ROOT)["units"])
        x = 12345
        vals = []
        for _ in range(4 * len(keys)):
            x = (1103515245 * x + 12345) % (2 ** 31)
            vals.append(100.0 * x / 2 ** 31)
        P = {k: vals[i] for i, k in enumerate(keys)}
        C = {k: vals[len(keys) + i] for i, k in enumerate(keys)}
        Cov = {k: vals[2 * len(keys) + i] for i, k in enumerate(keys)}
        G = {k: vals[3 * len(keys) + i] for i, k in enumerate(keys)}
        ment = {k: i % 3 for i, k in enumerate(keys)}
        cal = S.calibration(A, keys, P, C, Cov, G, ment, {"legs": {"x": {"rho_w": 0.1}}})
        self.assertEqual(cal["passing_candidates"], ["ADD4", "MOD4"])
        self.assertTrue(cal["sentence"].startswith("Two combined scores (ADD4 and MOD4) passed"))
        self.assertIn("min_abs_rho_A_P", cal["composite"])
        self.assertNotIn("min_abs_rho_A_P", cal)

    def test_pass_record_carries_labels_and_w10(self):
        d = Path(tempfile.mkdtemp())
        s1, units = W.build(ROOT, "pass", d / "w")
        res = S.run(ROOT, s1, units, d / "o")
        self.assertEqual(res["record"]["w10_sentence"], CFG.W10_SENTENCE)
        self.assertIn("reduced panel", res["record"]["labels"])
        res2 = S.run(ROOT, *W.build(ROOT, "fail", d / "w2"), d / "o2")
        self.assertNotIn("w10_sentence", res2["record"])
        for k in ("w11_class", "w11_headline", "w2_bridge_sentence", "w2_bridge_note"):   # N11 / C4
            self.assertNotIn(k, res2["record"])

    def test_first_row_carries_aias_3_0_w11_and_w2_verbatim(self):         # N11, C4 of the locked AIAS 4.0 text
        d = Path(tempfile.mkdtemp())
        res = S.run(ROOT, *W.build(ROOT, "pass", d / "w"), d / "o")
        rec = res["record"]
        v = json.loads(S.git_show(ROOT, CFG.PROFILE_REF, "osf/aias_3_0/outputs/aias_3_0_values.json"))["values"]
        self.assertEqual(rec["w11_class"], v["CLASS"])
        self.assertEqual(rec["w11_headline"], v["HEADLINE"])
        self.assertEqual(rec["w2_bridge_sentence"], v["CAL_BRIDGE_SENTENCE"])
        text = (ROOT / CFG.PREREG_DIR / "PRE_REGISTRATION_aias_4_0_calibration_r6.md").read_text(encoding="utf-8")
        self.assertIn("W11", text)                                   # the headline holds em dashes, so the text cites it
        self.assertIn(CFG.W2_BRIDGE_SENTENCE, text)
        self.assertEqual(rec["w2_bridge_note"], CFG.W2_BRIDGE_NOTE)
        self.assertIn(CFG.W2_BRIDGE_NOTE, text)

    def test_w2_note_values_are_the_combined_values_of_record(self):   # values of record from 2026-12-15
        import csv as _csv
        import io as _io
        rows = {r["id"]: r for r in _csv.DictReader(_io.StringIO(
            S.git_show(ROOT, CFG.W2_RECOMPUTE_REF, CFG.W2_RECOMPUTE_PATH).decode("utf-8")))}
        for rid, (val, n) in CFG.W2_RECOMPUTE_ROWS.items():
            self.assertEqual(f"{float(rows[rid]['combined']):.3f}", val)
            self.assertIn(f"n = {n}", rows[rid]["statistic"])
            self.assertIn(f"= {val} for", CFG.W2_BRIDGE_NOTE)
            self.assertIn(f"(n = {n})", CFG.W2_BRIDGE_NOTE)

    def test_blind_and_concurrent_readings(self):
        self.assertTrue(S.mq_blind("2027-01-20T10:00:00-06:00", "2027-02-12T06:00:05Z"))
        self.assertFalse(S.mq_blind("2027-02-20T10:00:00-06:00", "2027-02-12T06:00:05Z"))
        self.assertIsNone(S.mq_blind(None, "2027-02-12T06:00:05Z"))
        self.assertIsNone(S.mq_blind("2027-01-20T10:00:00-06:00", None))
        self.assertEqual(len(S.concurrent_hits("python3 acquire_v0_47.py --collect\nvim notes\ngrep acquire_\n")), 1)

    def test_manifest_is_read_at_the_tag(self):
        import hashlib
        repo = Path(tempfile.mkdtemp())
        self._git(repo, "init", "-q")
        (repo / "a.txt").write_text("one\n", encoding="utf-8")
        (repo / "DEV.md").write_text("entry 0\n", encoding="utf-8")
        body = "".join(f"{hashlib.sha256((repo / n).read_bytes()).hexdigest()}  {n}\n" for n in ("a.txt", "DEV.md"))
        (repo / "M.sha256").write_text("# header\n" + body, encoding="utf-8")
        self._git(repo, "add", ".")
        self._git(repo, "commit", "-q", "-m", "lock")
        self._git(repo, "tag", "-a", "lock-tag", "-m", "lock")
        self.assertEqual(S.manifest_at(repo, "lock-tag", "M.sha256"), [])
        (repo / "DEV.md").write_text("entry 0\nentry 1 (after the lock)\n", encoding="utf-8")   # a later DEVIATIONS entry
        self.assertEqual(S.manifest_at(repo, "lock-tag", "M.sha256"), [])
        (repo / "a.txt").write_text("changed\n", encoding="utf-8")
        self._git(repo, "commit", "-q", "-am", "edit after the lock")
        self.assertEqual(len(S.manifest_at(repo, "HEAD", "M.sha256")), 2)
        self.assertEqual(S.manifest_at(repo, "lock-tag", "M.sha256"), [])

    def test_lock_day_problems(self):
        import types
        probs = LM.lock_day_problems()
        for want in ("V134_PREREG_TAG is still the placeholder", "V134_LOCK_COMMIT is not set", "T6_LOCK_TAG is not set",
                     "the text before the change log does not read as locked (DRAFT or cannot lock)",
                     "the decision record holds no lock-day go"):
            self.assertIn(want, probs)
        commit = S._git(ROOT, "rev-parse", "aias-4-0-prereg-r1^{commit}").stdout.strip()
        cfg = types.SimpleNamespace(V134_PREREG_TAG="aias-4-0-prereg-r1", V134_LOCK_COMMIT=commit, T6_LOCK_TAG="x",
                                    DECISION_FILE=CFG.DECISION_FILE)
        text = "# T\n\n**r5.** Locked.\n\n## §0 Plain summary\n"
        self.assertEqual(LM.lock_day_problems(cfg, text, {"lock_go": {"date": "2027-01-20"}}), [])
        self.assertEqual(len(LM.lock_day_problems(cfg, text + "x **[VERIFY AT LOCK]**\n", {"lock_go": {"date": "d"}})), 1)

    def test_upload_scan_flags_earlier_revisions_and_internal_names(self):
        d = Path(tempfile.mkdtemp())
        (d / CFG.UPLOAD_EXCLUDE[0]).write_text("old text\n", encoding="utf-8")
        (d / "notes.md").write_text("handed to the " + "la" + "ne of another study\n", encoding="utf-8")
        (d / "ok.md").write_text("wording rules W1 to W11 and a plane\n", encoding="utf-8")
        probs = LM.upload_problems(d)
        self.assertEqual(len(probs), 2, probs)
        self.assertTrue(any("earlier revision" in q for q in probs))
        self.assertTrue(any("internal process name" in q for q in probs))

    def test_stage1_files_committed_once_and_logged(self):
        repo = Path(tempfile.mkdtemp())
        self._git(repo, "init", "-q")
        mpath, spath = CFG.V134_LOCK_MANIFEST, CFG.V134_SCORER_PATH
        (repo / Path(spath).parent).mkdir(parents=True)
        (repo / spath).write_text("scorer\n", encoding="utf-8")
        ssha = S.sha256((repo / spath).read_bytes())
        (repo / Path(mpath).parent).mkdir(parents=True, exist_ok=True)
        (repo / mpath).write_text(f"{ssha}  {spath}\n", encoding="utf-8")
        self._git(repo, "add", ".")
        self._git(repo, "commit", "-q", "-m", "v1.34 lock")
        self._git(repo, "tag", "-a", "v1.34-prereg-r9", "-m", "lock")
        (repo / Path(CFG.V134_UNIT_FILE).parent).mkdir(parents=True)
        (repo / CFG.V134_UNIT_FILE).write_bytes(REHEARSAL)
        doc = {"GR": "MARGINAL", "status": "RUN", "prereg_tag": "v1.34-prereg-r9", "score_v1_34_sha256": ssha,
               "units_sha256": S.sha256(REHEARSAL)}
        (repo / CFG.V134_STAGE1_PATH).write_text(json.dumps(doc), encoding="utf-8")
        self._git(repo, "add", ".")
        self._git(repo, "commit", "-q", "-m", "Stage 1")
        self._git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
        tmp, prov = S.fetch_from_ref(repo, "HEAD", "v1.34-prereg-r9")
        self.assertEqual(prov["stage1_commit"], self._git(repo, "rev-parse", "HEAD"))
        doc["GR"] = "PASS"                                              # a second version of the Stage 1 file
        (repo / CFG.V134_STAGE1_PATH).write_text(json.dumps(doc), encoding="utf-8")
        self._git(repo, "commit", "-q", "-am", "Stage 1 again")
        self._git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
        with self.assertRaises(S.Refused):
            S.fetch_from_ref(repo, "HEAD", "v1.34-prereg-r9")

    def test_not_run_record_with_a_table_refuses(self):
        with self.assertRaises(S.Refused):
            S.verify_stage1_doc({"GR": "NOT RUN", "status": "NOT RUN"}, "t", "abc", "r")

    def test_v113_bands_and_floors_equal_the_config(self):
        self.assertEqual((A.SEP_CONFIRM, A.SEP_FALSIFY, A.FLOOR_UNITS, A.MIN_UNITS_PER_SUB),
                         (CFG.BAND_CONFIRMED, CFG.BAND_FALSIFIED, CFG.UNIT_FLOOR, CFG.UNITS_PER_CATEGORY_FLOOR))

    def test_lock_reading_must_read_in_time(self):                      # N10
        good = {"GR": "PASS", "prereg_tag": "t", "score_v1_34_sha256": "abc", "units_sha256": "r"}
        self.assertTrue(S.verify_stage1_doc(dict(good, lock_reading={"result": "in time"}), "t", "abc", "r")["checked"])
        self.assertTrue(S.verify_stage1_doc(good, "t", "abc", "r")["checked"])
        with self.assertRaises(S.Refused):
            S.verify_stage1_doc(dict(good, lock_reading={"result": "slip"}), "t", "abc", "r")

    def test_k1_false_branches(self):                                   # N15
        keys = sorted(S.read_profile(ROOT)["units"])
        P = {k: float(i % 50) for i, k in enumerate(keys)}
        ment = {k: i % 3 for i, k in enumerate(keys)}
        for leg in ({"rho_w": None}, {"rho_w": CFG.K1_MAX + 0.01}):
            cal = S.calibration(A, keys, P, dict(P), dict(P), {}, ment, {"legs": {"x": leg}})
            self.assertFalse(cal["candidates"]["ADD4"]["K1_4"])
            self.assertFalse(cal["candidates"]["MOD4"]["K1_4"])
            self.assertEqual(cal["passing_candidates"], [])
        cal = S.calibration(A, keys, P, dict(P), dict(P), {}, ment, {"legs": {"x": {"rho_w": CFG.K1_MAX}}})
        self.assertTrue(cal["candidates"]["ADD4"]["K1_4"])

    def test_k3_margin_edge(self):                                      # N15
        keys = sorted(S.read_profile(ROOT)["units"])
        P = {k: float((i * 7) % 61) for i, k in enumerate(keys)}
        ment = {k: i % 3 for i, k in enumerate(keys)}
        for d, want in ((CFG.K3_MARGIN + 0.01, False), (CFG.K3_MARGIN - 0.01, True)):
            a = {k: P[k] + (d if ment[k] in (1, 2) else 0.0) for k in keys}
            self.assertEqual(S._k2_k3(A, a, keys, P, ment)["k3"], want)


if __name__ == "__main__":
    unittest.main()

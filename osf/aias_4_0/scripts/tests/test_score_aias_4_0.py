#!/usr/bin/env python3
"""Synthetic-data tests for score_aias_4_0.py (AIAS 4.0 release scorer, written before the lock).

No program data are read and no release statistic is computed on real data: every score below is generated
here, and every repository used by the run-level tests is a scratch git repository in a temporary directory
(the only reads from the programme repository are the pinned locked scorers, as code). Run:

    python3 osf/aias_4_0/scripts/tests/test_score_aias_4_0.py
"""
import copy
import csv
import hashlib
import io
import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
import score_aias_4_0 as S  # noqa: E402

V13 = S.V13
SIZES = {"v0.19": 16, "v0.20": 24, "v0.21": 24, "v0.22": 24, "v0.23": 24}     # 112 units
SUB13 = {v: k for k, v in S.CODER_SUB.items()}


NAMED = {("v0.19", 15): "Denon", ("v0.20", 23): "Eucerin", ("v0.22", 21): "Chevrolet", ("v0.22", 22): "BMW",
         ("v0.22", 23): "Bentley", ("v0.23", 23): "Jack Daniel's"}   # the COI keys S-COI / SA drop


def all_keys():
    return [(c, NAMED.get((c, j), f"B{j:02d}")) for c, n in SIZES.items() for j in range(n)]


def world(seed, w_all=0.0, w_cov=0.0, w_p=0.0, g_rated=None, c_rated=None, mentions=None, t5_noise=3.0):
    """Synthetic units: latent P, C*, Cov*; G* built from latent mixing weights and discretised through o / g."""
    rng = np.random.default_rng(seed)
    units = {}
    for k in all_keys():
        lat = rng.normal(size=3)
        e = rng.normal()
        rest = max(0.0, 1.0 - w_all ** 2 - w_cov ** 2 - w_p ** 2)
        gl = w_all * lat.sum() / math.sqrt(3) + w_cov * lat[2] + w_p * lat[0] + math.sqrt(rest) * e
        g = int(rng.integers(6, 40))
        o = int(np.clip(round(g / (1.0 + math.exp(-1.5 * gl))), 0, g))
        rated = g_rated is None or k in g_rated
        P, C, Cov = (float(np.clip(50 + 18 * lat[i], 0, 100)) for i in range(3))
        u = {"P": P, "C": C if (c_rated is None or k in c_rated) else None, "Cov": Cov,
             "Cov_alt": float(np.clip(Cov + rng.normal() * 6, 0, 100)),
             "g": g if rated else int(rng.integers(0, 6)), "has_db": True, "house": False,
             "mentions": int(rng.integers(3, 40)) if mentions is None else mentions(k, rng)}
        u["o"] = min(o, u["g"])
        u["G"] = 100.0 * u["o"] / u["g"] if (rated and u["g"] >= 6) else None
        u.update(P5=float(np.clip(P + rng.normal() * t5_noise, 0, 100)),
                 C5=None if u["C"] is None else float(np.clip(u["C"] + rng.normal() * t5_noise, 0, 100)),
                 g5=u["g"], o5=u["o"], G5=u["G"], G_noGem=u["G"], Gpool=u["G"])
        units[k] = u
    return units


def core(units, n_perm=0, h6=None, centred=True):
    return S.dissociation_core(units, S.PRIMARY_SEEDS, n_perm, 0, centred, h6)


def cls_of(units, g4=None):
    return S.class_block(core(units), g4 or {"rows": []})["class"]


def find_world(target, grid, tries=40):
    for seed in range(tries):
        for kw in grid:
            u = world(1000 + seed, **kw)
            if cls_of(u) == target:
                return u
    raise AssertionError(f"no synthetic world reached class {target}")


class TestLockedCode(unittest.TestCase):
    def test_pins_loaded_from_git(self):
        for name in ("score_v1_10", "score_v1_14", "score_aias_6_0_preview", "score_v1_12", "score_v1_13"):
            self.assertIn(name, S.LOADED)
            self.assertEqual(S.LOADED[name]["git_blob"], S.LOCKED_CODE[name]["blob"])
            self.assertEqual(len(S.LOADED[name]["sha256"]), 64)

    def test_seeds_as_section_2(self):
        self.assertEqual(S.SEEDS["H4_G_Joint"], 404001)
        self.assertEqual([S.SEEDS[n] for n in ("H4_G_P_U4", "H4_G_C_U4", "H4_G_Cov_U4")], [404002, 404003, 404004])
        self.assertEqual((S.SEEDS["calibration_bootstrap"], S.SEEDS["calibration_selection_bootstrap"],
                          S.SEEDS["dissociation_bootstrap"]), (404010, 404011, 404020))
        self.assertEqual([S.SENS_SEEDS[s] for s in S.SENS_ORDER], list(range(404030, 404039)))
        self.assertEqual(len(S.CANDIDATE_ORDER), 8)


class TestCandidates(unittest.TestCase):
    def test_add4_mod4(self):
        self.assertAlmostEqual(S.composite4(40, 60, None, 80, "ADD4"), 60.0)
        self.assertAlmostEqual(S.composite4(40, None, None, None, "ADD4"), 40.0)
        self.assertAlmostEqual(S.composite4(40, 100, None, 0, "MOD4"), 40 * 1.0 * 0.5 * 0.5)
        self.assertIsNone(S.composite4(None, 50, 50, 50, "ADD4"))

    def test_shrink_floor_and_category_mean(self):
        units = {("v0.19", "a"): {"g": 4, "o": 1, "has_db": True}, ("v0.19", "b"): {"g": 6, "o": 6, "has_db": True},
                 ("v0.19", "c"): {"g": 0, "o": 0, "has_db": True}, ("v0.19", "d"): {"g": 9, "o": 9, "has_db": False}}
        gbar = S.g_category_means(units)["v0.19"]
        self.assertAlmostEqual(gbar, 100 * 7 / 10)            # d has no D_b: excluded
        sh = S.g_shrink_map(units)
        w = 4 / (4 + 6)
        self.assertAlmostEqual(sh[("v0.19", "a")], w * 25.0 + (1 - w) * gbar)
        self.assertIsNone(sh[("v0.19", "c")])                  # g = 0: NOT RATED, never imputed
        self.assertIsNone(sh[("v0.19", "d")])                  # no D_b: NOT RATED
        fl = S.g_floor_map(units, 6)
        self.assertIsNone(fl[("v0.19", "a")])
        self.assertEqual(fl[("v0.19", "b")], 100.0)
        self.assertEqual(S.g_floor_map(units, 3)[("v0.19", "a")], 25.0)

    def test_cov_rules_pair(self):
        self.assertEqual(S.cov_rules_from_3_0("FLOOR"), {"SEL": "FLOOR", "ALT": "SHRINK"})
        self.assertEqual(S.cov_rules_from_3_0("SHRINK"), {"SEL": "SHRINK", "ALT": "FLOOR"})
        with self.assertRaises(S.Halt):
            S.cov_rules_from_3_0("MID")


class TestNotRatedNeverImputed(unittest.TestCase):
    def test_units_unchanged_and_sets_exclude_not_rated(self):
        u = world(7, g_rated=set(all_keys()[::2]), c_rated=set(all_keys()[::3]))
        before = copy.deepcopy(u)
        S.calibration(u, S.cov_rules_from_3_0("FLOOR"), n_boot=0)
        c = core(u)
        self.assertEqual(u, before)                            # nothing written back, nothing filled in
        k4 = S.u4_keys(u)
        self.assertTrue(all(u[k]["G"] is not None and u[k]["C"] is not None for k in k4))
        self.assertEqual(len(k4), sum(1 for k in u if u[k]["G"] is not None and u[k]["C"] is not None))
        t = S.rho_pair({k: v["G"] for k, v in u.items()}, {k: v["P"] for k, v in u.items()})
        self.assertEqual(t["n"], sum(1 for v in u.values() if v["G"] is not None))
        self.assertLessEqual(c["U4"]["n"], len(k4))


class TestJointTest(unittest.TestCase):
    def test_r_adj_matches_manual_regression_and_seed(self):
        u = world(11, w_all=0.5)
        keys = S.u4_keys(u)
        old = S.P6.I_SEEDS["G"]
        r = S.joint_test(u, keys, 404001, 20)
        self.assertEqual(S.P6.I_SEEDS["G"], old)               # the Preview's seed table restored
        self.assertEqual(r["perm_seed"], 404001)
        g = np.array([k[0] for k in keys])
        cols = [S.V12.centred_within_ranks(np.array([u[k][f] for k in keys], float), g) for f in ("G", "P", "C", "Cov")]
        y, X = cols[0], np.column_stack(cols[1:])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        r2 = 1 - float((y - X @ beta) @ (y - X @ beta)) / float(y @ y)
        n, c = len(keys), 5
        r_adj = math.sqrt(max(0.0, 1 - (1 - r2) * (n - c) / (n - c - 3)))
        self.assertAlmostEqual(r["R_adj"], r_adj, places=12)
        self.assertEqual(r["j"], 3)


class TestClasses(unittest.TestCase):
    def test_class_rule_table(self):
        W = S.SEP_WORDS
        for g2 in W:
            for g3 in W:
                c = S.classify(g2, g3)["class"]
                if "FALSIFIED" in (g2, g3):
                    self.assertEqual(c, "C")
                elif g2 == "UNDETERMINED":
                    self.assertEqual(c, "U")
                elif g2 == "MARGINAL" or g3 in ("MARGINAL", "UNDETERMINED"):
                    self.assertEqual(c, "B")
                else:
                    self.assertEqual(c, "A")
        self.assertEqual(S.classify("CONFIRMED", "CONFIRMED", [{"pair": "CovxG", "partner": "Cov", "rho": -0.5}])["class"], "C")
        self.assertEqual(S.classify("CONFIRMED", "CONFIRMED", [{"pair": "RxG", "partner": "R", "rho": 0.9}])["class"], "A")
        self.assertEqual(S.classify("CONFIRMED", "CONFIRMED", [{"pair": "PxG", "partner": "P", "rho": 0.45}])["class"], "A")

    def test_class_A_reachable(self):
        u = find_world("A", [dict()])
        self.assertEqual(S.class_block(core(u), {"rows": []})["HEADLINE"], S.CLASS_TEXT["A"]["HEADLINE"])

    def test_class_B_reachable(self):
        u = find_world("B", [dict(w_cov=0.45), dict(w_all=0.45), dict(w_cov=0.55)])
        b = S.class_block(core(u), {"rows": []})
        self.assertTrue(b["fill"]["overlap"])

    def test_class_C_reachable(self):
        find_world("C", [dict(w_all=0.95), dict(w_cov=0.9)])

    def test_class_C_from_preview_row(self):
        u = find_world("A", [dict()])
        g4 = S.preview_rows({"K": ["P", "C"], "descriptive_marginal_pairs": {
            "PxG": {"rho": 0.55, "n": 42, "verdict": "FALSIFIED"}, "CxG": {"rho": 0.1, "n": 40, "verdict": "CONFIRMED"}}})
        self.assertEqual(g4["G_in_K"], False)
        self.assertEqual(S.class_block(core(u), g4)["class"], "C")

    def test_U4_below_floor_is_undetermined_class_U(self):
        # the locked bound's shape: 33 units rated on G* and Cov* (10 / 5 / 8 / 5 / 5); one v0.20 unit not rated on C*
        per = {"v0.19": 10, "v0.20": 5, "v0.21": 8, "v0.22": 5, "v0.23": 5}
        g_rated = {(c, f"B{j:02d}") for c, n in per.items() for j in range(n)}
        c_rated = set(all_keys()) - {("v0.20", "B00")}
        u = world(5, g_rated=g_rated, c_rated=c_rated)
        c = core(u)
        self.assertEqual(c["U4"]["n"], 32)
        self.assertEqual(c["H4_G_Joint"]["n"], 28)             # v0.20 (4 units) leaves every U4 statistic
        self.assertEqual(c["H4_G_Joint"]["verdict"], "UNDETERMINED")
        b = S.class_block(c, {"rows": []})
        self.assertEqual(b["class"], "U")
        self.assertIn("28 brands in 4 categories", b["fill"]["cause"])


class TestH6Carry(unittest.TestCase):
    def test_carry_and_parity_halt(self):
        per = {"v0.19": 10, "v0.20": 5, "v0.21": 8, "v0.22": 5, "v0.23": 5}
        g_rated = {(c, f"B{j:02d}") for c, n in per.items() for j in range(n)}
        u = world(9, g_rated=g_rated)
        c0 = core(u)
        keys = c0["_pair_keys"]["H4_G_Cov_U4"]
        rho = c0["pairs"]["H4_G_Cov_U4"]["rho_w"]
        c1 = core(u, h6={"rho": rho, "n": 33, "verdict": "MARGINAL", "keys": keys})
        self.assertEqual(c1["pairs"]["H4_G_Cov_U4"]["verdict"], "MARGINAL")
        self.assertIn("carried", c1["pairs"]["H4_G_Cov_U4"]["source"])
        with self.assertRaises(S.Halt):
            core(u, h6={"rho": rho + 1e-6, "n": 33, "verdict": "MARGINAL", "keys": keys})
        c2 = core(u, h6={"rho": 0.0, "n": 33, "verdict": "MARGINAL", "keys": keys[1:]})   # other set: not carried
        self.assertEqual(c2["pairs"]["H4_G_Cov_U4"]["source"], "AIAS 4.0")


class TestCalibration(unittest.TestCase):
    def test_candidate_composite_reported_not_adopted(self):
        u = world(21)
        out = S.calibration(u, S.cov_rules_from_3_0("FLOOR"), n_boot=0)
        self.assertEqual(out["n_candidates"], 8)
        self.assertEqual(out["outcome"], "CANDIDATE COMPOSITE")
        self.assertIsNotNone(out["selected"])
        self.assertFalse(out["adopted"])

    def test_no_composite(self):
        u = world(22, w_p=0.97)                                # G* ranks brands as Presence does: K1_4 fails
        out = S.calibration(u, S.cov_rules_from_3_0("FLOOR"), n_boot=0)
        self.assertEqual(out["outcome"], "NO COMPOSITE")
        self.assertIsNone(out["selected"])
        self.assertTrue(all(not r["K1_4"]["pass"] for r in out["candidates"]))
        self.assertIn(out["best_rho_A_P"]["candidate"], [r["candidate"] for r in out["candidates"]])

    def test_ties_go_to_the_simpler_choice(self):
        u = world(23, t5_noise=0.0)                            # t5 = t4: every criterion is 1.0 -> all tied
        out = S.calibration(u, S.cov_rules_from_3_0("FLOOR"), n_boot=0)
        if all(r["passes_all"] for r in out["candidates"]):
            self.assertEqual(out["selected"], "FLOOR+SEL+ADD4")
        else:
            passing = [r["candidate"] for r in out["candidates"] if r["passes_all"]]
            order = ["+".join(c) for c in S.CANDIDATE_ORDER]
            self.assertEqual(out["selected"], sorted(passing, key=order.index)[0])

    def test_k3_windfall(self):
        pos = {k: i for i, k in enumerate(all_keys())}
        u = world(24, mentions=lambda k, rng: 0 if pos[k] % 3 == 0 else (1 if pos[k] % 3 == 1 else 20))
        for k, v in u.items():
            if v["mentions"] == 0:
                v["P"], v["G"], v["C"], v["Cov"] = 5.0, None, None, None
            elif v["mentions"] == 1:
                v["P"], v["G"], v["C"], v["Cov"] = 10.0, 100.0, None, 100.0     # one mention buys a high score
        G4 = S.g_candidate(u, "FLOOR")
        Cv = S.cov_candidate(u, "SEL")
        A = S.composite_map(u, G4, Cv, "ADD4")
        k3 = S.constraints4(u, G4, Cv, A)["K3_4"]
        self.assertFalse(k3["pass"])
        self.assertGreater(k3["dA"], k3["dP"] + 5)


class TestGateAndSQ(unittest.TestCase):
    def test_mq_gate_refuses_unless_pass(self):
        cfg = S.CONFIG
        ok = {"status": "RUN", "prereg_tag": cfg["v1.22"]["lock_tag"]}
        self.assertTrue(S.mq_gate(ok, "PASS", cfg)["ok"])
        for gb in ("FAIL", "MARGINAL", "UNDETERMINED", None):
            with self.assertRaises(S.Refused):
                S.mq_gate(ok, gb, cfg)
        with self.assertRaises(S.Refused):
            S.mq_gate({"status": "NOT_RUN_PENDING", "prereg_tag": cfg["v1.22"]["lock_tag"]}, "PASS", cfg)

    def test_sq_curly_count(self):
        rec = lambda i, t, m="gpt-6-astra": {"call_id": f"c{i}", "condition": "S1", "phase": "B", "model_requested": m,
                                            "served_model": m, "status": "ok", "text": t, "run": 1, "substrate": "v20"}
        recs = [rec(1, "Try Paula’s Choice"), rec(2, "Paula's Choice and Paula’s Choice"),
                rec(3, "L‘Oréal Paris", "gemini-4-argon"), rec(4, "nothing")]
        c = S.sq_curly_count(recs)
        self.assertEqual(c["Paula's Choice"]["total"], 1)
        self.assertEqual(c["L'Oréal Paris"]["by_model"], {"gemini-4-argon": 1})

    def test_sensitivities_listed_and_never_change_primary(self):
        u = world(31)
        g4 = {"rows": []}
        c = core(u)
        prim = S._brief(c, g4)
        sens = S.sensitivities(u, g4, n_perm=0)
        self.assertEqual([k for k in sens if k != "seeds"], S.SENS_ORDER)
        self.assertEqual(set(sens["SC"]), set(SIZES))
        self.assertEqual(set(sens["SI"]), {"floor_3", "floor_10"})
        self.assertEqual(sens["SA"]["U4_n"], c["U4"]["n"] - 1)
        ch = S.verdict_changes(prim, sens)
        self.assertTrue(all(set(x) == {"sensitivity", "test", "primary", "under_sensitivity"} for x in ch))
        again = S._brief(core(u), g4)                          # the primary is unchanged by the sensitivities
        self.assertEqual(again["class"], prim["class"])
        self.assertEqual(again["H4_G_Joint"]["R_adj"], prim["H4_G_Joint"]["R_adj"])
        self.assertEqual(again["pairs"], prim["pairs"])


# ===========================================================================
# Run-level tests on a scratch git repository holding synthetic inputs at the configured paths
# ===========================================================================
N3 = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-argon")
CLASSES_MD = ("# synthetic source classes\n\n```classes:multi_suffix\nco.uk\n```\n\n"
              "```classes:redirect_hosts\nvertexaisearch.cloud.google.com\n```\n\n"
              "```classes:news\nexample-news.com\n```\n\n```classes:retailer\nexample-shop.com\n```\n")


def _git(d, *a):
    return subprocess.run(["git", "-C", str(d), *a], check=True, capture_output=True, text=True).stdout.strip()


def _put(root, rel, data):
    p = Path(root) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))


def _csv(header, rows):
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return s.getvalue()


def _fmt(v):
    return "" if v is None else repr(float(v))


def make_repo(tmp, gb="PASS", class30="A", tamper_gstar=False, seed=3):
    """Scratch repository: synthetic t4 S1 answers, v1.13-style verdicts computed with v1.13's own functions, v1.12 /
    AIAS 3.0 / v0.45 / v1.22 files with the configured paths, a locked pre-registration tag and anchor."""
    root = Path(tmp)
    _git(root, "init", "-q")
    _git(root, "config", "user.email", "t@example.invalid")
    _git(root, "config", "user.name", "test")
    cfg = copy.deepcopy(S.CONFIG)
    for k in ("v1.22", "v1.13", "v1.12", "v0.45", "preview", "sq"):
        cfg[k]["ref"] = "inputs"
    cfg["v0.42"]["raw_ref"] = cfg["v0.42"]["scored_ref"] = "inputs"
    cfg["v1.22"]["g_stats_t5"] = "osf/methodology/v1_22/outputs/stage1/g_stats_t5_synthetic.csv"
    cfg["v1.22"]["g_star_pool"] = "osf/methodology/v1_22/outputs/stage1/g_star_pool_synthetic.csv"
    rng = np.random.default_rng(seed)
    keys = all_keys()
    for name in ("score_v1_13", "score_v1_12"):        # the pinned scorers at the paths the readers blob-check
        spec = S.LOCKED_CODE[name]
        _put(root, spec["path"], subprocess.run(["git", "-C", str(S.ROOT), "show", f"{spec['ref']}:{spec['path']}"],
                                                check=True, capture_output=True).stdout)
    # D_b list (v1.13 registry shape): two defunct automotive units without a domain
    dom = {k: f"brand{i:03d}-site.com" for i, k in enumerate(keys)}
    nodb = {("v0.22", "B00"), ("v0.22", "B01")}
    map_rows = [[SUB13[c], b, b, b, "NONE" if (c, b) in nodb else "RESOLVED", "" if (c, b) in nodb else dom[(c, b)],
                 "", "synthetic", "", ""] for c, b in keys]
    map_csv = _csv(["substrate", "brand_id", "brand", "coder_key", "status", "domain", "aliases", "source",
                    "ambiguity", "runner_decision"], map_rows)
    _put(root, cfg["v1.13"]["unit_map"], map_csv)
    _put(root, cfg["v1.13"]["classes"], CLASSES_MD)
    # t4 S1 answers and coded Phase B rows
    records, coded = [], {s: [] for s in S.SUBSTRATES_V13}
    i = 0
    for c, b in keys:
        q = rng.uniform(0.05, 0.95)
        for _ in range(int(rng.integers(0, 16))):
            i += 1
            m = N3[int(rng.integers(0, 3))]
            src = []
            if rng.uniform() < 0.85:
                src.append({"url": f"https://www.{dom[(c, b)]}/p" if rng.uniform() < q else
                            "https://example-news.com/a", "title": "t"})
            text = "Paula’s Choice is named here" if (c == "v0.20" and i % 17 == 0) else "an answer"
            records.append({"call_id": f"t4-{i}", "condition": "S1", "phase": "B", "model_requested": m,
                            "served_model": m, "status": "ok", "text": text, "run": int(rng.integers(1, 4)),
                            "substrate": SUB13[c], "provider": "x", "search": {"sources": src}})
            coded[SUB13[c]].append([f"t4-{i}", c, b, m, "S1", 1, "p", "f", 1])
    _put(root, cfg["v0.42"]["raw"], "".join(json.dumps(r) + "\n" for r in records))
    hdr = ["call_id", "substrate", "brand", "model", "condition", "run", "probe_id", "frame_id", "mentioned"]
    for s in S.SUBSTRATES_V13:
        _put(root, f"{cfg['v0.42']['coded_dir']}/{s}_phase_b.csv", _csv(hdr, coded[s]))
        _put(root, f"{cfg['sq']['coded_dir']}/{s}_phase_b.csv", _csv(hdr, coded[s]))
    # v1.13 statistics with v1.13's own functions (so that MQ_Parity (a) holds by construction)
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "c.md").write_text(CLASSES_MD, encoding="utf-8")
        (Path(d) / "m.csv").write_text(map_csv, encoding="utf-8")
        classes, units13 = V13.load_classes(Path(d) / "c.md"), V13.load_brand_domains(Path(d) / "m.csv")
    stats = S.g_pipeline(records, [dict(zip(hdr, map(str, r))) for s in coded.values() for r in s], units13, classes, N3)
    # Cov*, P, C* (v1.12 unit table = AIAS 3.0 profile; parity (c) holds by construction)
    P = {k: float(rng.uniform(0, 100)) for k in keys}
    C = {k: (float(rng.uniform(40, 100)) if rng.uniform() < 0.7 else None) for k in keys}
    cov = {k: (float(rng.uniform(20, 80)) if rng.uniform() < 0.6 else None) for k in keys}
    cov_shr = {k: (cov[k] if cov[k] is not None else float(rng.uniform(40, 60))) for k in keys}
    ment = {k: int(rng.integers(0, 30)) for k in keys}
    _put(root, cfg["v1.12"]["unit_table"], _csv(
        ["substrate", "brand", "cov_star", "rated", "cov_star_N3", "P_comparator", "C_star_comparator",
         "t4_mentions_N3_S0"],
        [[c, b, _fmt(cov[(c, b)]), int(cov[(c, b)] is not None), _fmt(cov[(c, b)]), _fmt(P[(c, b)]), _fmt(C[(c, b)]),
          ment[(c, b)]] for c, b in keys]))
    s30 = cfg["aias_3_0"]
    prof = _csv(["substrate", "brand", "P", "C_star", "cov_star", "cov_star_shr", "t4_mentions_N3_S0"],
                [[c, b, _fmt(P[(c, b)]), _fmt(C[(c, b)]), _fmt(cov[(c, b)]), _fmt(cov_shr[(c, b)]), ment[(c, b)]]
                 for c, b in keys])
    _put(root, s30["profile"], prof)
    _put(root, s30["sq_profile"], prof)
    _put(root, s30["calibration"], json.dumps({"selected": None, "outcome": "NO COMPOSITE"}))
    _put(root, s30["dissociation"], json.dumps({"class": class30}))
    # v1.13 verdict file, with H6 computed by v1.13's functions on (G*, Cov*_N3)
    gs = V13.gstar_map(stats)
    cov13 = {(SUB13[c], b): cov[(c, b)] for c, b in keys}
    pk, x, y, g, info = V13.paired(gs, cov13)
    leg = V13.sep_leg(gs, cov13, 113006, 0, 0)
    units_doc = {f"{k[0]}|{k[1]}": dict(v, house_portal_domain=(k == ("v20", "B05"))) for k, v in stats.items()}
    if tamper_gstar:
        k0 = next(k for k, v in units_doc.items() if v["rated"])
        units_doc[k0]["G_star"] += 1.0
    _put(root, cfg["v1.13"]["verdicts"], json.dumps({
        "phase": "v1.13", "stage": "C1", "panel_models": list(N3), "dropped_models": [], "units": units_doc,
        "gate": {"verdict": "MARGINAL"},
        "stage_C2": {"coverage": {"H6_Sep_Coverage": V13.sep_verdict([leg]), "leg": leg}}}, default=str))
    # t5: v0.45 unit table, v1.22's HB2 file, g / o at t5, G*_pool
    rows45, rows_g5, rows_go, rows_pool = [], [], [], []
    for (c, b) in keys:
        st = stats[(SUB13[c], b)]
        rows45.append([c, b, _fmt(P[(c, b)] + rng.normal() * 3), _fmt(rng.uniform(0, 9)),
                       "defined" if rng.uniform() < 0.8 else "zero", int(rng.integers(0, 30))])
        rows_g5.append([c, b, _fmt(st["G_star"] if st["rated"] else None)])
        rows_go.append([c, b, st["g"], st["o"] if st["o"] is not None else ""])
        rows_pool.append([c, b, _fmt(st["G_star"] if st["g"] >= 3 and st["G_star"] is not None else None)])
    c45 = cfg["v0.45"]["columns"]
    _put(root, cfg["v0.45"]["unit_table"], _csv(["substrate", "brand", c45["P"], c45["phi"], c45["partition"],
                                                 c45["mentions"]], rows45))
    _put(root, cfg["v1.22"]["g_star_t5"], _csv(["substrate", "brand", "value"], rows_g5))
    _put(root, cfg["v1.22"]["g_stats_t5"], _csv(["substrate", "brand", "g", "o"], rows_go))
    _put(root, cfg["v1.22"]["g_star_pool"], _csv(["substrate", "brand", "value"], rows_pool))
    _put(root, cfg["v1.22"]["stage1"], json.dumps({
        "phase": "v1.22", "stage": 1, "status": "RUN", "prereg_tag": cfg["v1.22"]["lock_tag"],
        "verdicts": {"GB": gb, "HB1": "CONFIRMED", "HB2": "CONFIRMED", "HB3": "UNDETERMINED", "HB4": "CONFIRMED"},
        "results": {"HB2": {"rho_pw": 0.61, "n": 38}}}))
    _put(root, cfg["preview"]["results"], json.dumps({"K": ["P", "C", "Cov"], "descriptive_marginal_pairs": {
        "PxG": {"rho": 0.2, "n": 40, "verdict": "CONFIRMED"}, "CovxG": {"rho": -0.3, "n": 33, "verdict": "MARGINAL"}}}))
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "synthetic inputs")
    _git(root, "tag", "inputs")
    _git(root, "tag", s30["ref"])
    # the lock: pre-registration, manifest, tag, then the anchor naming the tag's commit
    pre, dev = f"{S.PHASE_DIR}/prereg/PRE_REGISTRATION_aias_4_0.md", cfg["deviations"]
    _put(root, pre, "synthetic pre-registration\n")
    _put(root, dev, "Entry 0\n")
    man = "".join(f"{hashlib.sha256((root / f).read_bytes()).hexdigest()}  {f}\n" for f in sorted([pre, dev]))
    _put(root, cfg["manifest"], man)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "lock")
    _git(root, "tag", "-a", cfg["prereg_tag"], "-m", "lock")
    _put(root, cfg["anchor"], json.dumps({"tag": cfg["prereg_tag"], "commit": _git(root, "rev-parse", "HEAD"),
                                          "lock_manifest_sha256": hashlib.sha256(man.encode()).hexdigest()}))
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "anchor")
    return root, cfg


class TestRuns(unittest.TestCase):
    def test_end_to_end_once_each_and_overwrite_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d)
            cal = S.run("calibration", root, cfg, n_perm=30, n_boot=30)
            self.assertIn(cal["outcome"], ("NO COMPOSITE", "CANDIDATE COMPOSITE"))
            self.assertEqual(len(cal["candidates"]), 8)
            self.assertTrue(cal["checks"]["MQ_Parity"]["ok"])
            self.assertEqual(cal["checks"]["MQ_Gate"]["GB"], "PASS")
            self.assertTrue(cal["checks"]["MQ_Blind"]["ok"])
            log = json.loads((root / cfg["out_dir"] / "inputs_read_aias_4_0_calibration.json").read_text())
            self.assertTrue(all(len(v["sha256"]) == 64 and len(v["git_blob"]) == 40 for v in log["inputs"].values()))
            dis = S.run("dissociation", root, cfg, n_perm=30, n_boot=30)
            self.assertIn(dis["class"]["class"], ("A", "B", "C", "U"))
            self.assertEqual(dis["S_Q"]["status"], "computed")
            self.assertEqual(dis["S_Q"]["coding_sensitive"], [])        # identical S-Q tables: no label moves
            self.assertGreater(dis["S_Q"]["curly_only_S1_answers"]["Paula's Choice"]["total"], 0)
            self.assertTrue(dis["G4_preview_rows"]["issued"])
            self.assertNotIn("status", dis["sensitivities"]["SG"])
            cl = S.run("class", root, cfg)
            self.assertEqual(cl["class"]["class"], dis["class"]["class"])
            for mode in ("calibration", "dissociation", "class"):
                with self.assertRaises(S.Refused):
                    S.run(mode, root, cfg, n_perm=10, n_boot=10)

    def test_gate_refuses_fail_marginal_undetermined(self):
        for gb in ("FAIL", "MARGINAL", "UNDETERMINED"):
            with self.subTest(gb=gb), tempfile.TemporaryDirectory() as d:
                root, cfg = make_repo(d, gb=gb)
                with self.assertRaises(S.Refused):
                    S.run("calibration", root, cfg, n_perm=10, n_boot=10)
                self.assertFalse((root / cfg["out_dir"]).exists())       # nothing written, nothing computed

    def test_parity_failure_halts_before_any_statistic(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d, tamper_gstar=True)
            with self.assertRaises(S.Halt) as cm:
                S.run("dissociation", root, cfg, n_perm=10, n_boot=10)
            self.assertNotIsInstance(cm.exception, S.Refused)
            self.assertIn("MQ_Parity", str(cm.exception))
            out = root / cfg["out_dir"]
            self.assertFalse((out / cfg["out_names"]["dissociation"]).exists())
            self.assertEqual(len(list((out / "halts").glob("halt_dissociation_*.json"))), 1)

    def test_lock_and_aias_3_0_class_C_refuse(self):
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d)
            (root / S.PHASE_DIR / "prereg" / "PRE_REGISTRATION_aias_4_0.md").write_text("edited after the lock\n")
            with self.assertRaises(S.Refused) as cm:
                S.run("calibration", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("MQ_Lock", str(cm.exception))
        with tempfile.TemporaryDirectory() as d:
            root, cfg = make_repo(d, class30="C")
            with self.assertRaises(S.Refused) as cm:
                S.run("dissociation", root, cfg, n_perm=10, n_boot=10)
            self.assertIn("G5", str(cm.exception))


if __name__ == "__main__":
    unittest.main(verbosity=2)

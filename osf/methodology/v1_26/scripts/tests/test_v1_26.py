"""Unit tests for v1.26 (#33) DRAFT r0: probes, cost, acquisition guards (no network), scorer, simulation.
Run: python -m unittest discover -s osf/methodology/v1_26/scripts/tests -v   (from the repository root)"""
import hashlib
import json
import socket
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[1]
V125 = SCRIPTS.parent
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(V125 / "prereg"))
import acquire_v1_26 as Q  # noqa: E402
import build_probes_v1_26 as B  # noqa: E402
import cost_v1_26 as C  # noqa: E402
import score_v1_26 as S  # noqa: E402
import simulate_power_v1_26 as P  # noqa: E402

A = S.A
UTC = timezone.utc


class NoNetwork:
    def __enter__(self):
        self.p = mock.patch.object(socket.socket, "connect", side_effect=AssertionError("network used"))
        self.p.start()

    def __exit__(self, *a):
        self.p.stop()


class TestProbes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pa = B.load_paper_a()
        cls.probes = [json.loads(x) for x in B.OUT_JSONL.read_text().splitlines()]

    def test_counts(self):
        self.assertEqual(len(self.probes), 225)
        for arm in B.ARMS:
            self.assertEqual(sum(p["arm"] == arm for p in self.probes), 75)

    def test_w0_is_paper_a_byte_for_byte(self):
        w0 = {p["paper_a_probe_id"]: p["prompt"] for p in self.probes if p["arm"] == "W0"}
        self.assertEqual(w0, {p["probe_id"]: p["prompt"] for p in self.pa})

    def test_only_question_changes(self):
        sit = {p["probe_id"]: p.get("situation") for p in self.pa}
        for p in self.probes:
            if p["role"] == "CEP":
                self.assertTrue(p["prompt"].startswith(sit[p["paper_a_probe_id"]] + " "))
                self.assertEqual(p["prompt"], sit[p["paper_a_probe_id"]] + " " + p["question"])
            else:
                self.assertEqual(p["prompt"], p["question"])

    def test_question_words(self):
        for p in self.probes:
            q = p["question"]
            if p["arm"] == "W1":
                self.assertTrue(q.endswith("Name five brands."))
            else:
                self.assertTrue(q.endswith("Name several brands."))
            if p["arm"] == "W2":
                self.assertIn(" are best", q)

    def test_brand_free_and_deterministic(self):
        reg = json.loads(B.REGISTRY.read_text())
        self.assertEqual(B.brand_hits(self.probes, reg), [])
        rebuilt = "".join(json.dumps(p, ensure_ascii=False) + "\n" for p in B.build(self.pa))
        self.assertEqual(rebuilt, B.OUT_JSONL.read_text())


class TestCost(unittest.TestCase):
    def test_paper_a_reproduced(self):
        rows, _ = C.load_raw()
        r = C.paper_a_reproduction(rows)
        self.assertAlmostEqual(r["recorded_usd"], r["recomputed_usd"], places=6)

    def test_under_cap(self):
        rows, _ = C.load_raw()
        table, tot = C.estimate(rows)
        self.assertEqual(tot["calls"], 2700)
        self.assertLess(tot["high_usd"], C.CAP)
        self.assertLess(tot["central_usd"], C.PAUSE)
        doc = json.loads(C.OUT_JSON.read_text())
        self.assertAlmostEqual(doc["total"]["high_usd"], tot["high_usd"], places=9)

    def test_prices_match_acquisition(self):
        self.assertEqual(C.PRICES, Q.PRICES)


class TestAcquire(unittest.TestCase):
    def setUp(self):
        self.probes, self.sha = Q.load_probes()

    def test_specs_and_order(self):
        specs = Q.build_specs(self.probes)
        self.assertEqual(len(specs), 2700)
        orders = {}
        for s in specs:
            orders.setdefault((s["model"]["model_id"], s["run"]), []).append(s["probe"]["probe_id"])
        for run in Q.RUNS:
            o = [orders[(m["model_id"], run)] for m in Q.PANEL]
            self.assertTrue(all(x == o[0] for x in o))          # same order for every model
        first = [pid[:2] for pid in orders[(Q.PANEL[0]["model_id"], 1)][:75]]
        self.assertEqual(set(first), {"W0", "W1", "W2"})          # arms interleaved
        self.assertNotEqual(orders[(Q.PANEL[0]["model_id"], 1)], orders[(Q.PANEL[0]["model_id"], 2)])

    def test_prereg_guard_refuses(self):
        with self.assertRaises(SystemExit):
            Q.prereg_guard(ls_remote="")
        with tempfile.TemporaryDirectory() as d, mock.patch.object(Q, "ANCHOR_PATH", Path(d) / "none.json"):
            with self.assertRaises(SystemExit):
                Q.prereg_guard(ls_remote="abc123\trefs/tags/v1.26-prereg-r1\n")

    def test_collect_refuses_now(self):
        with NoNetwork(), mock.patch.object(Q, "prereg_guard", side_effect=SystemExit("no tag")):
            with self.assertRaises(SystemExit):
                Q.collect()

    def test_guard_pause_cap_window(self):
        t = Q.WINDOWS[0][0] + timedelta(hours=1)
        g = Q.Guard(spent=80.0, clock=lambda: t)
        with self.assertRaises(Q.GuardStop):
            g.reserve("gpt-6-astra")
        g = Q.Guard(spent=99.5, approved=True, clock=lambda: t)
        with self.assertRaises(Q.GuardStop):
            g.reserve("gpt-6-astra")
        for outside in (datetime(2026, 12, 3, 23, 59, 59, tzinfo=UTC), datetime(2026, 12, 11, 6, 0, tzinfo=UTC)):
            g = Q.Guard(clock=lambda: outside)
            with self.assertRaises(Q.GuardStop):
                g.reserve("gpt-6-astra")
        for inside in (datetime(2026, 12, 4, 0, 0, tzinfo=UTC), datetime(2026, 12, 11, 5, 59, 59, tzinfo=UTC)):
            Q.Guard(clock=lambda: inside).reserve("gpt-6-astra")     # r1 window: Fri Dec 4 00:00 to Fri Dec 11 05:59:59
        g = Q.Guard(clock=lambda: t)
        w = g.reserve("gemini-4-argon")
        self.assertAlmostEqual(w, (200 * 4 + 16384 * 20) / 1e6)

    def test_other_collection_guard(self):
        with self.assertRaises(SystemExit):
            Q.other_collection_guard([(999999, "python acquire_v0_45.py --collect")])
        Q.other_collection_guard([(999999, "python acquire_v0_45.py --dry-run")])

    def test_option_b_guard(self):
        with tempfile.TemporaryDirectory() as d:
            rec = Path(d) / "ob.json"
            raw = Path(d) / "raw.jsonl"
            raw.write_text(json.dumps({"finished_utc": "2026-12-07T10:00:00+00:00"}) + "\n")
            with mock.patch.object(Q, "OPTION_B_RECORD", rec):
                with self.assertRaises(SystemExit):
                    Q.option_b_guard(datetime(2026, 12, 8, tzinfo=UTC))
                rec.write_text(json.dumps({"raw_path": str(raw), "raw_sha256": Q._sha256(raw),
                                           "last_call_utc": "2026-12-07T09:00:00+00:00"}))
                with self.assertRaises(SystemExit):                     # a call after the recorded last call
                    Q.option_b_guard(datetime(2026, 12, 8, tzinfo=UTC))
                rec.write_text(json.dumps({"raw_path": str(raw), "raw_sha256": Q._sha256(raw),
                                           "last_call_utc": "2026-12-07T10:00:00+00:00"}))
                Q.option_b_guard(datetime(2026, 12, 8, tzinfo=UTC))

    def test_availability_guard(self):
        now = datetime(2026, 12, 8, 6, tzinfo=UTC)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "av.json"
            ok = {"models": {m["model_id"]: {"available": True, "read_utc": (now - timedelta(hours=5)).isoformat()}
                             for m in Q.PANEL}}
            p.write_text(json.dumps(ok))
            Q.availability_guard(now, p)
            ok["models"]["gpt-6.2-astra"]["read_utc"] = (now - timedelta(hours=60)).isoformat()
            p.write_text(json.dumps(ok))
            with self.assertRaises(SystemExit):
                Q.availability_guard(now, p)

    def test_dry_run_no_network_and_resume(self):
        with tempfile.TemporaryDirectory() as d, NoNetwork():
            doc = Q.dry_run(Path(d) / "dr.json")
        self.assertEqual(doc["records_written"], 2700)
        self.assertEqual(doc["per_arm"], {"W0": 900, "W1": 900, "W2": 900})
        self.assertLess(doc["worst_case"]["spent_usd"], Q.CAP_USD)
        specs = Q.build_specs(self.probes)
        t = Q.WINDOWS[0][0]
        g = Q.Guard(clock=lambda: t)
        send = Q.make_sender(Q.fake_dispatch(), Q.simple_retry, lambda a, b: a == b, g, {}, sleep=lambda s: None)
        done = {s["call_id"] for s in specs[:2000]}
        recs, _ = Q.run_collection(specs, send, self.sha, done=done)
        self.assertEqual(len(recs), 700)

    def test_imports_paper_a_call_functions(self):
        A12 = Q.load_a12()
        self.assertEqual(sorted(A12.CURRENT_DISPATCH), ["anthropic", "google", "openai"])
        self.assertEqual(A12.SETTINGS["max_output_tokens"], 16384)


class TestScore(unittest.TestCase):
    def t(self, rho, p=0.001, below=False):
        return {"rho_w": rho, "p_perm": p, "below_n_floor": below}

    def test_retest_bands(self):
        self.assertEqual(S.verdict_retest(self.t(0.50)), "CONFIRMED")
        self.assertEqual(S.verdict_retest(self.t(0.4999)), "MARGINAL")
        self.assertEqual(S.verdict_retest(self.t(0.2999)), "FALSIFIED")
        self.assertEqual(S.verdict_retest(self.t(0.6, p=0.05)), "FALSIFIED")
        self.assertEqual(S.verdict_retest(self.t(0.6, below=True)), "UNDETERMINED")

    def test_wording_bands(self):
        T = self.t(0.60)
        self.assertEqual(S.verdict_wording(self.t(0.50), T), "CONFIRMED")     # delta 0.10
        self.assertEqual(S.verdict_wording(self.t(0.70), T), "CONFIRMED")     # negative delta
        self.assertEqual(S.verdict_wording(self.t(0.45), T), "MARGINAL")
        self.assertEqual(S.verdict_wording(self.t(0.35), T), "FALSIFIED")     # delta 0.25
        self.assertEqual(S.verdict_wording(self.t(0.55, p=0.06), T), "FALSIFIED")
        self.assertEqual(S.verdict_wording(self.t(0.55), self.t(0.29)), "UNDETERMINED")
        self.assertEqual(S.verdict_wording(self.t(0.55, below=True), T), "UNDETERMINED")

    def test_overall(self):
        self.assertEqual(S.verdict_overall("CONFIRMED", "CONFIRMED"), "CONFIRMED")
        self.assertEqual(S.verdict_overall("CONFIRMED", "MARGINAL"), "MARGINAL")
        self.assertEqual(S.verdict_overall("UNDETERMINED", "MARGINAL"), "UNDETERMINED")
        self.assertEqual(S.verdict_overall("UNDETERMINED", "FALSIFIED"), "FALSIFIED")

    def test_parity_gates(self):
        self.assertTrue(S.parity_w_p0()["pass"])
        g = S.parity_w_p1()
        self.assertTrue(g["pass"])
        self.assertEqual(g["rated"], 51)

    def test_exactly_once_and_lock(self):
        with tempfile.TemporaryDirectory() as d:
            once = Path(d) / "SCORED_ONCE_v1_26.json"
            with mock.patch.object(S, "SCORED_ONCE_PATH", once), mock.patch.object(S, "VERDICTS_PATH", Path(d) / "v.json"):
                S.exactly_once_guard()
                once.write_text("{}")
                with self.assertRaises(S.Refused):
                    S.exactly_once_guard()
        with mock.patch.object(S, "_git", return_value=""):
            with self.assertRaises(S.Refused):
                S.prereg_tag_guard()
            with self.assertRaises(S.Refused):
                S.run_real()

    def test_analyse_synthetic_world(self):
        ans, brands, design = S.paper_a_inputs()
        P.SHARPNESS = 4.0
        L = P.latent(ans, brands, design["ceps"])
        pa, arms = P.world(L, np.random.default_rng(1), 0.3, 0.0, 0.0, False)
        d = S.analyse(arms, pa, brands, design["ceps"], arm_ctl={}, n_perm=99, n_boot=0)
        for k in ("H33_Retest", "H33_W1", "H33_W2", "H33_Sep_W1", "H33_Sep_W2", "H33_NF_W1", "H33_NF_W2", "overall"):
            self.assertIn(d["verdicts"][k], {"CONFIRMED", "MARGINAL", "FALSIFIED", "UNDETERMINED"})
        self.assertIn("W0", d["MC_Situation"])
        # identical arms: rho_k = 1, so wording CONFIRMED whenever the benchmark is usable
        same = {a: arms["W0"] for a in S.ARMS}
        d2 = S.analyse(same, pa, brands, design["ceps"], n_perm=99, n_boot=0, with_mc=False)
        self.assertAlmostEqual(d2["tests"]["H33_W1"]["rho_w"], 1.0)

    def test_index_arm_rejects_duplicates(self):
        rows = [{"arm": "W1", "substrate": "v0.19", "model": "m", "paper_a_probe_id": "HP-WHY-A", "run": 1, "brands": []}] * 2
        with self.assertRaises(ValueError):
            S.index_arm(rows, {"v0.19": ["HP-WHY-A"]}, "W1")


class TestSimulation(unittest.TestCase):
    def test_truncation_and_determinism(self):
        ans, brands, design = S.paper_a_inputs()
        P.SHARPNESS = 2.5
        L = P.latent(ans, brands, design["ceps"])
        a1 = P.world(L, np.random.default_rng(5), 0.5, 0.5, 0.5, True)
        a2 = P.world(L, np.random.default_rng(5), 0.5, 0.5, 0.5, True)
        self.assertEqual(a1[1]["W1"], a2[1]["W1"])
        self.assertLessEqual(max(len(v) for v in a1[1]["W1"].values()), 5)
        self.assertGreater(max(len(v) for v in a1[1]["W0"].values()), 5)


if __name__ == "__main__":
    unittest.main()

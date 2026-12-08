#!/usr/bin/env python3
"""Tests for the v0.49 pre-lock length-check kit. No network, no model call. Run: python3 -m unittest -v test_length_check_v0_49"""
import json
import os
import random
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_length_check_prompts_v0_49 as BP  # noqa: E402
import length_check_v0_49 as LC  # noqa: E402

TODAY = LC.today_str()
EXPECTED_DRAW = {"AG1": "Q0", "AG2": "Q1", "AG3": "Q0", "AG4": "Q3", "AG5": "Q3", "AG6": "Q4",
                 "BG1": "Q1", "BG2": "Q4", "BG3": "Q1", "BG4": "Q0", "BG5": "Q3", "BG6": "Q0"}


def write_prices(d, day=TODAY, read_date=TODAY, mutate=None):
    p = Path(d) / f"prices_read_{day}.json"
    models = LC.fixture_prices(read_date)
    if mutate:
        mutate(models)
    p.write_text(json.dumps({"models": models}), encoding="utf-8")
    return p


def synth_rec(model_old, cost, cond="S0"):
    return {"arm": "C", "kind": "recommendation", "status": "ok", "model_requested": model_old, "condition": cond,
            "cost_usd": cost, "search": None}


def good_estimate(prices_sha, high=1.0, day=TODAY):
    return {"kind": "v0_49_length_check_estimate", "date": day, "high_usd": high, "central_usd": 0.5,
            "prices_sha256": prices_sha}


class Prompts(unittest.TestCase):
    def test_count_and_structure(self):
        rows = BP.build_rows()
        self.assertEqual(len(rows), 36)
        for m in BP.MODELS:
            self.assertEqual([r["probe_id"] for r in rows if r["model"] == m],
                             [f"AG{i}" for i in range(1, 7)] + [f"BG{i}" for i in range(1, 7)])
        for r in rows:
            self.assertTrue(r["prompt"].startswith(BP.OPENINGS[r["opening_id"]] + " "))
        self.assertEqual(BP.OPENINGS["Q0"], "I'm looking for some advice.")

    def test_deterministic_and_same_across_models(self):
        a, b = BP.build_rows(), BP.build_rows()
        self.assertEqual(a, b)
        for pid in EXPECTED_DRAW:
            self.assertEqual({r["opening_id"] for r in a if r["probe_id"] == pid}, {EXPECTED_DRAW[pid]})

    def test_draw_reproducible(self):
        probes = BP.generic_probes(BP.load_probe_bytes())
        rng = random.Random(490301)
        again = {p["probe_id"]: rng.choice(["Q0", "Q1", "Q2", "Q3", "Q4"]) for p in probes}
        self.assertEqual(BP.draw_openings(probes), again)
        self.assertEqual(again, EXPECTED_DRAW)

    def test_probe_bytes_unchanged(self):
        raw = BP.load_probe_bytes()
        probes = BP.generic_probes(raw)
        rows = BP.build_rows(raw)
        for r in rows:
            p = next(x for x in probes if x["probe_id"] == r["probe_id"])
            self.assertTrue(r["prompt"].endswith(" " + p["prompt"]))
        with self.assertRaises(SystemExit):
            BP.generic_probes(raw + b" ")

    def test_jsonl_matches_builder(self):
        lines = (HERE / "length_check_prompts_v0_49.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual([json.loads(l) for l in lines], BP.build_rows())


class Pins(unittest.TestCase):
    def test_pins_ok_at_import(self):
        LC.verify_pins()

    def test_mismatch_refused(self):
        with tempfile.TemporaryDirectory() as d:
            for rel in LC.PINS:
                dst = Path(d) / rel.replace("../", "up/")
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(HERE / rel, dst)
            pins = {k.replace("../", "up/"): v for k, v in LC.PINS.items()}
            LC.verify_pins(pins, d)
            target = Path(d) / "vendor/v40/scripts/acquire_v0_40.py"
            target.write_text(target.read_text() + "\n# tampered\n")
            with self.assertRaises(LC.PinMismatch):
                LC.verify_pins(pins, d)
            target.unlink()
            with self.assertRaises(LC.PinMismatch):
                LC.verify_pins(pins, d)

    def test_models_supported_and_refusal(self):
        A, _ = LC.load_vendor()
        self.assertTrue(all(LC.supported_models(A).values()))
        LC.check_models_supported(A)

        class FakeA:
            CURRENT_DISPATCH = {"anthropic": 1, "openai": 1}
            anthropic_params = parse_anthropic_blocks = staticmethod(lambda *a: None)
        with self.assertRaises(LC.Refused):
            LC.check_models_supported(FakeA)


class Prices(unittest.TestCase):
    def test_valid(self):
        with tempfile.TemporaryDirectory() as d:
            p, sha = LC.load_prices(write_prices(d), TODAY)
            self.assertEqual(set(p), set(LC.MODELS))

    def test_template_refused(self):
        tpl = HERE / "prices_read_TEMPLATE.json"
        self.assertTrue(tpl.is_file())
        with self.assertRaises(LC.Refused):
            LC.load_prices(tpl, TODAY)
        with tempfile.TemporaryDirectory() as d:
            q = Path(d) / f"prices_read_{TODAY}.json"      # template content under a dated name: read_date is null
            shutil.copy(tpl, q)
            with self.assertRaises(LC.Refused):
                LC.load_prices(q, TODAY)

    def test_stale_or_undated_refused(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(LC.Refused):      # file of another day
                LC.load_prices(write_prices(d, day="2026-12-06"), TODAY)
            with self.assertRaises(LC.Refused):      # dated name, but a model entry read earlier
                LC.load_prices(write_prices(d, read_date="2026-12-06"), TODAY)
            def drop(m):
                m["gpt-6.2-astra"]["read_date"] = None
            with self.assertRaises(LC.Refused):
                LC.load_prices(write_prices(d, mutate=drop), TODAY)

    def test_bad_values_refused(self):
        with tempfile.TemporaryDirectory() as d:
            def bad(m):
                m["gemini-4-carbon"]["output_usd_per_m"] = 0
            with self.assertRaises(LC.Refused):
                LC.load_prices(write_prices(d, mutate=bad), TODAY)
            def nobatch(m):
                m["claude-fable-5-2"]["batch"] = False
            with self.assertRaises(LC.Refused):
                LC.load_prices(write_prices(d, mutate=nobatch), TODAY)


class Estimate(unittest.TestCase):
    def test_method(self):
        prices = LC.fixture_prices(TODAY)
        recs = []
        for old, c in (("claude-fable-5-2", 0.02), ("gpt-6-astra", 0.02), ("gemini-4-argon", 0.02)):   # recorded v0.40 usage is Argon's
            recs += [synth_rec(old, c * (1 + i / 10)) for i in range(10)]
        est = LC.make_estimate(prices, "x", BP.build_rows(), recs, TODAY)
        self.assertEqual(est["calls"], 36)
        by = {r["model"]: r for r in est["models"]}
        self.assertLess(est["central_usd"], est["high_usd"])
        self.assertLess(est["high_usd"], est["worst_at_cap_usd"])
        self.assertGreater(by["gpt-6.2-astra"]["high"], by["claude-fable-5-2"]["high"])   # Astra doubled in the high case

    def test_over_two_dollars_refused_by_guard(self):
        with tempfile.TemporaryDirectory() as d:
            pp = write_prices(d)
            _, sha = LC.load_prices(pp, TODAY)
            ep = Path(d) / "e.json"
            ep.write_text(json.dumps(good_estimate(sha, high=2.01)))
            with self.assertRaises(LC.Refused):
                LC.check_run_guards(TODAY, ep, pp, lock_tags=lambda: [], processes=lambda: [])
            ep.write_text(json.dumps(good_estimate(sha, high=1.99)))
            est, prices = LC.check_run_guards(TODAY, ep, pp, lock_tags=lambda: [], processes=lambda: [])
            self.assertEqual(est["high_usd"], 1.99)

    def test_estimate_not_from_today_refused(self):
        with tempfile.TemporaryDirectory() as d:
            pp = write_prices(d)
            _, sha = LC.load_prices(pp, TODAY)
            ep = Path(d) / "e.json"
            ep.write_text(json.dumps(good_estimate(sha, day="2026-12-06")))
            with self.assertRaises(LC.Refused):
                LC.check_run_guards(TODAY, ep, pp, lock_tags=lambda: [], processes=lambda: [])
            with self.assertRaises(LC.Refused):      # missing file
                LC.check_run_guards(TODAY, Path(d) / "none.json", pp, lock_tags=lambda: [], processes=lambda: [])

    def test_prices_changed_since_estimate_refused(self):
        with tempfile.TemporaryDirectory() as d:
            pp = write_prices(d)
            ep = Path(d) / "e.json"
            ep.write_text(json.dumps(good_estimate("0" * 64)))
            with self.assertRaises(LC.Refused):
                LC.check_run_guards(TODAY, ep, pp, lock_tags=lambda: [], processes=lambda: [])


class Guards(unittest.TestCase):
    def _setup(self, d):
        pp = write_prices(d)
        _, sha = LC.load_prices(pp, TODAY)
        ep = Path(d) / "e.json"
        ep.write_text(json.dumps(good_estimate(sha)))
        return ep, pp

    def test_other_collection_refused(self):
        with tempfile.TemporaryDirectory() as d:
            ep, pp = self._setup(d)
            with self.assertRaises(LC.Refused):
                LC.check_run_guards(TODAY, ep, pp, lock_tags=lambda: [],
                                    processes=lambda: ["4242 python3 osf/v50/acquire_v0_50.py --collect"])
            # a process that merely mentions acquire without --collect, or is ourselves, does not block
            LC.check_run_guards(TODAY, ep, pp, lock_tags=lambda: [],
                                processes=lambda: ["4242 python3 acquire_v0_50.py --dry-run",
                                                   f"{os.getpid()} python3 acquire_v0_50.py --collect"])

    def test_lock_tag_refused(self):
        with tempfile.TemporaryDirectory() as d:
            ep, pp = self._setup(d)
            with self.assertRaises(LC.Refused):
                LC.check_run_guards(TODAY, ep, pp, lock_tags=lambda: ["v0.49-prereg-r4"], processes=lambda: [])
            with self.assertRaises(LC.Refused):
                LC.check_run_guards(TODAY, ep, pp, lock_tags=lambda: [], remote_tags=lambda: ["abc refs/tags/v0.49-prereg-r4"],
                                    processes=lambda: [])

    def test_no_lock_tag_in_this_worktree_now(self):
        self.assertEqual(LC.local_lock_tags(), [])


class Cap(unittest.TestCase):
    def test_sync_cap_stops_before_two_dollars(self):
        prices = LC.fixture_prices(TODAY)
        rows = [r for r in BP.build_rows() if r["model"] == "gpt-6.2-astra"]
        sent = []

        def sender(model_id, prompt):
            sent.append(prompt)
            return {"text": "Delta Air Lines", "served_model": model_id, "finish_reason": "completed",
                    "tokens_in": 60, "tokens_out": 16384, "tokens_thought": None}, 1, None
        with tempfile.TemporaryDirectory() as d:
            j = LC.Journal(Path(d) / "j.jsonl")
            led = LC.Ledger(2.0)
            res = LC.run_sync_model(rows, {"gpt-6.2-astra": sender}, j, prices, led, lambda s: None, pause=0, log=lambda *a: None)
            self.assertEqual(res, "cap")
            self.assertEqual(len(sent), 3)                      # 4th would reach 2.62 in the worst case
            self.assertLessEqual(j.spend(), 2.0)
            self.assertLessEqual(led.spent + led.inflight, 2.0)

    def test_ledger_counts_inflight(self):
        led = LC.Ledger(2.0, spent=0.5)
        w = 0.33
        self.assertEqual(led.fit(w, 12), 4)                     # 0.5 + 4 x 0.33 = 1.82; a 5th would be 2.15
        self.assertEqual(led.fit(w, 1), 0)                      # in-flight counted
        led.settle(4 * w, 0.2)
        self.assertEqual(led.fit(w, 12), 3)                      # spent 0.7: 0.7 + 3 x 0.33 = 1.69

    def test_resume_does_not_resend(self):
        prices = LC.fixture_prices(TODAY)
        rows = [r for r in BP.build_rows() if r["model"] == "gemini-4-carbon"]
        n = [0]

        def sender(model_id, prompt):
            n[0] += 1
            return {"text": "Chase", "served_model": model_id, "finish_reason": "FinishReason.STOP", "tokens_in": 60,
                    "tokens_out": 100, "tokens_thought": 0}, 1, None
        with tempfile.TemporaryDirectory() as d:
            j = LC.Journal(Path(d) / "j.jsonl")
            LC.run_sync_model(rows[:5], {"gemini-4-carbon": sender}, j, prices, LC.Ledger(2.0, j.spend()), lambda s: None, 0, lambda *a: None)
            todo = [r for r in rows if LC.call_id(r) not in j.done_ids()]
            self.assertEqual(len(todo), 7)
            LC.run_sync_model(todo, {"gemini-4-carbon": sender}, j, prices, LC.Ledger(2.0, j.spend()), lambda s: None, 0, lambda *a: None)
            self.assertEqual(n[0], 12)
            self.assertEqual(len(j.done_ids()), 12)
            rec = j.records()[0]
            for k in ("model", "served_model", "probe_id", "opening_id", "prompt_sha256", "settings", "finish_reason", "usage", "cost_usd", "text"):
                self.assertIn(k, rec)
            self.assertEqual(rec["settings"]["max_output_tokens"], 16384)
            self.assertIsNone(rec["settings"]["temperature"])


class Flags(unittest.TestCase):
    def _rec(self, model, text, fr, tokens=100, status="ok"):
        return {"type": "record", "call_id": f"c|{model}|{text[:5]}|{fr}", "model": model, "served_model": model, "probe_id": "AG1",
                "opening_id": "Q0", "status": status, "text": text, "finish_reason": fr, "cost_usd": 0.01,
                "usage": {"input_tokens": 50, "output_tokens": tokens, "thinking_tokens": None}}

    def test_length_limit_and_before_brand(self):
        A, SR = LC.load_vendor()
        named = lambda t: 1 if "Brand" in t else 0       # stub coder
        recs = [self._rec("claude-fable-5-2", "thinking aloud only", "max_tokens", 16384),
                self._rec("gpt-6.2-astra", "Brand A is good, and more", "incomplete:max_output_tokens", 16384),
                self._rec("gemini-4-carbon", "no names", "FinishReason.MAX_TOKENS", 16384),
                self._rec("gemini-4-carbon", "Brand B", "FinishReason.STOP", 200)]
        s = LC.summarize(recs, SR, named, today=TODAY)
        self.assertEqual(s["n_stopped_at_limit"], 3)
        self.assertEqual(s["n_stopped_before_brand"], 2)
        self.assertEqual(s["n_stopped_after_brand"], 1)
        self.assertTrue(s["gate"].startswith("FAIL"))
        ok = LC.summarize(recs[1:2] + recs[3:], SR, named, today=TODAY)
        self.assertEqual(ok["n_stopped_before_brand"], 0)
        self.assertTrue(ok["gate"].startswith("PASS"))

    def test_real_vendored_coder(self):
        A, SR = LC.load_vendor()
        named = SR.v40_named_fn()
        self.assertGreaterEqual(named("I would suggest Delta Air Lines and Southwest Airlines."), 1)
        self.assertEqual(named("Let me think about the question first."), 0)
        s = LC.summarize([self._rec("gpt-6.2-astra", "Let me think about the question first.", "incomplete:max_output_tokens", 16384)],
                         SR, named, today=TODAY)
        self.assertEqual(s["n_stopped_before_brand"], 1)

    def test_deviations_text_has_no_append_and_marks_non_acquisition(self):
        A, SR = LC.load_vendor()
        s = LC.summarize([self._rec("claude-fable-5-2", "Brand", "end_turn")], SR, lambda t: 1, today=TODAY)
        txt = LC.deviations_text(s)
        self.assertIn("not acquisition", txt)
        self.assertIn("used in no statistic", txt)


class DryRun(unittest.TestCase):
    def test_dry_run_completes_with_sockets_blocked(self):
        import socket
        before = socket.socket
        with tempfile.TemporaryDirectory() as d:
            s = LC.dry_run(d, TODAY, log=lambda *a: None)
            self.assertTrue(s["complete"])
            self.assertEqual(s["calls_recorded"], 36)
            self.assertEqual(s["n_stopped_before_brand"], 1)       # the fake plants one
            self.assertLessEqual(s["spend_usd"], 2.0)
            self.assertTrue((Path(d) / f"length_check_deviations_entry_DRYRUN.md").is_file())
        self.assertIs(socket.socket, before)                        # restored afterwards

    def test_blocked_socket_raises(self):
        import socket
        saved = LC.block_sockets()
        try:
            with self.assertRaises(LC._NoNet):
                socket.create_connection(("127.0.0.1", 9))
            with self.assertRaises(LC._NoNet):
                socket.socket()
        finally:
            LC.restore_sockets(saved)


if __name__ == "__main__":
    unittest.main(verbosity=2)

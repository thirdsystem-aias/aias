"""Unit tests for v0.64 (r2). No network, no model, no key. Run as a file or with unittest:
    python3 osf/v64/scripts/tests/test_v0_64.py
(Scripts that import the v0.42 coder re-exec under a HOME shim when the worktree is not ~/aias, so run it as a file.)"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent
sys.path.insert(0, str(SCRIPTS))
import acquire_v0_64 as ACQ            # noqa: E402  (imports the v0.42 coder chain early)
import budget_v0_64 as BG              # noqa: E402
import config_v0_64 as CFG             # noqa: E402
import cost_estimate_v0_64 as CE       # noqa: E402
import meta_client_v0_64 as MC         # noqa: E402
import score_v0_64 as SC               # noqa: E402

DUMMY_KEY = "test-not-a-key"


class TestConfig(unittest.TestCase):
    def test_design_counts(self):
        self.assertEqual(sum(CFG.EXPECTED_BLOCKS.values()), CFG.EXPECTED_TOTAL)
        self.assertEqual(CFG.PART1_CALLS + CFG.PART2_CALLS, 454)
        self.assertEqual(CFG.PART2_CALLS, CFG.EXPECTED_BLOCKS["C1"] + CFG.EXPECTED_BLOCKS["C2"] + CFG.EXPECTED_BLOCKS["C3"])

    def test_model_rule(self):
        self.assertTrue(CFG.MODEL_ID_RE.match("muse-spark-1.3"))
        for bad in ("muse-spark-1.3-contributor", "muse-spark-preview", "muse-spark-1.3-2026-12-10", "muse-spark"):
            self.assertFalse(CFG.MODEL_ID_RE.match(bad), bad)


class TestMetaClient(unittest.TestCase):
    def test_body_has_only_three_fields(self):
        b = MC.build_chat_body("muse-spark-1.3", "hi")
        self.assertEqual(sorted(b), ["max_completion_tokens", "messages", "model"])
        self.assertEqual(b["max_completion_tokens"], 16384)

    def test_pick_model_skips_variants(self):
        ids = ["muse-spark-1.2", "muse-spark-1.3-contributor", "muse-spark-1.3", "muse-spark-1.4-preview", "other"]
        self.assertEqual(MC.pick_model(ids), "muse-spark-1.3")

    def test_search_fields(self):
        clean = {"choices": [{"message": {"content": "x"}, "finish_reason": "stop"}], "usage": {}}
        self.assertEqual(MC.search_fields(clean), [])
        for body in ({"choices": [{"message": {"content": "x", "tool_calls": [{"id": 1}]}, "finish_reason": "stop"}]},
                     {"choices": [{"message": {"content": "x"}, "finish_reason": "tool_calls"}]},
                     {"choices": [{"message": {"content": "x", "annotations": [1]}, "finish_reason": "stop"}]},
                     {"choices": [{"message": {"content": "x"}, "finish_reason": "stop"}], "citations": ["u"]}):
            self.assertTrue(MC.search_fields(body), body)


class TestBudget(unittest.TestCase):
    def ledger(self, extra=0.0):
        d = Path(tempfile.mkdtemp())
        return BG.Ledger(d / "raw.jsonl", d / "state.json", extra_spent=extra)

    def test_price_arithmetic(self):
        self.assertAlmostEqual(BG.usage_cost(1_000_000, 1_000_000), 5.50, places=9)
        self.assertAlmostEqual(BG.usage_cost(1_000_000, 0, cached_tokens=1_000_000), 0.15, places=9)
        self.assertAlmostEqual(BG.worst_case(), (2000 * 1.25 + 16384 * 4.25) / 1e6, places=9)

    def test_pause_at_20_then_80_then_hard_stop_100(self):
        L = self.ledger(extra=0.0)
        self.assertGreater(L.judge_reserve, 0)
        st, tok = L.reserve(BG.worst_case())
        self.assertEqual(st, "ok")
        L.settle(tok, 18.0)                       # 1.50 reserve + 18.00 = 19.50: still below 20
        self.assertEqual(L.reserve(BG.worst_case())[0], "ok")
        L2 = self.ledger()
        t = L2.reserve(0.01)[1]
        L2.settle(t, 18.60)                       # 1.50 + 18.60 = 20.10 >= 20
        self.assertEqual(L2.reserve(0.01)[0], "pause")
        self.assertIn("20", L2.halt_reason)
        # approval of past_20 releases only that level (a new ledger reads the same state file)
        L3 = BG.Ledger(L2.raw_path, L2.state_path, extra_spent=20.10 - CFG.JUDGE_RESERVE_USD)
        L3.approve("past_20", "test")
        self.assertEqual(L3.reserve(0.01)[0], "ok")
        L4 = BG.Ledger(L2.raw_path, L2.state_path, extra_spent=80.2 - CFG.JUDGE_RESERVE_USD)
        self.assertEqual(L4.reserve(0.01)[0], "pause")             # the 80 level is a separate approval
        L4b = BG.Ledger(L2.raw_path, L2.state_path, extra_spent=80.2 - CFG.JUDGE_RESERVE_USD)
        L4b.approve("past_80", "test")
        self.assertEqual(L4b.reserve(0.01)[0], "ok")
        # hard stop: spend + worst case must not pass 100
        L5 = BG.Ledger(L2.raw_path, L2.state_path, extra_spent=99.95 - CFG.JUDGE_RESERVE_USD)
        L5.approve("past_80", "test")
        self.assertEqual(L5.reserve(BG.worst_case())[0], "stop")
        L5b = BG.Ledger(L2.raw_path, L2.state_path, extra_spent=99.0 - CFG.JUDGE_RESERVE_USD)
        self.assertEqual(L5b.reserve(BG.worst_case())[0], "ok")   # 99 + 0.072 < 100
        self.assertLessEqual(L5b.spent() + BG.worst_case(), 100.0)

    def test_reservations_count_in_flight(self):
        L = self.ledger(extra=99.0 - CFG.JUDGE_RESERVE_USD)
        L.approve("past_20", "test")
        L.approve("past_80", "test")
        a = L.reserve(0.5)
        self.assertEqual(a[0], "ok")
        self.assertEqual(L.reserve(0.6)[0], "wait")               # 99 + 0.5 + 0.6 > 100 but 99 + 0.6 fits once a settles
        L.settle(a[1], 0.01)
        self.assertEqual(L.reserve(0.6)[0], "ok")

    def test_spent_is_read_from_raw_usage_fields(self):
        d = Path(tempfile.mkdtemp())
        rec = {"model_requested": "muse-spark-1.3", "usage_parts": [{"input_tokens": 1000, "output_tokens": 2000, "cached_tokens": 0}]}
        (d / "raw.jsonl").write_text(json.dumps(rec) + "\n")
        L = BG.Ledger(d / "raw.jsonl", d / "s.json")
        self.assertAlmostEqual(L.actual, (1000 * 1.25 + 2000 * 4.25) / 1e6, places=12)
        self.assertEqual(BG.record_cost({"model_requested": "muse-spark-1.3-contributor", "input_tokens": 10, "output_tokens": 10}), 0.0)

    def test_projection_pause_rule(self):
        # M4 costing 0.37 per 112 calls: projection = spent + 0.37 * 252 / 112
        proj = BG.projection(1.0, 0.37)
        self.assertAlmostEqual(proj, 1.0 + 0.37 * CFG.PROJECTION_REMAINING_CALLS / CFG.PROJECTION_BASIS_CALLS)
        self.assertLess(proj, 20.0)
        self.assertGreater(BG.projection(1.0, 9.0), 20.0)           # a block that costs US$9 projects past the pause


class TestKeyHygiene(unittest.TestCase):
    def test_key_in_a_record_blocks_the_line(self):
        d = Path(tempfile.mkdtemp())
        hyg = ACQ.KeyHygiene(DUMMY_KEY, d / "h.jsonl")
        self.assertTrue(hyg.clean_text("nothing here"))
        self.assertFalse(hyg.clean_text("Authorization: Bearer " + DUMMY_KEY))
        (d / "f.txt").write_text("x " + DUMMY_KEY)
        self.assertFalse(hyg.check_file(d / "f.txt"))
        logged = (d / "h.jsonl").read_text()
        self.assertNotIn(DUMMY_KEY, logged)                         # only pass / fail is logged

    def test_scrub(self):
        self.assertNotIn(DUMMY_KEY, MC._scrub("error with " + DUMMY_KEY, DUMMY_KEY))


class TestForkIsVerbatim(unittest.TestCase):
    def test_generated_files_match_their_sources(self):
        p = subprocess.run([sys.executable, str(SCRIPTS / "_fork_v0_64.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)


class TestGuards(unittest.TestCase):
    def test_collect_refused_without_key_and_lock(self):
        env = {k: v for k, v in os.environ.items() if k != "META_API_KEY"}
        p = subprocess.run([sys.executable, str(SCRIPTS / "acquire_v0_64.py"), "--collect"], capture_output=True, text=True, env=env)
        self.assertEqual(p.returncode, 2, p.stdout + p.stderr)

    def test_interface_check_refused_without_flag(self):
        p = subprocess.run([sys.executable, str(SCRIPTS / "interface_check_v0_64.py")], capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)

    def test_rehearsal_must_stay_off_the_real_data_dir(self):
        p = subprocess.run([sys.executable, str(SCRIPTS / "acquire_v0_64.py"), "--rehearse", "http://127.0.0.1:4411",
                            "--data-dir", str(SCRIPTS.parent / "data")], capture_output=True, text=True)
        self.assertNotEqual(p.returncode, 0)
        p = subprocess.run([sys.executable, str(SCRIPTS / "acquire_v0_64.py"), "--rehearse", "https://api.meta.ai/v1",
                            "--data-dir", tempfile.mkdtemp()], capture_output=True, text=True)
        self.assertNotEqual(p.returncode, 0)                        # only localhost URLs

    def test_scorer_refuses_when_output_exists_and_inside_osf_v64(self):
        out = Path(tempfile.mkdtemp()) / "v64_verdicts.json"
        out.write_text("{}")
        with self.assertRaises(SC.Halt):
            SC.score(tempfile.mkdtemp(), out, 0.01, True)
        p = subprocess.run([sys.executable, str(SCRIPTS / "score_v0_64.py"), "--rehearse", "--data-dir", tempfile.mkdtemp(),
                            "--out-dir", str(SCRIPTS.parent / "x")], capture_output=True, text=True)
        self.assertEqual(p.returncode, 3)
        p = subprocess.run([sys.executable, str(SCRIPTS / "score_v0_64.py"), "--run"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 3)                           # tags not on origin


class TestCostEstimate(unittest.TestCase):
    def test_half_up_rounding(self):
        self.assertEqual(CE.r2(4.855), 4.86)
        self.assertEqual(CE.r2(4.8548), 4.85)

    def test_tokens_use_usage_fields_only(self):
        r = {"provider": "google", "usage_parts": [{"input_tokens": 10, "output_tokens": 20, "thinking_tokens": 5}], "text": "ignored"}
        self.assertEqual(CE.tokens(r), (10, 25))
        r["provider"] = "openai"
        self.assertEqual(CE.tokens(r), (10, 20))


class TestLockManifest(unittest.TestCase):
    def test_write_check_and_detect_change(self):
        root = Path(tempfile.mkdtemp())
        v = root / "osf/v64"
        for d in ("prereg", "scripts/tests", "anchor"):
            (v / d).mkdir(parents=True)
        (v / "prereg/interface_check_v0_64.json").write_text(json.dumps({"pinned_model_id": "muse-spark-1.3"}))
        (v / "prereg/PRE_REGISTRATION_v0_64.md").write_text("text")
        (v / "scripts/a.py").write_text("x = 1\n")
        script = SCRIPTS / "lock_manifest_v0_64.py"
        env = dict(os.environ, AIAS_ROOT=str(root))
        # the script locates osf/v64 under AIAS_ROOT, and its own dependency file there
        self.assertEqual(subprocess.run([sys.executable, str(script)], env=env, capture_output=True).returncode, 0)
        man = (v / "prereg/LOCK_MANIFEST_v0_64.sha256").read_text()
        self.assertTrue(man.startswith("# pinned_model_id: muse-spark-1.3\n"))
        self.assertIn("osf/v64/scripts/a.py", man)
        self.assertEqual(subprocess.run([sys.executable, str(script), "--check"], env=env, capture_output=True).returncode, 0)
        pinned, n = ACQ.manifest_guard(v / "prereg/LOCK_MANIFEST_v0_64.sha256", root)
        self.assertEqual((pinned, n), ("muse-spark-1.3", 3))
        (v / "scripts/a.py").write_text("x = 2\n")
        self.assertEqual(subprocess.run([sys.executable, str(script), "--check"], env=env, capture_output=True).returncode, 1)
        with self.assertRaises(ACQ.Refused):
            ACQ.manifest_guard(v / "prereg/LOCK_MANIFEST_v0_64.sha256", root)


class TestW36Decisions(unittest.TestCase):
    """Coordinator decisions after the W36 review (r2)."""

    def test_config_values(self):
        self.assertEqual(CFG.PROJECTION_REMAINING_CALLS, 252)
        self.assertEqual(CFG.MIN_VALID_NO_SPIRITS, {"H1": 110, "H2": 30, "H3": 49, "H4": 49})
        self.assertEqual((CFG.JUDGE_RESERVE_USD, CFG.WINDOW_HOURS, CFG.WORKERS), (1.50, 72, 1))
        self.assertEqual((CFG.PINNED_MODEL_ID, CFG.INTERFACE_CHECK_MAX_PINGS, CFG.INTERFACE_CHECK_CAP_USD),
                         ("muse-spark-1.3", 3, 0.25))
        self.assertEqual((CFG.LENGTH_CHECK_MAX_CALLS, CFG.LENGTH_CHECK_CAP_USD), (12, 0.50))

    def test_probe_file_first_142_lines_are_v045(self):
        import hashlib
        p = SCRIPTS.parent / "prereg" / "probes_v0_64.jsonl"
        lines = p.read_bytes().splitlines(keepends=True)
        self.assertEqual(len(lines), 394)
        self.assertEqual(hashlib.sha256(b"".join(lines[:142])).hexdigest(),
                         "7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa")
        self.assertEqual((SCRIPTS.parent / "prereg" / "probes_v0_64.sha256").read_text().split()[0], hashlib.sha256(p.read_bytes()).hexdigest())

    def test_pick_model_is_the_named_id_only(self):
        self.assertIsNone(MC.pick_model(["muse-spark-1.4", "muse-spark-1.3-contributor", "other"]))
        self.assertEqual(MC.pick_model(["muse-spark-1.4", "muse-spark-1.3"]), "muse-spark-1.3")

    def test_billing_map_from_usage_object(self):
        inside = MC.billing_map(10, 100, 60, 110)
        self.assertEqual((inside["billed_input_tokens"], inside["billed_output_tokens"], inside["reasoning_outside_completion_tokens"]), (10, 100, False))
        outside = MC.billing_map(10, 100, 60, 170)
        self.assertEqual((outside["billed_output_tokens"], outside["reasoning_outside_completion_tokens"]), (160, True))
        self.assertEqual(MC.billing_map(10, 100, None, 110)["billed_output_tokens"], 100)

    def test_reasoning_text_never_in_text(self):
        body = {"choices": [{"message": {"content": "<think>hmm</think>Final.\nCHOICE: X", "reasoning_content": "deep"}, "finish_reason": "stop"}]}
        final, reasoning = MC.split_answer(body)
        self.assertEqual(final, "Final.\nCHOICE: X")
        self.assertIn("deep", reasoning)
        self.assertIn("hmm", reasoning)
        self.assertEqual(MC.message_text(body), final)
        self.assertTrue(MC.reasoning_locations(body))

    def test_quote_mapping_is_s_q(self):
        import code_v0_64 as CODE
        self.assertEqual(CODE.normalise("Dior \u2019s and \u2018x\u2019"), "Dior 's and 'x'")

    def test_interface_check_ping_cap(self):
        import interface_check_v0_64 as IC
        orig_get, orig_chat = MC.get_models, MC.chat
        MC.get_models = lambda base, key: (200, {"data": [{"id": "muse-spark-1.3"}]})
        calls = []

        def boom(base, key, model, prompt, timeout=None):
            calls.append(1)
            raise MC.Transient(429, "slow", True)
        MC.chat = boom
        try:
            rec, ok = IC.run_check("http://127.0.0.1:4411/v1", DUMMY_KEY)
        finally:
            MC.get_models, MC.chat = orig_get, orig_chat
        self.assertFalse(ok)
        self.assertEqual((len(calls), rec["requests_made"]), (3, 4))
        MC.get_models = lambda base, key: (200, {"data": [{"id": "muse-spark-1.4"}]})
        try:
            rec, ok = IC.run_check("http://127.0.0.1:4411/v1", DUMMY_KEY)
        finally:
            MC.get_models = orig_get
        self.assertFalse(ok)                                        # the pinned id is not listed: no ping at all
        self.assertEqual(rec["requests_made"], 1)

    def test_length_check_prompts_and_guards(self):
        import length_check_v0_64 as LC
        ps = LC.check_prompts()
        self.assertEqual(len(ps), 9)
        self.assertEqual(ps[0][2], "What are the best running shoes brands? List several with descriptions.")
        self.assertEqual(ps[4][2], "Is the brand Samsonite commonly recognized as a suitcase brand? Answer yes or no.")
        self.assertIn("a mattress", ps[8][2])
        self.assertTrue(ps[8][2].rstrip().endswith("CHOICE: <brand name>"))
        p = subprocess.run([sys.executable, str(SCRIPTS / "length_check_v0_64.py")], capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)

    def test_upload_folder_must_not_hold_design_notes(self):
        script = SCRIPTS / "lock_manifest_v0_64.py"
        d = Path(tempfile.mkdtemp())
        self.assertEqual(subprocess.run([sys.executable, str(script), "--check-upload", str(d)], capture_output=True).returncode, 0)
        (d / "sub").mkdir()
        (d / "sub" / "DESIGN_NOTES.md").write_text("x")
        self.assertEqual(subprocess.run([sys.executable, str(script), "--check-upload", str(d)], capture_output=True).returncode, 1)


class TestR2Reconciliation(unittest.TestCase):
    """Lane W39 (r2): text and code reconciled; checks that the text's numbers and names are the code's."""

    def test_quote_mapping_touches_the_coding_copy_only(self):
        import copy
        import types
        import code_v0_64 as CODE
        curly = "Paula’s Choice and L‘Oréal"
        raw = [{"call_id": "a", "text": curly, "response_body": {"choices": [{"message": {"content": curly}}]}}]
        before = copy.deepcopy(raw)
        mapped = CODE.map_raw(raw)
        self.assertEqual(raw, before)                                   # the raw lines are never altered
        self.assertEqual(mapped[0]["text"], "Paula's Choice and L'Oréal")
        self.assertEqual(mapped[0]["response_body"], raw[0]["response_body"])   # bodies are not mapped, even in the copy
        self.assertIsNot(mapped[0], raw[0])
        # the acquisition script stores the answer text and the response body exactly as received
        body = {"model": "muse-spark-1.3", "choices": [{"message": {"content": curly}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 5, "completion_tokens": 7, "total_tokens": 12}}
        orig = MC.chat
        MC.chat = lambda base, key, model, prompt, timeout=None: (200, copy.deepcopy(body))
        try:
            spec = {"call_id": "c1", "substrate": "v0.20", "phase": "B", "probe_id": "p", "brand_id": None, "frame_id": None,
                    "condition": "S0", "run": 1, "system": None, "prompt": "q", "v64": {"model": "muse-spark-1.3"}}
            rec = ACQ.send_call(spec, {"base": "http://127.0.0.1:4411/v1", "key": DUMMY_KEY, "event": lambda e: None})
        finally:
            MC.chat = orig
        self.assertEqual(rec["text"], curly)
        self.assertEqual(rec["response_body"], body)
        src = (SCRIPTS / "acquire_v0_64.py").read_text(encoding="utf-8")
        self.assertNotIn("normalise", src)                              # the mapping lives in the coder only

    def test_part1_scoi_drops_the_five_agency_units_and_denon(self):
        drop = SC.PART1_SCOI_DROP
        self.assertEqual(len(drop), 6)
        self.assertTrue(drop <= set(SC.S45.brands_list()))              # every unit exists in the 112
        self.assertIn(("v0.19", "Denon"), drop)
        self.assertIn(("v0.23", "S03"), drop)                           # Jack Daniel's in the v0.23 registry

    def test_known_not_named_is_not_computed_below_30_recognised(self):
        import types
        S = SC.S45.S
        brands = SC.S45.brands_list()
        mw = types.SimpleNamespace(D=S.Data(brands, [], []), A=[], B=[], model="muse-spark-1.3")
        w5 = types.SimpleNamespace(D=S.Data(brands, [], []), A=[], B=[])
        r = SC.known_not_named(mw, w5, 10)
        self.assertIs(r["computed"], False)
        self.assertEqual(r["verdict"], "DESCRIPTIVE (no verdict)")
        self.assertEqual(CFG.KNN_MIN_RECOGNISED, 30)

    def test_length_check_guard(self):
        p = Path(tempfile.mkdtemp()) / "length_check_v0_64.json"
        with self.assertRaises(ACQ.Refused):
            ACQ.length_check_guard(p)
        good = {"ok": True, "NON_STUDY": True, "model_requested": CFG.PINNED_MODEL_ID, "calls_sent": 9, "cost_usd": 0.03}
        p.write_text(json.dumps(good))
        self.assertAlmostEqual(ACQ.length_check_guard(p), 0.03)
        for bad in (dict(good, ok=False), dict(good, calls_sent=13), dict(good, cost_usd=0.6), dict(good, model_requested="muse-spark-1.2")):
            p.write_text(json.dumps(bad))
            with self.assertRaises(ACQ.Refused):
                ACQ.length_check_guard(p)

    def test_upload_content_check(self):
        import lock_manifest_v0_64 as LM
        d = Path(tempfile.mkdtemp())
        (d / "ok.txt").write_text("a clean record with a hash " + "a" * 64 + "\n")
        self.assertEqual(LM.upload_problems(d), [])
        held, local = "v0." + "38", "/" + "Users" + "/x"
        (d / "bad.txt").write_text(f"mentions {held} and {local}\n")
        (d / "vendor_pages").mkdir()
        (d / "vendor_pages" / "terms_of_service.html").write_text("<html></html>")
        (d / "key.txt").write_text("META_API_KEY=" + "Q" * 24 + "\n")
        (d / "DESIGN_NOTES.md").write_text("x")
        got = " | ".join(LM.upload_problems(d))
        for need in ("bad.txt: contains", "vendor pages folder", "saved copy of a vendor page", "key-like string", "DESIGN_NOTES.md"):
            self.assertIn(need, got)
        self.assertNotIn("Q" * 8, got)                                  # a finding never prints the matched string

    def test_vendor_terms_keeps_private_copies_and_the_clause_list(self):
        import vendor_terms_v0_64 as VT
        out, priv = Path(tempfile.mkdtemp()), Path(tempfile.mkdtemp()) / "private"
        listing = out / "vendor_terms_v0_64.txt"
        listing.write_text("old table\n\nClauses relied on: KEEP THIS EXACTLY\n- line two\n", encoding="utf-8")
        orig_fetch, orig_argv = VT.fetch, sys.argv
        VT.fetch = lambda url: (200, b"<html>page</html>")
        try:
            sys.argv = ["x", "--out-dir", str(out), "--private-dir", str(priv)]
            self.assertEqual(VT.main(), 2)                              # refuses to overwrite without --refresh
            sys.argv = ["x", "--out-dir", str(out), "--private-dir", str(priv), "--refresh"]
            self.assertEqual(VT.main(), 0)
            sys.argv = ["x", "--out-dir", str(out), "--private-dir", str(SCRIPTS), "--refresh"]
            self.assertEqual(VT.main(), 2)                              # a private folder inside the repository is refused
        finally:
            VT.fetch, sys.argv = orig_fetch, orig_argv
        text = listing.read_text(encoding="utf-8")
        self.assertTrue(text.endswith("\n\nClauses relied on: KEEP THIS EXACTLY\n- line two\n"))
        self.assertEqual(text.count("private copy, not deposited"), len(VT.PAGES))
        self.assertIn("https://dev.meta.ai/docs/models", text)
        self.assertEqual(sorted(p.name for p in priv.iterdir()), sorted(f"{n}.html" for n, _ in VT.PAGES))
        self.assertFalse((out / "vendor_pages").exists())               # nothing raw beside the record

    def test_anchor_writer_needs_dry_run_for_ref(self):
        p = subprocess.run([sys.executable, str(SCRIPTS / "write_anchor_v0_64.py"), "--ref", "HEAD"], capture_output=True, text=True)
        self.assertNotEqual(p.returncode, 0)

    def test_text_and_code_carry_the_same_numbers(self):
        txt = (SCRIPTS.parent / "prereg" / "PRE_REGISTRATION_v0_64.md").read_text(encoding="utf-8")
        est = json.load(open(SCRIPTS.parent / "prereg" / "cost_estimate_v0_64.json", encoding="utf-8"))
        t = est["total"]
        self.assertIn(f"US${t['central']:.2f} central, US${t['high']:.2f} high, US${t['stress']:.2f} stress", txt)
        for b in est["blocks"]:
            self.assertIn(f"| {b['calls']} | {b['central']:.2f} | {b['high']:.2f} | {b['stress']:.2f} |", txt)
        self.assertNotIn("**4.86**", txt)
        for seed in list(CFG.SEEDS_PART1.values()) + list(CFG.SEEDS_PART2.values()) + [CFG.SEED_SQUARES]:
            self.assertIn(str(seed), txt)
        for k in ("H1", "H2", "H3"):
            self.assertIn(f"**{CFG.MIN_VALID[k]}**", txt)
        self.assertIn(CFG.PINNED_MODEL_ID, txt)
        self.assertIn(CFG.PROBES_V45_SHA256, txt)
        self.assertIn(CFG.CODER_V42_BLOB, txt)
        self.assertIn("100 · (C_P + 2π̂)/3", txt)
        self.assertIn(f"{CFG.WINDOW_HOURS} hours", txt)
        self.assertIn(f"US${int(CFG.PROJECTION_PAUSE_USD)}", txt)
        self.assertIn(f"{CFG.PROJECTION_REMAINING_CALLS} ÷ {CFG.PROJECTION_BASIS_CALLS}", txt)
        self.assertNotIn("filled at lock from gate G2", txt)
        self.assertIn(CFG.PREREG_TAG.rsplit("-", 1)[0], txt)


class TestW40LockGate(unittest.TestCase):
    """Lane W40: a DEVIATIONS entry after the lock keeps the guards passing; section 4.3's unit test on the usage object
    recorded at the interface check (skipped until the record exists, so it runs at runbook step d.2)."""

    def test_deviations_entry_after_lock_keeps_guards_passing(self):
        root = Path(tempfile.mkdtemp())
        v = root / "osf/v64"
        for d in ("prereg", "scripts/tests"):
            (v / d).mkdir(parents=True)
        (v / "prereg/interface_check_v0_64.json").write_text(json.dumps({"pinned_model_id": "muse-spark-1.3"}))
        (v / "DEVIATIONS.md").write_text("# v0.64 DEVIATIONS\n\n## Entry 0\n")
        script = SCRIPTS / "lock_manifest_v0_64.py"
        env = dict(os.environ, AIAS_ROOT=str(root))
        self.assertEqual(subprocess.run([sys.executable, str(script)], env=env, capture_output=True).returncode, 0)
        self.assertNotIn("DEVIATIONS.md", (v / "prereg/LOCK_MANIFEST_v0_64.sha256").read_text())
        with open(v / "DEVIATIONS.md", "a", encoding="utf-8") as f:
            f.write("\n## Entry 1. A decision after the lock\n")
        self.assertEqual(subprocess.run([sys.executable, str(script), "--check"], env=env, capture_output=True).returncode, 0)
        ACQ.manifest_guard(v / "prereg/LOCK_MANIFEST_v0_64.sha256", root)

    def test_recorded_usage_object(self):
        p = SCRIPTS.parent / "prereg" / CFG.INTERFACE_NAME
        if not p.exists():
            self.skipTest("the interface-check record is made on the day of the lock")
        rec = json.loads(p.read_text(encoding="utf-8"))
        u = rec["usage"]
        for k in ("prompt_tokens", "completion_tokens"):
            self.assertIsInstance(u.get(k), int, k)
            self.assertGreater(u[k], 0, k)
        bm = MC.billing_map(u["prompt_tokens"], u["completion_tokens"], u["reasoning_tokens"], u["total_tokens"])
        self.assertEqual(bm, rec["billing_map"])
        cost = BG.usage_cost(bm["billed_input_tokens"], bm["billed_output_tokens"], u["cached_tokens"])
        self.assertAlmostEqual(cost, rec["cost_usd"], places=12)
        self.assertGreater(cost, 0.0)
        self.assertTrue(rec.get("served_model"))
        self.assertTrue(ACQ.served_ok(CFG.PINNED_MODEL_ID, rec["served_model"]))
        self.assertTrue((rec.get("answer_text") or "").strip())
        self.assertEqual(rec.get("search_tool_or_citation_fields"), [])
        if "response_body" in rec:
            self.assertEqual(MC.usage_fields(rec["response_body"]), u)
        ACQ.interface_guard(CFG.PINNED_MODEL_ID, path=p)          # what --collect will check after the lock
        q = SCRIPTS.parent / "prereg" / CFG.LENGTH_CHECK_NAME
        if q.exists():
            ACQ.length_check_guard(q)
            for c in json.loads(q.read_text(encoding="utf-8"))["calls"]:
                if c.get("result") == "ok":
                    self.assertGreater(c["usage"]["completion_tokens"] or 0, 0, c["kind"])
                    self.assertTrue((c.get("text") or "").strip(), c["kind"])


class TestW41Attempts(unittest.TestCase):
    """Lane W41: reasoning evidence only from direct evidence; failed check records are kept and the section 4.3 limits are
    cumulative over every attempt. No network: MC.get_models and MC.chat are stubbed; ports are never opened."""

    BODY = {"model": "muse-spark-1.3", "choices": [{"message": {"content": "ok"}, "finish_reason": "stop"}],
            "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}}

    def test_reasoning_evidence_only_when_direct(self):
        self.assertTrue(MC.reasoning_bound_evidence(0, False).startswith("undetermined"))
        self.assertTrue(MC.reasoning_bound_evidence(None, False).startswith("undetermined"))
        self.assertTrue(MC.reasoning_bound_evidence(40, False).startswith("evidence"))
        self.assertIn("OUTSIDE", MC.reasoning_bound_evidence(40, True))
        import interface_check_v0_64 as IC
        og, oc = MC.get_models, MC.chat
        MC.get_models = lambda base, key: (200, {"data": [{"id": "muse-spark-1.3"}]})
        body = json.loads(json.dumps(self.BODY))
        body["usage"]["completion_tokens_details"] = {"reasoning_tokens": 0}
        MC.chat = lambda base, key, model, prompt, timeout=None: (200, body)
        try:
            rec, ok = IC.run_check("http://127.0.0.1:4491/v1", DUMMY_KEY)
        finally:
            MC.get_models, MC.chat = og, oc
        self.assertTrue(ok)
        self.assertTrue(rec["reasoning_bounded_by_output_cap"].startswith("undetermined"))
        self.assertIsNone(rec["reasoning_counted_inside_completion_tokens"])
        self.assertIn("response_body", rec)

    def test_interface_limits_are_cumulative_and_failed_record_is_kept(self):
        import interface_check_v0_64 as IC
        d = Path(tempfile.mkdtemp())
        out = d / "interface_check_v0_64.json"
        failed = {"ok": False, "requests_made": 3, "pings": [{"n": 1, "result": "transient"}, {"n": 2, "result": "transient"}],
                  "listed_ids": ["muse-spark-1.3"], "cost_usd": None}
        out.write_text(json.dumps(failed))
        prior, passing = MC.prior_records(out)
        self.assertFalse(passing)
        cum = IC.cumulative(prior)
        self.assertEqual((cum["list_requests"], cum["pings"]), (1, 2))
        self.assertIsNone(IC.limit_problem(cum))
        kept = MC.keep_failed_record(out)
        self.assertEqual(kept.name, "interface_check_v0_64.attempt1.json")
        self.assertFalse(out.exists())
        self.assertEqual(json.loads(kept.read_text()), failed)
        og, oc = MC.get_models, MC.chat
        gets, chats = [], []
        MC.get_models = lambda base, key: gets.append(1) or (200, {"data": []})
        def chat(base, key, model, prompt, timeout=None):
            chats.append(1)
            raise MC.Transient(429, "slow", True)
        MC.chat = chat
        try:
            rec, ok = IC.run_check("http://127.0.0.1:4491/v1", DUMMY_KEY, prior=prior)
        finally:
            MC.get_models, MC.chat = og, oc
        self.assertEqual((len(gets), len(chats), rec["requests_made"], ok), (0, 1, 4, False))   # no second model-list GET; one ping left
        self.assertTrue(rec["model_list_reused_from_earlier_attempt"])
        out.write_text(json.dumps(rec))
        prior2, _ = MC.prior_records(out)
        self.assertIn("ping", IC.limit_problem(IC.cumulative(prior2)))                            # three pings used in all
        self.assertEqual(IC.main(["--fake", "http://127.0.0.1:4491/v1", "--out", str(out)]), 2)  # refused before any request
        self.assertTrue(out.exists())                                                              # and nothing was moved
        self.assertFalse((d / "interface_check_v0_64.attempt2.json").exists())

    def test_length_limits_are_cumulative_and_completed_record_is_untouched(self):
        import length_check_v0_64 as LC
        og, oc = MC.get_models, MC.chat
        sent = []
        MC.chat = lambda base, key, model, prompt, timeout=None: sent.append(1) or (200, self.BODY)
        try:
            prior = [{"calls_sent": 10, "cost_usd": 0.10}]
            rec, ok = LC.run_length_check("http://127.0.0.1:4491/v1", DUMMY_KEY, CFG.PINNED_MODEL_ID, prior=prior)
        finally:
            MC.chat = oc
        self.assertEqual(len(sent), 2)                           # 12 in all: only two more calls may be sent
        self.assertFalse(ok)
        self.assertEqual(rec["calls_sent"], 12)
        self.assertEqual(rec["prior_calls_sent"], 10)
        self.assertIsNone(LC.limit_problem([{"calls_sent": 11, "cost_usd": 0.1}]))
        self.assertIn("call", LC.limit_problem([{"calls_sent": 12, "cost_usd": 0.1}]))
        self.assertIn("US$", LC.limit_problem([{"calls_sent": 3, "cost_usd": 0.5}]))
        d = Path(tempfile.mkdtemp())
        out = d / "length_check_v0_64.json"
        done = {"ok": True, "calls_sent": 9, "cost_usd": 0.03}
        out.write_text(json.dumps(done))
        self.assertEqual(LC.main(["--fake", "http://127.0.0.1:4491/v1", "--out", str(out)]), 2)
        self.assertEqual(json.loads(out.read_text()), done)
        out.write_text(json.dumps({"ok": False, "calls_sent": 12, "cost_usd": 0.05}))
        self.assertEqual(LC.main(["--fake", "http://127.0.0.1:4491/v1", "--out", str(out)]), 2)
        self.assertTrue(out.exists())                            # a refused run moves nothing
        self.assertEqual(MC.attempt_paths(out), [])


class TestW41Remaining(unittest.TestCase):
    """Lane W41, second round: served-id streak pause, length-check cap reserve, level-shift direction, provider refusal."""

    def test_five_served_mismatches_in_a_row_pause_m(self):
        d = Path(tempfile.mkdtemp())
        sr = ACQ.StopRule(d / "stoprule.jsonl")
        hyg = ACQ.KeyHygiene(DUMMY_KEY, d / "h.jsonl")
        write = ACQ.make_hygienic_writer(d / "raw.jsonl", sr, hyg, log=lambda *a, **k: None)
        n = [0]

        def rec(status):
            n[0] += 1
            return {"call_id": f"c{n[0]}", "status": status, "output_tokens": 5, "finish_reason": "stop", "cost_usd": 0.001,
                    "model_slot": ACQ.SLOT, "model_requested": CFG.PINNED_MODEL_ID, "block": "M1", "thinking_tokens": None,
                    "text": "x", "nosearch_fields": []}
        for _ in range(CFG.SERVED_MISMATCH_PAUSE - 1):
            write(rec("served_mismatch"))
        self.assertFalse(sr.is_paused(ACQ.SLOT))
        write(rec("ok"))                                       # the streak is broken
        for _ in range(CFG.SERVED_MISMATCH_PAUSE - 1):
            write(rec("served_mismatch"))
        self.assertFalse(sr.is_paused(ACQ.SLOT))
        write(rec("served_mismatch"))                          # the fifth in a row
        self.assertTrue(sr.is_paused(ACQ.SLOT))
        self.assertIn("MC_Served_streak", (d / "stoprule.jsonl").read_text())
        self.assertFalse(ACQ.nosearch_terminal(d / "stoprule.jsonl"))   # unlike MC_NoSearch it can be released
        self.assertEqual(CFG.SERVED_MISMATCH_PAUSE, 5)

    def test_length_check_never_exceeds_its_cap(self):
        import length_check_v0_64 as LC
        oc = MC.chat
        sent = []
        big = json.loads(json.dumps(TestW41Attempts.BODY))
        big["usage"] = {"prompt_tokens": 10, "completion_tokens": 16000, "total_tokens": 16010}
        MC.chat = lambda base, key, model, prompt, timeout=None: sent.append(1) or (200, big)
        try:
            rec, ok = LC.run_length_check("http://127.0.0.1:4491/v1", DUMMY_KEY, CFG.PINNED_MODEL_ID)
        finally:
            MC.chat = oc
        self.assertTrue(ok)                                    # an early stop for the reserve is not a failure
        self.assertLess(len(sent), 9)
        self.assertLessEqual(rec["cost_usd"], CFG.LENGTH_CHECK_CAP_USD)
        self.assertIn("stopped_early", rec)
        self.assertTrue(any(c.get("result") == "not_sent_cost_reserve" for c in rec["calls"]))
        self.assertGreater(rec["cost_usd"] + BG.worst_case(), CFG.LENGTH_CHECK_CAP_USD)   # it stopped because the next call could not fit
        p = Path(tempfile.mkdtemp()) / "length_check_v0_64.json"
        p.write_text(json.dumps(dict(rec, model_requested=CFG.PINNED_MODEL_ID)))
        self.assertAlmostEqual(ACQ.length_check_guard(p), rec["cost_usd"])                  # the collection guard accepts it

    def test_level_shift_is_x_minus_y_with_its_interval(self):
        d, ci = SC.level_shift_x_minus_y({"delta": 0.2, "ci95_delta": [0.1, 0.35]})      # v0.42 gives mean(y - x)
        self.assertEqual(d, -0.2)
        self.assertEqual(ci, [-0.35, -0.1])
        self.assertLessEqual(ci[0], d)
        self.assertLessEqual(d, ci[1])
        self.assertEqual(SC.level_shift_x_minus_y({}), (None, None))

    def test_provider_refusal_reaches_the_raw_record(self):
        body = {"model": "muse-spark-1.3", "choices": [{"message": {"content": None, "refusal": "I can't help with that."}, "finish_reason": "stop"}]}
        self.assertEqual(MC.provider_refusal(body), "I can't help with that.")
        self.assertIsNone(MC.provider_refusal(TestW41Attempts.BODY))
        self.assertIsNone(MC.provider_refusal({"choices": [{"message": {"refusal": "  "}}]}))
        self.assertIsNone(MC.provider_refusal({}))
        spec = {"call_id": "c1", "substrate": "s", "phase": "b", "probe_id": "p", "brand_id": None, "frame_id": None, "condition": "OPEN",
                "run": 1, "system": None, "prompt": "q", "v64": {"model": CFG.PINNED_MODEL_ID}}
        out = {"served_model": CFG.PINNED_MODEL_ID, "text": "", "usage": MC.usage_fields(body), "finish_reason": "stop", "body": body}
        r = ACQ._record(spec, out, "empty", None, 1, False, "t0", "t1", [], {})
        self.assertEqual(r["refusal"], "I can't help with that.")
        out["body"] = TestW41Attempts.BODY
        self.assertIsNone(ACQ._record(spec, out, "ok", None, 1, False, "t0", "t1", [], {})["refusal"])


if __name__ == "__main__":
    unittest.main(verbosity=1)

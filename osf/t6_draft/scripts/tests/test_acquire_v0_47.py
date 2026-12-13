#!/usr/bin/env python3
"""
Tests (r4) for the t6 (provisional v0.47) acquisition fork (acquire_v0_47.py, budget_v0_47.py, _fork_v0_47.py).
Every provider call is stubbed: fake clients, fake senders and fake runners; no request leaves the machine, nothing is
billed, no key is needed. t5's locked files are read with `git show` only.
"""
import ast
import hashlib
import inspect
import json
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import acquire_v0_47 as AQ          # noqa: E402
import budget_v0_47 as BG           # noqa: E402
import _fork_v0_47 as F             # noqa: E402

ROOT = HERE.parents[3]
T5_LOCKED = "f827d9d7eff6f756c3a10bfae886d9d624d2f958"      # tag v0.45-prereg-r1
PROBES_SHA = "7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa"
N3 = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]    # Google's slot (gemini-4-argon is deprecated)
ARMS = ["gpt-6.3-astra", "claude-opus-5-5"]
OPUS = AQ.EXTRA_ARMS[1]


def git_show(path):
    return subprocess.run(["git", "show", f"{T5_LOCKED}:{path}"], cwd=ROOT, capture_output=True, text=True,
                          check=True).stdout


def fn_src(text, name):
    for node in ast.parse(text).body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name == name:
            return ast.get_source_segment(text, node)
    raise KeyError(name)


def message(text="CeraVe and La Roche-Posay.", tin=1000, tout=200, model="claude-opus-5-5"):
    return NS(content=[NS(type="text", text=text, citations=None)], stop_reason="end_turn", model=model,
              usage=NS(input_tokens=tin, output_tokens=tout))


class FakeBatches:
    def __init__(self, script):
        self.script, self.created, self.n = script, [], 0

    def create(self, requests):
        self.n += 1
        self.created.append(requests)
        return NS(id=f"batch_{self.n}", processing_status="in_progress")

    def retrieve(self, bid):
        return NS(id=bid, processing_status="ended", ended_at="2027-02-12T07:00:00+00:00")

    def results(self, bid):
        reqs = self.created[int(bid.split("_")[1]) - 1]
        return [NS(custom_id=r["custom_id"], result=self.script(r["custom_id"], r["params"], self.n)) for r in reqs]


class FakeClient:
    def __init__(self, script):
        self.batches = FakeBatches(script)
        self.messages = self

    def create(self, **kw):
        raise AssertionError("no synchronous Anthropic call expected")


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raw = Path(self.tmp.name) / "raw.jsonl"
        self.state = Path(self.tmp.name) / "state.json"
        self.written = []

    def tearDown(self):
        self.tmp.cleanup()

    def ledger(self, **kw):
        return BG.Ledger(self.raw, self.state, **kw)

    def write(self, rec):
        self.written.append(rec)
        with open(self.raw, "a") as f:
            f.write(json.dumps(rec) + "\n")

    def runner(self, cost_of):
        def r(specs, ledger, write):
            for s in specs:
                while True:                      # as run_sync: a "wait" (other threads reservations) is retried; the
                    st, tok = ledger.reserve(cost_of(s))   # t5 fake returned it, which makes that projection test flaky
                    if st != "wait":
                        break
                    time.sleep(0.001)
                if st != "ok":
                    return st
                rec = {"call_id": s["call_id"], "phase": s["phase"], "condition": s["condition"], "run": s["run"],
                       "model_requested": s["model"]["model_id"], "status": "ok", "text": "x", "error": None,
                       "output_tokens": 1, "finish_reason": "end_turn", "search": None, "usage_parts": [],
                       "cost_usd": cost_of(s), "block": s["block"]}
                write(rec)
                ledger.settle(tok, rec["cost_usd"])
            return "done"
        return r


# --------------------------------------------------------------------------- design
class TestDesign(unittest.TestCase):
    def setUp(self):
        self.specs = AQ.build_specs(AQ.load_probes())

    def test_matrix_966_and_counts(self):
        """r3 (decision R2-D): Google's slot is asked in S0 only, so 876 - 90 + 180 = 966 calls."""
        self.assertEqual(len(self.specs), 966)
        self.assertEqual(AQ.EXPECTED_TOTAL, 966)
        by = {m: sum(1 for s in self.specs if s["model"]["model_id"] == m) for m in N3 + ARMS}
        self.assertEqual(by, {"claude-fable-5-2": 292, "gpt-6-astra": 292, "gemini-4-carbon": 202,
                              "gpt-6.3-astra": 90, "claude-opus-5-5": 90})
        self.assertEqual(len([s for s in self.specs if s["model"]["model_id"] in N3]), 786)
        self.assertEqual(AQ.NO_S1, {"gemini-4-carbon"})
        self.assertEqual([s for s in self.specs if s["model"]["model_id"] == "gemini-4-carbon" and s["condition"] == "S1"], [])
        self.assertEqual(sum(1 for s in self.specs if s["model"]["model_id"] == "gemini-4-carbon"
                             and s["condition"] == "S0"), 202)          # Phase B x 3 runs (90) + Phase A (112)
        for lab in ("5", "6", "7"):
            self.assertEqual({s["model"]["model_id"] for s in self.specs if AQ.BLOCK_LABELS[s["block"]] == lab},
                             {"claude-fable-5-2", "gpt-6-astra"})

    def test_panel_and_arms_and_modes(self):
        self.assertEqual([m["model_id"] for m in AQ.PANEL], N3)
        self.assertEqual([m["mode"] for m in AQ.PANEL], ["batch", "standard", "standard"])
        self.assertEqual([m["provider"] for m in AQ.PANEL], ["anthropic", "openai", "google"])
        self.assertNotIn("gemini-4-argon", [m["model_id"] for m in AQ.ALL_MODELS])        # deprecated, routes to Carbon
        self.assertEqual([(m["model_id"], m["provider"], m["mode"]) for m in AQ.EXTRA_ARMS],
                         [("gpt-6.3-astra", "openai", "standard"), ("claude-opus-5-5", "anthropic", "batch")])

    def test_block_order_and_4x_scope(self):
        blocks = [s["block"] for s in self.specs]
        self.assertEqual(blocks, sorted(blocks))
        self.assertEqual(AQ.BLOCK_LABELS, ["1", "2", "3", "4", "5", "6", "7", "4x-1", "4x-2", "4x-3"])
        arms = [s for s in self.specs if s["model"]["model_id"] in ARMS]
        self.assertEqual({(s["phase"], s["condition"]) for s in arms}, {("B", "S0")})
        self.assertEqual({AQ.BLOCK_LABELS[s["block"]] for s in arms}, {"4x-1", "4x-2", "4x-3"})
        self.assertEqual(sorted({s["run"] for s in arms}), [1, 2, 3])
        n3_in_4x = [s for s in self.specs if AQ.BLOCK_PANEL[s["block"]] == "X" and s["model"]["model_id"] in N3]
        self.assertEqual(n3_in_4x, [])
        # r2 (study v1.34's D6): 4x comes after every search-on block, so a budget stop cannot cut a search-on run
        last_s1 = max(i for i, s in enumerate(self.specs) if s["condition"] == "S1")
        idx = [i for i, s in enumerate(self.specs) if s["model"]["model_id"] in ARMS]
        self.assertTrue(last_s1 < min(idx))
        self.assertEqual(len(idx), 180)
        self.assertEqual(AQ.BLOCK_KEYS[-3:], [("B", "S0", 1, "X"), ("B", "S0", 2, "X"), ("B", "S0", 3, "X")])
        self.assertEqual(len(set(AQ.BLOCK_KEYS)), len(AQ.BLOCK_KEYS))          # every block has its own key
        n3_blocks = [b for b, p in zip(AQ.BLOCKS, AQ.BLOCK_PANEL) if p == "N3"]
        self.assertEqual(n3_blocks, [("B", "S0", 1), ("B", "S0", 2), ("B", "S0", 3), ("A", "S0", 1),
                                     ("B", "S1", 1), ("B", "S1", 2), ("B", "S1", 3)])      # = t5's BLOCKS
        self.assertEqual(AQ.PROJECTION_BLOCK, ("B", "S1", 1))

    def test_drop_extra_arm_only(self):
        sp = AQ.build_specs(AQ.load_probes(), drop=["gpt-6.3-astra"])
        self.assertEqual(len(sp), 876)
        self.assertNotIn("gpt-6.3-astra", {s["model"]["model_id"] for s in sp})
        with self.assertRaises(SystemExit):
            AQ.build_specs(AQ.load_probes(), drop=["gpt-6-astra"])

    def test_probes_t4_bytes(self):
        self.assertEqual(hashlib.sha256(AQ.PROBES_PATH.read_bytes()).hexdigest(), PROBES_SHA)
        self.assertEqual(len(AQ.load_probes()), 142)

    def test_paths_tag_window(self):
        self.assertTrue(str(AQ.RAW_PATH).endswith("osf/v47/data/t6_raw.jsonl"))
        self.assertTrue(str(AQ.ANCHOR_PATH).endswith("osf/v47/anchor/osf_anchor_v0_47.json"))
        self.assertTrue(str(AQ.BATCH_LOG).endswith("osf/v47/data/t6_batches.jsonl"))
        self.assertEqual(AQ.PREREG_TAG, "v0.47-prereg-r5")
        self.assertNotIn("v0.47-prereg-r1", (HERE.parent / "acquire_v0_47.py").read_text())
        tz = AQ.timezone.utc
        self.assertEqual(AQ.WINDOW_START, AQ.datetime(2027, 2, 12, 6, 0, 0, tzinfo=tz))
        self.assertEqual(AQ.WINDOW_HARD_END, AQ.datetime(2027, 2, 15, 5, 59, 59, tzinfo=tz))
        self.assertEqual(AQ.WINDOW_HOURS, 72)

    def test_no_sampling_params_and_cap(self):
        self.assertEqual(AQ.confirm_no_sampling_params(), [])
        self.assertEqual((AQ.CURRENT_MAX_TOKENS, AQ.MAX_ATTEMPTS, AQ.EMPTY_RESENDS), (16384, 3, 1))

    def test_models_todo_present(self):
        if not AQ.MODELS_REVERIFIED:
            self.assertEqual(AQ.MODELS_VERIFIED_ON["gemini-4-carbon"], "2026-12-12")
            self.assertEqual(AQ.MODELS_VERIFIED_ON["others"], "2026-11-30")
            self.assertIn("re-verify from vendor docs at the lock", AQ.MODELS_TODO)
        else:
            self.assertTrue(AQ.MODELS_TODO.startswith("DONE:"))
            self.assertTrue(all(len(v) == 10 for v in AQ.MODELS_VERIFIED_ON.values()))
        self.assertIn("MODELS TODO", (HERE.parent / "acquire_v0_47.py").read_text())

    def test_final_calls_are_never_resent(self):
        with tempfile.TemporaryDirectory() as t:
            raw = Path(t) / "raw.jsonl"
            rows = [{"call_id": "a", "status": "served_mismatch"}, {"call_id": "a", "status": "served_mismatch"},
                    {"call_id": "b", "status": "served_mismatch"},
                    {"call_id": "c", "status": "s0_trace"}, {"call_id": "d", "status": "ok", "text": "x"}]
            raw.write_text("\n".join(json.dumps(r) for r in rows) + "\n")
            self.assertEqual(AQ.final_call_ids(raw), {"a", "c"})
        src = (HERE.parent / "acquire_v0_47.py").read_text()
        self.assertIn("done = done_ids(raw_path) | final_call_ids(raw_path)", src)

    def test_dry_run_sends_nothing(self):
        def boom(*a, **k):
            raise AssertionError("no call in a dry run")
        with mock.patch.dict(AQ.CURRENT_DISPATCH, {k: boom for k in AQ.CURRENT_DISPATCH}), \
                mock.patch("builtins.print"):
            self.assertEqual(AQ.dry_run(), 0)
            self.assertEqual(AQ.dry_run(drop=["claude-opus-5-5"]), 0)


# --------------------------------------------------------------------------- fork integrity
class TestFork(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.v45 = git_show("osf/v45/scripts/acquire_v0_45.py")
        cls.mine = (HERE.parent / "acquire_v0_47.py").read_text(encoding="utf-8")

    def test_regenerates_byte_for_byte_from_t5_tag(self):
        self.assertEqual(F.SRC_REF, T5_LOCKED)
        tag = subprocess.run(["git", "rev-parse", "v0.45-prereg-r1^{commit}"], cwd=ROOT, capture_output=True, text=True)
        if tag.returncode == 0:
            self.assertEqual(tag.stdout.strip(), T5_LOCKED)
        self.assertEqual(F.build_acquire(), self.mine)
        self.assertEqual(F.build_budget(), (HERE.parent / "budget_v0_47.py").read_text(encoding="utf-8"))

    def test_locked_t5_files_untouched(self):
        r = subprocess.run(["git", "diff", "--name-only", T5_LOCKED, "--", "osf/v45/scripts", "osf/v42/scripts"],
                           cwd=ROOT, capture_output=True, text=True, check=True)
        self.assertEqual(r.stdout.strip(), "")
        r = subprocess.run(["git", "status", "--porcelain", "--", "osf/v45", "osf/v42"], cwd=ROOT, capture_output=True,
                           text=True, check=True)
        self.assertEqual(r.stdout.strip(), "")

    def test_call_path_identical_to_t5(self):
        for name in ("call_anthropic_current", "call_openai_current", "call_google_current", "_call_with_retry",
                     "send_call", "anthropic_params", "parse_anthropic_blocks",
                     "_anthropic_billed_searches", "_finish_batch", "recover_batches", "collection_deadline",
                     "past_deadline", "other_collection_guard", "prereg_guard", "done_ids", "block_cost",
                     "_searches_in", "open_batches", "written_batch_requests",
                     "load_probes", "call_id", "_invoke", "require_keys", "confirm_no_sampling_params"):
            self.assertEqual(fn_src(self.mine, name), fn_src(self.v45, name), name)
        self.assertEqual(AQ.S1_ANTHROPIC, {"type": "web_search_20250305", "name": "web_search", "max_uses": 5,
                                           "user_location": {"type": "approximate", "country": "US"}})
        self.assertEqual(AQ.PAUSE, {"anthropic": 2.0, "openai": 1.0, "google": 1.0})

    def test_changed_functions_differ_only_as_listed(self):
        self.assertEqual(fn_src(self.mine, "run_anthropic_batch").replace('f"v47-', 'f"v45-').replace(
            '        if guard_tripped(pending[0][0]["model"]["model_id"]):\n            return "model_stopped"\n', ""),
            fn_src(self.v45, "run_anthropic_batch"))
        self.assertEqual(fn_src(self.mine, "window_open_guard").replace("t6 window", "t5 window"),
                         fn_src(self.v45, "window_open_guard"))
        # t5's functions kept under a new name where r4 wraps them (section 4.4)
        self.assertEqual(fn_src(self.mine, "_record_base").replace("def _record_base", "def _record"), fn_src(self.v45, "_record"))
        self.assertEqual(fn_src(self.mine, "_batch_message_out_base").replace("def _batch_message_out_base", "def _batch_message_out"),
                         fn_src(self.v45, "_batch_message_out"))
        # run_sync, run_anthropic_batch and run_collection gain only the guard checks / the re-send pass
        guard_line = ast.dump(ast.parse('if guard_tripped(s["model"]["model_id"]):\n    return "model_stopped"').body[0])
        mine_rs = ast.parse(fn_src(self.mine, "run_sync")).body[0]
        loop = [n for n in mine_rs.body if isinstance(n, ast.For)][0]
        self.assertEqual(ast.dump(loop.body[1]), guard_line)
        del loop.body[1]
        theirs_rs = ast.parse(fn_src(self.v45, "run_sync")).body[0]
        self.assertEqual(ast.dump(ast.Module(body=mine_rs.body[1:], type_ignores=[])),
                         ast.dump(ast.Module(body=theirs_rs.body[1:], type_ignores=[])))     # same code, docstring aside
        self.assertIn("MC_Served", fn_src(self.mine, "run_collection"))
        _part = fn_src(self.mine, "_part").replace("budget_v0_47.record_cost", "budget_v0_45.record_cost")
        self.assertEqual(_part, fn_src(self.v45, "_part"))

    def test_budget_functions_identical_to_t5(self):
        theirs = git_show("osf/v45/scripts/budget_v0_45.py")
        mine = (HERE.parent / "budget_v0_47.py").read_text(encoding="utf-8")

        def defs(t):
            return {n.name: ast.get_source_segment(t, n) for n in ast.parse(t).body
                    if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
        self.assertEqual(defs(mine), defs(theirs))

    def test_paid_collection_guard_sees_this_script(self):
        self.assertTrue(AQ.PAID_COLLECTION.search("python3 osf/t6_draft/scripts/acquire_v0_47.py --collect"))
        self.assertEqual(AQ.PAID_COLLECTION.pattern, r"acquire_v[0-9][0-9_.]*\.py\b.*--collect")


# --------------------------------------------------------------------------- budget
class TestBudget(Base):
    def test_prices(self):
        when = "2027-02-12T07:00:00+00:00"
        self.assertEqual(BG.prices("gpt-6.3-astra", "standard", when), (8.0, 40.0))
        self.assertEqual(BG.prices("gpt-6.3-astra", "batch", when), (4.0, 20.0))
        self.assertEqual(BG.prices("claude-opus-5-5", "batch", when), (2.0, 10.0))
        self.assertEqual(BG.prices("claude-fable-5-2", "batch", when), (4.0, 20.0))
        self.assertEqual(BG.prices("gpt-6-astra", "standard", when), (10.0, 50.0))
        self.assertEqual(BG.prices("gemini-4-argon", "standard", when), (4.0, 20.0))
        self.assertEqual(BG.prices("gemini-4-carbon", "standard", when), (4.0, 20.0))     # Google's pricing page, 2026-12-12
        self.assertEqual(BG.PROVIDER["gemini-4-carbon"], "google")
        self.assertEqual(BG.PROVIDER["gpt-6.3-astra"], "openai")
        self.assertNotIn("gpt-6.2-astra", BG.TOKEN_PRICES)
        self.assertEqual((BG.PAUSE_AT_USD, BG.BUDGET_CAP_USD, BG.JUDGE_RESERVE_USD), (80.0, 100.0, 2.50))

    def test_gpt63_costed_here_but_free_under_t5_table(self):
        rec = {"model_requested": "gpt-6.3-astra", "condition": "S0", "started_utc": "2027-02-12T07:00:00+00:00",
               "usage_parts": [{"mode": "standard", "input_tokens": 1000, "output_tokens": 1000, "n_searches": 0}]}
        self.assertAlmostEqual(BG.record_cost(rec), (1000 * 8 + 1000 * 40) / 1e6, places=12)
        sys.path.insert(0, str(ROOT / "osf/v45/scripts"))
        import budget_v0_45 as B45
        self.assertEqual(B45.record_cost(rec), 0.0)      # the reason budget_v0_47 exists

    def test_extra_arm_worst_case_reserved(self):
        self.assertGreater(BG.worst_case("gpt-6.3-astra", "S0", "standard"), 0.5)
        self.assertGreater(BG.worst_case("claude-opus-5-5", "S0", "batch"), 0.1)


# --------------------------------------------------------------------------- guards
class TestGuards(Base):
    def test_window(self):
        tz = AQ.timezone.utc
        with self.assertRaises(SystemExit) as cm:
            AQ.window_open_guard(AQ.datetime(2027, 2, 12, 5, 59, 59, tzinfo=tz))
        self.assertIn("t6 window opens", str(cm.exception))
        self.assertTrue(AQ.window_open_guard(AQ.datetime(2027, 2, 12, 6, 0, 0, tzinfo=tz)))
        with self.assertRaises(SystemExit):
            AQ.window_open_guard(AQ.datetime(2027, 2, 15, 6, 0, 0, tzinfo=tz))

    def test_availability_n3_refused_arm_dropped(self):
        p = Path(self.tmp.name) / "avail.json"
        with self.assertRaises(SystemExit):
            AQ.availability_guard(p)
        allm = {m: {"available": True} for m in N3 + ARMS}
        v134 = {"tag": "v1.34-prereg-rN", "on_origin": True}
        chk = lambda: ["v1.34-prereg-r2"]
        p.write_text(json.dumps({"models": {**allm, "gemini-4-carbon": {"available": False}}, "v1_34_prereg": v134}))
        with self.assertRaises(SystemExit) as cm:
            AQ.availability_guard(p, log=lambda *a: None, origin_check=chk)
        self.assertIn("gemini-4-carbon", str(cm.exception))
        only_argon = {m: {"available": True} for m in ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"] + ARMS}
        p.write_text(json.dumps({"models": only_argon, "v1_34_prereg": v134}))                # Argon does not stand in for Carbon
        with self.assertRaises(SystemExit):
            AQ.availability_guard(p, log=lambda *a: None, origin_check=chk)
        p.write_text(json.dumps({"models": {**allm, "claude-opus-5-5": {"available": False}}, "v1_34_prereg": v134}))
        logs = []
        self.assertEqual(AQ.availability_guard(p, log=logs.append, origin_check=chk), ["claude-opus-5-5"])
        self.assertTrue(any("dropped" in x for x in logs))
        p.write_text(json.dumps({"models": allm, "v1_34_prereg": v134}))
        self.assertEqual(AQ.availability_guard(p, log=lambda *a: None, origin_check=chk), [])

    def test_v134_field_is_record_only(self):
        """r4 decision D1: the field is required; on_origin false is accepted and logged and never refuses."""
        p = Path(self.tmp.name) / "avail.json"
        allm = {m: {"available": True} for m in N3 + ARMS}
        for rec in ({"v1_34_prereg": {"tag": "v1.34-prereg-rN", "on_origin": False}},
                    {"v1_34_prereg": {"tag": "v1.34-prereg-rN", "on_origin": True}}):
            p.write_text(json.dumps({"models": allm, **rec}))
            logs = []
            self.assertEqual(AQ.availability_guard(p, log=logs.append, origin_check=lambda: []), [])
            self.assertTrue(any("record only" in x for x in logs))
        self.assertTrue(any("origin now shows" in x for x in logs))             # a difference from the record is logged
        for bad in (None, {"tag": "v1.34-prereg-rN"}, {"on_origin": False}, {"tag": "x", "on_origin": "yes"}):
            rec = {"models": allm}
            if bad is not None:
                rec["v1_34_prereg"] = bad
            p.write_text(json.dumps(rec))
            with self.assertRaises(SystemExit) as cm:
                AQ.availability_guard(p, log=lambda *a: None, origin_check=lambda: ["v1.34-prereg-r2"])
            self.assertIn("v1_34_prereg", str(cm.exception))

    def test_v134_origin_check_matches_the_pattern_and_records_every_tag(self):
        """S7: one matching function for the writer and the start check; the pattern, not a guessed tag string."""
        calls = []

        def runner(cmd, **kw):
            calls.append(cmd)
            return NS(returncode=0, stdout="abc\trefs/tags/v1.34-prereg-r3\nabc\trefs/tags/v1.34-prereg-r3^{}\n"
                                           "def\trefs/tags/v1.34-prereg-r1\nxyz\trefs/tags/v1.34-prereg-r1x-other-thing-not\n")
        tags = AQ.v1_34_tags_on_origin(exec_fn=runner)
        self.assertEqual(calls[0][:5], ["git", "ls-remote", "--tags", "origin", "refs/tags/v1.34-prereg-r*"])
        self.assertEqual(tags, ["v1.34-prereg-r1", "v1.34-prereg-r1x-other-thing-not", "v1.34-prereg-r3"])
        f = AQ.v1_34_field(tags)
        self.assertTrue(f["on_origin"])
        self.assertEqual(f["tag"], "v1.34-prereg-r3")
        self.assertEqual(f["tags_found"], tags)
        self.assertEqual(AQ.v1_34_tags_on_origin(exec_fn=lambda c, **k: NS(returncode=0, stdout="")), [])
        self.assertFalse(AQ.v1_34_field([])["on_origin"])
        self.assertIsNone(AQ.v1_34_tags_on_origin(exec_fn=lambda c, **k: NS(returncode=2, stdout="")))
        self.assertEqual(AQ.match_v1_34_tags("a\trefs/tags/v1.35-prereg-r1\nb\trefs/tags/v1.34-stage1-scored\n"), [])

    def test_start_check_record_is_written_by_the_guard_and_never_blocks(self):
        p = Path(self.tmp.name) / "avail2.json"
        allm = {m: {"available": True} for m in N3 + ARMS}
        rec = {"models": allm, "v1_34_prereg": AQ.v1_34_field(["v1.34-prereg-r2"])}
        p.write_text(json.dumps(rec))
        chk = Path(self.tmp.name) / "start_check.json"
        # the origin shows the tag: one check recorded, same as the record
        self.assertEqual(AQ.availability_guard(p, log=lambda *a: None, origin_check=lambda: ["v1.34-prereg-r2"], check_path=chk), [])
        c = json.loads(chk.read_text())["checks"]
        self.assertEqual((len(c), c[0]["tags_found"], c[0]["on_origin"], c[0]["same_as_record"]), (1, ["v1.34-prereg-r2"], True, True))
        # a second invocation appends; a git failure is recorded as not checked and does not block
        self.assertEqual(AQ.availability_guard(p, log=lambda *a: None, origin_check=lambda: None, check_path=chk), [])
        c = json.loads(chk.read_text())["checks"]
        self.assertEqual(len(c), 2)
        self.assertFalse(c[1]["origin_check_ok"])
        # a record with no tag found (on_origin false, empty list) is accepted
        p.write_text(json.dumps({"models": allm, "v1_34_prereg": AQ.v1_34_field([])}))
        self.assertEqual(AQ.availability_guard(p, log=lambda *a: None, origin_check=lambda: [], check_path=chk), [])
        c = json.loads(chk.read_text())["checks"]
        self.assertEqual((c[2]["on_origin"], c[2]["record_on_origin"], c[2]["same_as_record"]), (False, False, True))
        self.assertEqual(AQ.START_CHECK_PATH.name, "t6_v1_34_start_check_v0_47.json")
        self.assertIn("check_path=START_CHECK_PATH", inspect.getsource(AQ.collect))

    def test_collect_refused_by_models_todo_before_any_network(self):
        with mock.patch.object(AQ, "other_collection_guard", return_value=[1]), \
                mock.patch.object(AQ, "prereg_guard", side_effect=AssertionError("must not be reached")), \
                mock.patch.object(AQ, "require_keys", side_effect=AssertionError("must not be reached")):
            with self.assertRaises(SystemExit) as cm:
                AQ.collect()
            self.assertIn("re-verify from vendor docs at the lock", str(cm.exception))

    def test_collect_refused_before_window_when_models_reverified(self):
        with mock.patch.object(AQ, "MODELS_REVERIFIED", True), \
                mock.patch.object(AQ, "other_collection_guard", return_value=[1]), \
                mock.patch.object(AQ, "prereg_guard", side_effect=AssertionError("must not be reached")), \
                mock.patch.object(AQ, "datetime", wraps=AQ.datetime) as dt:
            dt.now.return_value = AQ.datetime(2026, 11, 30, tzinfo=AQ.timezone.utc)
            with self.assertRaises(SystemExit) as cm:
                AQ.collect()
            self.assertIn("t6 window opens", str(cm.exception))

    def test_feasibility_refused(self):
        with mock.patch.object(sys, "argv", ["acquire_v0_47.py", "--feasibility"]):
            with self.assertRaises(SystemExit) as cm:
                AQ.main()
            self.assertIn("no feasibility call", str(cm.exception))


# --------------------------------------------------------------------------- collection with stubbed calls
class TestCollection(Base):
    def _specs(self, drop=()):
        return AQ.build_specs(AQ.load_probes(), drop)

    def test_full_run_and_resume(self):
        runners = {"batch": self.runner(lambda s: 0.05), "standard": self.runner(lambda s: 0.05)}
        self.assertEqual(AQ.run_collection(self._specs(), self.ledger(), self.raw, runners, log=lambda *a: None), "done")
        lines = [json.loads(x) for x in self.raw.read_text().splitlines()]
        self.assertEqual(len(lines), 966)
        self.assertEqual(sum(1 for r in lines if r["model_requested"] in ARMS), 180)
        self.assertEqual([r for r in lines if r["model_requested"] == "gemini-4-carbon" and r["condition"] == "S1"], [])
        self.assertEqual([r["block"] for r in lines], sorted(r["block"] for r in lines))
        self.assertEqual(AQ.run_collection(self._specs(), self.ledger(), self.raw, runners, log=lambda *a: None), "done")
        self.assertEqual(len(self.raw.read_text().splitlines()), 966)

    def test_a_trip_on_one_model_leaves_the_others_running(self):
        AQ.GUARD.reset()
        self.addCleanup(AQ.GUARD.reset)
        base = self.runner(lambda s: 0.01)

        def standard(specs, ledger, write):
            if specs[0]["model"]["model_id"] == "gpt-6-astra":
                write_first = base(specs[:1], ledger, write)
                AQ.GUARD.tripped["gpt-6-astra"] = "test trip"
                return "model_stopped"
            return base(specs, ledger, write)
        logs = []
        st = AQ.run_collection(self._specs(), self.ledger(), self.raw, {"batch": base, "standard": standard}, log=logs.append)
        self.assertEqual(st, "done")
        lines = [json.loads(x) for x in self.raw.read_text().splitlines()]
        by = {}
        for r in lines:
            by[r["model_requested"]] = by.get(r["model_requested"], 0) + 1
        self.assertEqual(by["gpt-6-astra"], 1)                                   # one answer, then nothing in any later block
        for m in ("claude-fable-5-2", "gemini-4-carbon", "gpt-6.3-astra", "claude-opus-5-5"):
            self.assertEqual(by[m], sum(1 for s in self._specs() if s["model"]["model_id"] == m), m)
        self.assertTrue(any("MODEL STOPPED" in str(x) and "gpt-6-astra" in str(x) for x in logs))

    def test_collect_skips_a_model_with_an_uncleared_trigger_file(self):
        src = (HERE.parent / "acquire_v0_47.py").read_text()
        self.assertIn("stopped = trigger_guard() or []", src)
        self.assertIn("GUARD.tripped[m] =", src)
        self.assertIn("7 if (st == \"done\" and left)", src)

    def test_projection_pause_cuts_the_arms_not_a_search_on_run(self):
        """r2 block order: at a projection pause (after search-on run 1) the extra arms have not started."""
        cost = lambda s: 0.60 if s["condition"] == "S1" else 0.01
        L = self.ledger(pause_at=1000)
        with mock.patch.object(BG, "record_cost", side_effect=lambda r: r.get("cost_usd", 0.0)):
            st = AQ.run_collection(self._specs(), L, self.raw, {"batch": self.runner(cost), "standard": self.runner(cost)},
                                   log=lambda *a: None)
        self.assertEqual(st, "pause")
        self.assertIn("projection", L.halt_reason)
        lines = [json.loads(x) for x in self.raw.read_text().splitlines()]
        self.assertEqual(sum(1 for r in lines if r["model_requested"] in ARMS), 0)
        self.assertEqual({(r["phase"], r["condition"], r["run"]) for r in lines if r["condition"] == "S1"}, {("B", "S1", 1)})
        self.assertEqual(sum(1 for r in lines if r["condition"] == "S1"), 60)        # run 1 whole (Fable and GPT-6 Astra)

    def test_arms_run_last_and_resume_still_applies_the_projection(self):
        cost = lambda s: 0.01
        L = self.ledger(pause_at=1000)
        runners = {"batch": self.runner(cost), "standard": self.runner(cost)}
        with mock.patch.object(BG, "record_cost", side_effect=lambda r: r.get("cost_usd", 0.0)):
            self.assertEqual(AQ.run_collection(self._specs(), L, self.raw, runners, log=lambda *a: None), "done")
        lines = [json.loads(x) for x in self.raw.read_text().splitlines()]
        self.assertEqual([r["model_requested"] in ARMS for r in lines], sorted(r["model_requested"] in ARMS for r in lines))

    def test_blocks_started_keeps_block_4x_apart_from_blocks_1_to_3(self):
        """The t5 identity (phase, condition, run) would make a resumed run see 4x's keys in blocks 1-3's lines and skip
        the projection rule; the panel tag fixes that."""
        for run in (1, 2, 3):
            self.write({"phase": "B", "condition": "S0", "run": run, "model_requested": "claude-fable-5-2"})
        self.write({"phase": "A", "condition": "S0", "run": 1, "model_requested": "gpt-6-astra"})
        self.write({"phase": "B", "condition": "S1", "run": 1, "model_requested": "gpt-6-astra"})
        started = AQ.blocks_started(self.raw)
        self.assertEqual(started & set(AQ.BLOCK_KEYS[AQ.BLOCKS.index(("B", "S1", 1)) + 1:]), set())    # nothing later has started
        self.write({"phase": "B", "condition": "S0", "run": 1, "model_requested": "gpt-6.3-astra"})
        self.assertIn(("B", "S0", 1, "X"), AQ.blocks_started(self.raw))

    def test_resumed_run_after_block_5_applies_projection_once(self):
        cost = lambda s: 0.60 if s["condition"] == "S1" else 0.01
        L = self.ledger(pause_at=1000)
        with mock.patch.object(BG, "record_cost", side_effect=lambda r: r.get("cost_usd", 0.0)):
            runners = {"batch": self.runner(cost), "standard": self.runner(cost)}
            self.assertEqual(AQ.run_collection(self._specs(), L, self.raw, runners, log=lambda *a: None), "pause")
            L2 = self.ledger(pause_at=1000)                                   # a new invocation, nothing approved
            self.assertEqual(AQ.run_collection(self._specs(), L2, self.raw, runners, log=lambda *a: None), "pause")
            L3 = self.ledger(pause_at=1000)
            L3.approve("projection", "test")
            self.assertIn(AQ.run_collection(self._specs(), L3, self.raw, runners, log=lambda *a: None), ("done", "stop"))

    def test_hard_stop_never_exceeded(self):
        cost = lambda s: 0.30
        L = self.ledger(pause_at=1000)
        L.approve("projection", "test")
        with mock.patch.object(BG, "record_cost", side_effect=lambda r: r.get("cost_usd", 0.0)):
            st = AQ.run_collection(self._specs(), L, self.raw, {"batch": self.runner(cost), "standard": self.runner(cost)},
                                   log=lambda *a: None)
        self.assertEqual(st, "stop")
        self.assertLessEqual(L.spent(), 100.0 + 1e-9)

    def test_dropped_arm_not_sent(self):
        runners = {"batch": self.runner(lambda s: 0.01), "standard": self.runner(lambda s: 0.01)}
        AQ.run_collection(self._specs(drop=["claude-opus-5-5"]), self.ledger(), self.raw, runners, log=lambda *a: None)
        lines = [json.loads(x) for x in self.raw.read_text().splitlines()]
        self.assertEqual(len(lines), 876)
        self.assertNotIn("claude-opus-5-5", {r["model_requested"] for r in lines})

    def test_opus_batch_path_with_fake_client(self):
        sp = [s for s in self._specs() if s["model"]["model_id"] == "claude-opus-5-5" and AQ.BLOCK_LABELS[s["block"]] == "4x-1"]
        self.assertEqual(len(sp), 30)
        client = FakeClient(lambda cid, p, n: NS(type="succeeded", message=message()))
        L = self.ledger()
        st = AQ.run_anthropic_batch(sp, L, self.write, client=client, poll=0, sleep=lambda s: None)
        self.assertEqual(st, "done")
        self.assertEqual(len(self.written), 30)
        r = self.written[0]
        self.assertEqual((r["status"], r["mode"], r["model_requested"]), ("ok", "batch", "claude-opus-5-5"))
        self.assertAlmostEqual(r["cost_usd"], (1000 * 2 + 200 * 10) / 1e6, places=12)
        for req in client.batches.created[0]:
            self.assertRegex(req["custom_id"], r"^v47-[0-9]{4}-a1$")
            self.assertEqual(req["params"]["model"], "claude-opus-5-5")
            self.assertNotIn("tools", req["params"])              # S0: no search tool
            for k in ("temperature", "top_p", "top_k"):
                self.assertNotIn(k, req["params"])

    def test_gpt63_sync_path_with_stub_sender(self):
        sp = [s for s in self._specs() if s["model"]["model_id"] == "gpt-6.3-astra"][:5]
        seen = []

        def fake_openai(model_id, prompt, search, system=None):
            seen.append((model_id, search))
            return {"text": "Brand A, Brand B.", "served_model": model_id, "finish_reason": "completed",
                    "tokens_in": 500, "tokens_out": 300, "tokens_thought": 100, "billed_searches": 0,
                    "paused_continued": False, "search": None}
        with mock.patch.dict(AQ.CURRENT_DISPATCH, {"openai": fake_openai}), mock.patch.object(AQ.time, "sleep"):
            st = AQ.run_sync(sp, self.ledger(), self.write)
        self.assertEqual(st, "done")
        self.assertEqual(seen, [("gpt-6.3-astra", False)] * 5)
        self.assertEqual(len(self.written), 5)
        self.assertTrue(all(r["status"] == "ok" for r in self.written))
        self.assertAlmostEqual(self.written[0]["cost_usd"], (500 * 8 + 300 * 40) / 1e6, places=12)   # budget_v0_47


# --------------------------------------------------------------------------- r4 guards (section 4.4)
def S0_rec(model, status="ok", text="x", fr="end_turn", **guard):
    return {"call_id": "c-" + model + str(time.time_ns()), "model_requested": model, "status": status, "text": text,
            "finish_reason": fr, "output_tokens": 1, "cost_usd": 0.0, "condition": "S0",
            "guard": {"capped": False, "empty_at_cap": False, "s0_trace": False, "served_ok": True, **guard}}


class TestR4Guards(Base):
    def setUp(self):
        super().setUp()
        AQ.GUARD.reset()
        self.data = Path(self.tmp.name)

    def tearDown(self):
        AQ.GUARD.reset()
        super().tearDown()

    def spec(self, model_id="gemini-4-carbon", cond="S0", n=0):
        m = next(x for x in AQ.ALL_MODELS if x["model_id"] == model_id)
        return {"call_id": f"t-{model_id}-{n}", "substrate": "v19", "phase": "B", "probe_id": "p", "brand_id": None,
                "frame_id": "f", "model": m, "condition": cond, "run": 1, "block": 0, "system": None, "prompt": "q"}

    def test_served_id_rule_accepts_prefix_and_dated_snapshot(self):
        self.assertTrue(AQ.served_ok("gemini-4-carbon", "models/gemini-4-carbon"))
        self.assertTrue(AQ.served_ok("claude-fable-5-2", "claude-fable-5-2-20270101"))
        self.assertTrue(AQ.served_ok("gpt-6-astra", "gpt-6-astra-2027-01-05"))
        self.assertFalse(AQ.served_ok("gemini-4-carbon", "gemini-4-argon"))
        self.assertFalse(AQ.served_ok("gpt-6-astra", "gpt-6.3-astra"))

    def test_length_limit_empty_answer_pauses_the_model(self):
        for fr in ("max_tokens", "FinishReason.MAX_TOKENS", "incomplete:max_output_tokens"):
            self.assertTrue(AQ.hit_cap(fr), fr)
        self.assertFalse(AQ.hit_cap("end_turn"))
        out = {"text": "", "served_model": "gemini-4-carbon", "finish_reason": "FinishReason.MAX_TOKENS", "tokens_in": 10,
               "tokens_out": 16384, "tokens_thought": 0}
        rec = AQ._record(self.spec(), out, "empty", None, 1, False, "a", "b", [])
        self.assertTrue(rec["guard"]["empty_at_cap"])
        AQ.guard_after_write(rec, self.data, log=lambda *a: None)
        self.assertTrue(AQ.guard_tripped("gemini-4-carbon"))
        trig = AQ.trigger_path("gemini-4-carbon", self.data)
        self.assertTrue(trig.exists())
        self.assertNotIn("text", json.loads(trig.read_text()))
        # a capped answer WITH text is kept and flagged, nothing trips
        AQ.GUARD.reset()
        out2 = {**out, "text": "partial answer"}
        rec2 = AQ._record(self.spec(n=1), out2, "ok", None, 1, False, "a", "b", [])
        self.assertTrue(rec2["guard"]["capped"] and not rec2["guard"]["empty_at_cap"])
        self.assertEqual(rec2["status"], "ok")

    def test_tripped_model_sends_nothing_more(self):
        sp = [self.spec(n=i) for i in range(5)]
        sent = []

        def sender(s):
            sent.append(s["call_id"])
            rec = S0_rec(s["model"]["model_id"], text="", fr="max_tokens", empty_at_cap=True, capped=True)
            rec.update({"call_id": s["call_id"], "status": "empty", "usage_parts": [], "cost_usd": 0.0, "output_tokens": 0,
                        "condition": "S0", "search": None, "phase": "B", "run": 1})
            return rec
        w = AQ.make_writer(self.raw, log=lambda *a: None)
        with mock.patch.object(AQ, "DATA_DIR", self.data):
            st = AQ.run_sync(sp, self.ledger(), w, sender=sender)
        self.assertEqual(st, "model_stopped")
        self.assertEqual(len(sent), 1)

    def test_s0_trace_is_excluded_and_pauses(self):
        out = {"text": "answer", "served_model": "gpt-6-astra", "finish_reason": "completed", "tokens_in": 5, "tokens_out": 5,
               "billed_searches": 1, "search": None}
        self.assertTrue(AQ.trace_of_out(out))
        self.assertFalse(AQ.trace_of_out({**out, "billed_searches": 0}))
        wrapped = AQ._traced(lambda m, p, s, sys_=None: dict(out))
        self.assertTrue(wrapped("gpt-6-astra", "q", False)["s0_trace"])
        self.assertNotIn("s0_trace", wrapped("gpt-6-astra", "q", True))               # S1: searching is the condition
        rec = AQ._record(self.spec("gpt-6-astra"), {**out, "s0_trace": True}, "ok", None, 1, False, "a", "b", [])
        self.assertEqual(rec["status"], "s0_trace")
        self.assertNotIn(rec["call_id"], AQ.done_ids(self._write_raw(rec)))
        AQ.guard_after_write(rec, self.data, log=lambda *a: None)
        self.assertTrue(AQ.guard_tripped("gpt-6-astra"))
        # Anthropic message blocks (the Batches path)
        for typ in ("server_tool_use", "web_search_tool_result"):
            self.assertTrue(AQ.trace_of_message(NS(content=[NS(type=typ)], usage=NS(server_tool_use=None))))
        self.assertTrue(AQ.trace_of_message(NS(content=[NS(type="text", citations=[NS(url="u")])], usage=None)))
        self.assertTrue(AQ.trace_of_message(NS(content=[NS(type="text", citations=None)],
                                               usage=NS(server_tool_use=NS(web_search_requests=2)))))
        self.assertFalse(AQ.trace_of_message(message()))

    def _write_raw(self, *recs):
        with open(self.raw, "a") as f:
            for r in recs:
                f.write(json.dumps(r) + "\n")
        return self.raw

    def test_s0_trace_through_the_batch_path(self):
        sp = [s for s in AQ.build_specs(AQ.load_probes()) if s["model"]["model_id"] == "claude-fable-5-2" and s["condition"] == "S0"][:3]
        msg = NS(content=[NS(type="server_tool_use", name="web_search", input={"query": "q"}), NS(type="text", text="a", citations=None)],
                 stop_reason="end_turn", model="claude-fable-5-2", usage=NS(input_tokens=5, output_tokens=5, server_tool_use=None))
        client = FakeClient(lambda cid, p, n: NS(type="succeeded", message=msg))
        w = AQ.make_writer(self.raw, log=lambda *a: None)
        with mock.patch.object(AQ, "DATA_DIR", self.data):
            AQ.run_anthropic_batch(sp, self.ledger(), w, client=client, poll=0, sleep=lambda s: None)
        lines = [json.loads(x) for x in self.raw.read_text().splitlines()]
        self.assertTrue(all(r["status"] == "s0_trace" and r["guard"]["s0_trace"] for r in lines))
        self.assertTrue(AQ.guard_tripped("claude-fable-5-2"))

    def test_served_mismatch_resent_once_and_five_in_a_row_pause(self):
        bad = {"text": "a", "served_model": "gemini-4-argon", "finish_reason": "STOP", "tokens_in": 5, "tokens_out": 5}
        rec = AQ._record(self.spec(), bad, "ok", None, 1, False, "a", "b", [])
        self.assertEqual(rec["status"], "served_mismatch")
        self.assertFalse(rec["guard"]["served_ok"])
        good = AQ._record(self.spec(), {**bad, "served_model": "gemini-4-carbon"}, "ok", None, 1, False, "a", "b", [])
        self.assertEqual(good["status"], "ok")
        # four in a row do not pause; the fifth does; a good answer resets the streak
        for i in range(4):
            AQ.guard_after_write(dict(rec, call_id=f"x{i}"), self.data, log=lambda *a: None)
        self.assertFalse(AQ.guard_tripped("gemini-4-carbon"))
        AQ.guard_after_write(good, self.data, log=lambda *a: None)
        for i in range(4):
            AQ.guard_after_write(dict(rec, call_id=f"y{i}"), self.data, log=lambda *a: None)
        self.assertFalse(AQ.guard_tripped("gemini-4-carbon"))
        AQ.guard_after_write(dict(rec, call_id="y4"), self.data, log=lambda *a: None)
        self.assertTrue(AQ.guard_tripped("gemini-4-carbon"))

    def test_run_collection_resends_a_served_mismatch_once(self):
        specs = [s for s in AQ.build_specs(AQ.load_probes()) if s["block"] == 0 and s["model"]["model_id"] == "gpt-6-astra"][:3]
        sent = []

        def mk(status):
            def runner(sp, ledger, write):
                for s in sp:
                    st = status(s)
                    sent.append((s["call_id"], st))
                    write({"call_id": s["call_id"], "phase": "B", "condition": "S0", "run": 1,
                           "model_requested": "gpt-6-astra", "status": st, "text": "x", "error": None,
                           "output_tokens": 1, "finish_reason": "stop", "search": None, "usage_parts": [], "cost_usd": 0.0})
                return "done"
            return runner
        first = specs[0]["call_id"]
        seen = set()

        def status(s):
            if s["call_id"] == first and first not in seen:
                seen.add(first)
                return "served_mismatch"
            return "ok"
        w = AQ.make_writer(self.raw, log=lambda *a: None)
        with mock.patch.object(AQ, "BLOCKS", AQ.BLOCKS[:1]), mock.patch.object(AQ, "BLOCK_KEYS", AQ.BLOCK_KEYS[:1]):
            st = AQ.run_collection(specs, self.ledger(), self.raw, {"batch": mk(status), "standard": mk(status)},
                                   log=lambda *a: None, write=w)
        self.assertEqual(st, "done")
        self.assertEqual([c for c, _ in sent].count(first), 2)            # re-sent once, not more
        self.assertEqual(len(AQ.done_ids(self.raw)), 3)

    def test_key_hygiene(self):
        env = {"OPENAI_API_KEY": "tkey-abcdef123456xyz789", "ANTHROPIC_API_KEY": "short", "GOOGLE_API_KEY": "AIzaFAKEFAKEFAKE1234"}
        self.assertEqual(AQ.scan_for_keys("text with tkey-abcdef123456xyz789 inside", env), ["OPENAI_API_KEY"])
        self.assertEqual(AQ.scan_for_keys("nothing here", env), [])
        self.assertEqual(AQ.scan_for_keys("short", env), [])                      # under 8 characters: not a key
        with mock.patch.dict(AQ.os.environ, env):
            w = AQ.make_writer(self.raw, log=lambda *a: None)
            with self.assertRaises(SystemExit) as cm:
                w({"call_id": "k", "status": "ok", "text": "the key is tkey-abcdef123456xyz789", "output_tokens": 1,
                   "finish_reason": "x", "cost_usd": 0.0, "condition": "S0"})
            self.assertNotIn("tkey-abc", str(cm.exception))
            self.assertFalse(self.raw.exists() and self.raw.read_text())
            f = self.data / "t6_raw_check.jsonl"
            f.write_text("clean\n")
            out = self.data / "report.json"
            rep = AQ.key_hygiene_report([f], env, out)
            self.assertEqual(rep["result"], "pass")
            f.write_text("leak tkey-abcdef123456xyz789\n")
            rep = AQ.key_hygiene_report([f], env, out)
            self.assertEqual((rep["result"], rep["files_with_a_key"]), ("FAIL", ["t6_raw_check.jsonl"]))
            self.assertNotIn("tkey-abc", out.read_text())                           # pass or fail only, never the string

    def test_lock_guard_checks_every_manifest_file(self):
        root = self.data
        (root / "a.txt").write_text("alpha")
        (root / "b.txt").write_text("beta")
        man = root / "LOCK_MANIFEST.sha256"
        man.write_text("".join(f"{hashlib.sha256((root / n).read_bytes()).hexdigest()}  {n}\n" for n in ("a.txt", "b.txt")))
        self.assertEqual(AQ.lock_guard(man, root), 2)
        (root / "b.txt").write_text("changed")
        with self.assertRaises(SystemExit) as cm:
            AQ.lock_guard(man, root)
        self.assertIn("b.txt", str(cm.exception))
        with self.assertRaises(SystemExit):
            AQ.lock_guard(root / "missing.sha256", root)

    def test_trigger_file_stops_only_that_model_until_cleared_with_a_note(self):
        with mock.patch.object(AQ, "DATA_DIR", self.data):
            AQ.guard_trip("gpt-6-astra", "test", "c1", self.data, log=lambda *a: None)
            AQ.guard_trip("gemini-4-carbon", "test", "c2", self.data, log=lambda *a: None)
            self.assertEqual(AQ.trigger_guard(), ["gemini-4-carbon", "gpt-6-astra"])      # listed, not refused
            with self.assertRaises(SystemExit):
                AQ.clear_guard("gpt-6-astra", " ", self.data)
            with self.assertRaises(SystemExit):
                AQ.clear_guard("claude-fable-5-2", "note", self.data)                      # no trigger file for that model
            q = AQ.clear_guard("gpt-6-astra", "Pablo, test", self.data)
            self.assertTrue(q.exists() and not AQ.trigger_path("gpt-6-astra", self.data).exists())
            self.assertTrue(AQ.trigger_path("gemini-4-carbon", self.data).exists())        # only the named model restarts
            self.assertEqual(AQ.trigger_guard(), ["gemini-4-carbon"])
            AQ.clear_guard("gemini-4-carbon", "Pablo, test", self.data)
            self.assertEqual(AQ.trigger_guard(), [])
        AQ.GUARD.reset()

    def test_collect_guard_order(self):
        """Guards run in a fixed order; each refusal comes before the next guard (and before any network call)."""
        order = []

        def mark(name, rv=None, exit_=False):
            def f(*a, **k):
                order.append(name)
                if exit_:
                    sys.exit("stop at " + name)
                return rv
            return f
        with mock.patch.object(AQ, "other_collection_guard", mark("other")), mock.patch.object(AQ, "trigger_guard", mark("trigger")), \
                mock.patch.object(AQ, "MODELS_REVERIFIED", True), mock.patch.object(AQ, "window_open_guard", mark("window")), \
                mock.patch.object(AQ, "availability_guard", mark("availability", [])), \
                mock.patch.object(AQ, "prereg_guard", mark("prereg", "abc")), \
                mock.patch.object(AQ, "lock_guard", mark("lock", exit_=True)), \
                mock.patch.object(AQ, "require_keys", side_effect=AssertionError("must not be reached")):
            with self.assertRaises(SystemExit) as cm:
                AQ.collect()
        self.assertEqual(order, ["other", "trigger", "window", "availability", "prereg", "lock"])
        self.assertIn("stop at lock", str(cm.exception))

    def test_carbon_record_cost_counts_thinking_tokens(self):
        """N17: Google bills thinking tokens as output; a Carbon record with thinking tokens costs them at $20 per million."""
        out = {"text": "a", "served_model": "gemini-4-carbon", "finish_reason": "STOP", "tokens_in": 1000, "tokens_out": 200,
               "tokens_thought": 800, "billed_searches": 0}
        rec = AQ._record(self.spec(), out, "ok", None, 1, False, "2027-02-12T07:00:00+00:00", "b",
                         [AQ._part(out, "standard", "S0")])
        self.assertAlmostEqual(rec["cost_usd"], (1000 * 4 + (200 + 800) * 20) / 1e6, places=12)

    def test_the_lock_tag_is_one_constant(self):
        import score_v0_47 as SC
        self.assertEqual(SC.PREREG_TAG, AQ.PREREG_TAG)
        self.assertEqual(AQ.PREREG_TAG, "v0.47-prereg-r5")


if __name__ == "__main__":
    unittest.main(verbosity=1)

#!/usr/bin/env python3
"""Tests (r4) for the lock-day files of t6: lock manifest and upload scan, anchor writer, availability writer, ping (stubbed),
scaffold, code driver, vendor-terms script, S-Q wrapper, cost reproduction. No network, no model call; temporary directories only."""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace as NS
from unittest import mock
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCR = HERE.parent
ROOT = HERE.parents[3]
TREE = HERE.parents[1]                  # osf/t6_draft in the draft, osf/v47 at the lock: these tests read the tree they sit in (S2)
DRAFT = ROOT / "osf/t6_draft"            # the scaffold's source, which stays in the repository
D = TREE
IN_DRAFT = TREE.name == "t6_draft"
PREREG_DIR = TREE / ("v47_tree/prereg" if IN_DRAFT else "prereg")           # where the deposited prereg files sit
LOCK_STEPS = TREE / ("LOCK_STEPS.md" if IN_DRAFT else "prereg/LOCK_STEPS.md")
PREREG_TEXT = TREE / ("prereg/PRE_REGISTRATION_t6_r5.md" if IN_DRAFT else "prereg/PRE_REGISTRATION_v0_47.md")
sys.path.insert(0, str(SCR))
sys.path.insert(0, str(D / "lock"))
sys.path.insert(0, str(D / "sensitivity"))
import acquire_v0_47 as AQ              # noqa: E402
import lock_manifest_v0_47 as LM        # noqa: E402
import gpt63_interface_ping_v0_47 as PG  # noqa: E402
import scaffold_v0_47 as SF             # noqa: E402
import write_availability_v0_47 as WA   # noqa: E402
import set_models_reverified_v0_47 as SM  # noqa: E402
import write_completion_v0_47 as WC     # noqa: E402
import carry_grounding_v0_47 as CG   # noqa: E402
import record_approval_v0_47 as RA   # noqa: E402

PY = sys.executable
_ENV = {k: v for k, v in os.environ.items() if not k.endswith("_API_KEY")}


def run(args, env=None, cwd=None):
    return subprocess.run([PY, *map(str, args)], capture_output=True, text=True, env={**_ENV, **(env or {})}, cwd=cwd, timeout=120)


class TestUploadScan(unittest.TestCase):
    def folder(self, files):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        for name, text in files.items():
            p = Path(t.name) / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        return t.name

    def test_clean_folder_is_clean(self):
        d = self.folder({"PRE_REGISTRATION_v0_47.md": "Design text. " + LM._EMPLOYER + " appears only in this file.\n",
                         "CHANGES_r3_r4.md": "Changes listed.\n", "x.json": "{}"})
        self.assertEqual(LM.upload_problems(d), [])

    def test_each_rule_fires(self):
        cases = {
            "DESIGN_NOTES.md": "x",
            "vendor_pages/a.txt": "x",
            "page.html": "<p>x</p>",
            "a.md": "see " + "v0." + "38 here",
            "b.md": "see " + "v0." + "39 here",
            "c.md": "at " + "/" + "Users" + "/someone/file",
            "d.md": "the " + "control" + " chat said",
            "e.md": "lane W" + "52 wrote",
            "f.md": "the runner did",
            "g.md": "employer " + LM._EMPLOYER,
            "h.txt": "OPENAI_API_KEY=" + "abcdefghijklmnop1234",
            "i.txt": "token sk-" + "a" * 24,
        }
        for name, text in cases.items():
            d = self.folder({name: text})
            hits = LM.upload_problems(d)
            self.assertTrue(hits, f"{name} not flagged")
            for secret in ("abcdefghijklmnop", "someone", "aaaaaaaa"):
                self.assertTrue(all(secret not in h for h in hits), "a hit repeats the matched text")

    def test_cli_exit_codes(self):
        bad = self.folder({"a.md": "the " + "control" + " chat said"})
        good = self.folder({"a.md": "fine"})
        self.assertEqual(run([SCR / "lock_manifest_v0_47.py", "--check-upload", bad]).returncode, 1)
        self.assertEqual(run([SCR / "lock_manifest_v0_47.py", "--check-upload", good]).returncode, 0)

    def test_data_mode_relaxes_two_rules_for_raw_answer_files(self):
        emp = {"t6_raw.jsonl": '{"answer": "I work with ' + LM._EMPLOYER + ' phones"}\n'}
        path = {"t6_raw.jsonl": '{"answer": "see ' + "/" + "home" + '/user/x"}\n'}
        for files in (emp, path):
            d = self.folder(files)
            self.assertTrue(LM.upload_problems(d), "normal mode must refuse")
            self.assertEqual(LM.upload_problems(d, data_mode=True), [])
        d = self.folder(emp)
        self.assertEqual(run([SCR / "lock_manifest_v0_47.py", "--check-upload", d]).returncode, 1)
        self.assertEqual(run([SCR / "lock_manifest_v0_47.py", "--check-upload", d, "--data-mode"]).returncode, 0)

    def test_data_mode_is_for_raw_answer_files_only(self):
        d = self.folder({"t6_completion.json": "employer " + LM._EMPLOYER, "notes.md": "at " + "/" + "home" + "/x"})
        self.assertEqual(len(LM.upload_problems(d, data_mode=True)), 2)

    def test_data_mode_keeps_the_other_rules(self):
        cases = {
            "key": '{"a": "token sk-' + "a" * 24 + '"}\n',
            "held": '{"a": "see ' + "v0." + '38 here"}\n',
            "own_home": '{"a": "at ' + LM._OWN_HOME + '/file"}\n',
        }
        for name, text in cases.items():
            d = self.folder({"t6_raw.jsonl": text})
            for mode in (False, True):
                hits = LM.upload_problems(d, data_mode=mode)
                self.assertTrue(hits, f"{name} not flagged (data_mode={mode})")
                self.assertTrue(all("aaaaaaaa" not in h for h in hits))

    def test_manifest_needs_the_vendor_terms_record(self):
        with tempfile.TemporaryDirectory() as t:
            v = Path(t)
            (v / "prereg").mkdir()
            (v / LM.PING).write_text("{}")
            with mock.patch.object(LM, "V47", v):
                with self.assertRaises(SystemExit) as cm:
                    LM.build()
            self.assertIn("vendor-terms", str(cm.exception))

    def test_manifest_needs_the_ping_record(self):
        self.assertTrue(str(LM.PING).endswith("gpt63_interface_ping_v0_47.json"))
        self.assertEqual(LM.LOCK_TAG, AQ.PREREG_TAG)

    def test_dependency_paths_exist(self):
        for line in (SCR / "dependencies_v0_47.txt").read_text().splitlines():
            if line.strip() and not line.startswith("#"):
                self.assertTrue((ROOT / line.strip()).exists(), line)
        held = re.compile("v" + "0?[._]?" + "3[89]")           # assembled: no held-study label or file name is written here
        self.assertEqual([l for l in (SCR / "dependencies_v0_47.txt").read_text().splitlines() if held.search(l)], [])

    def test_manifest_lists_the_lock_helpers(self):
        """S1: osf/v47/lock is in files(), so the anchor and the lock guard hash the helpers."""
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            v = root / "osf/v47"
            for rel in ("prereg/a.md", "lock/x.py", "scripts/y.py", "sensitivity/z.py", "scripts/fork_parts/p.txt"):
                (v / rel).parent.mkdir(parents=True, exist_ok=True)
                (v / rel).write_text("x")
            (v / "lock/__pycache__").mkdir()
            (v / "lock/__pycache__/x.pyc").write_text("x")
            with mock.patch.object(LM, "V47", v), mock.patch.object(LM, "ROOT", root), \
                    mock.patch.object(LM, "DEPS_FILE", v / "scripts/none.txt"):
                got = LM.files()
        self.assertIn("osf/v47/lock/x.py", got)
        self.assertFalse([g for g in got if "__pycache__" in g])
        for rel in ("prereg/a.md", "scripts/y.py", "sensitivity/z.py", "scripts/fork_parts/p.txt"):
            self.assertIn("osf/v47/" + rel, got)


class TestAnchor(unittest.TestCase):
    def test_tag_constant_matches_acquire(self):
        import re
        src = (D / "lock/write_anchor_v0_47.py").read_text()
        self.assertEqual(re.search(r'^TAG = "([^"]+)"', src, re.M).group(1), AQ.PREREG_TAG)
        self.assertIn("2d36735d512cf9e13b74010ba5a7f655fc7de0bc", src)

    def test_ref_needs_dry_run(self):
        r = run([D / "lock/write_anchor_v0_47.py", "--ref", "HEAD"])
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("--dry-run", r.stderr)

    def test_refuses_when_raw_exists(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "osf/v47/data").mkdir(parents=True)
            (Path(t) / "osf/v47/data/t6_raw.jsonl").write_text("{}\n")
            r = run([D / "lock/write_anchor_v0_47.py", "--dry-run"], env={"AIAS_ROOT": t})
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("must precede every t6 call", r.stderr)


class TestAvailabilityWriter(unittest.TestCase):
    ALL = {m: True for m in WA.ALL}
    PG = {m: f"https://vendor.example/{m}" for m in WA.ALL}
    QT = {m: "listed as available" for m in WA.ALL}
    ML = {a: True for a in WA.ACCOUNTS}

    def build(self, st, origin, **kw):
        return WA.build(st, origin=origin, pages=kw.pop("pages", self.PG), quotes=kw.pop("quotes", self.QT),
                        models_list=kw.pop("models_list", self.ML), **kw)

    def test_every_model_needs_a_page_and_a_quote(self):
        for kw in ({"pages": {}}, {"quotes": {}}, {"quotes": dict(self.QT, **{"gpt-6-astra": ""})}):
            with self.assertRaises(SystemExit):
                self.build(self.ALL, lambda: ["v1.34-prereg-r1"], **kw)
        rec = self.build(self.ALL, lambda: ["v1.34-prereg-r1"])
        self.assertEqual(rec["models"]["gpt-6-astra"]["page_url"], "https://vendor.example/gpt-6-astra")
        self.assertEqual(rec["models"]["gpt-6-astra"]["quoted_status"], "listed as available")

    def test_models_list_request_of_each_account_is_recorded(self):
        """N9: the free models-list request is a field of the record, required for the three accounts."""
        rec = self.build(self.ALL, lambda: [], models_list={"anthropic": True, "openai": True, "google": False})
        self.assertEqual(rec["models_list_checked"], {"anthropic": True, "openai": True, "google": False})
        with self.assertRaises(SystemExit) as cm:
            self.build(self.ALL, lambda: [], models_list={"anthropic": True})
        self.assertIn("openai", str(cm.exception))

    def test_record_only_field_false_is_written(self):
        rec = self.build(self.ALL, lambda: [], now="2027-02-11T10:00:00Z")
        self.assertIs(rec["v1_34_prereg"]["on_origin"], False)
        self.assertEqual(rec["v1_34_prereg"]["tags_found"], [])
        self.assertIsNone(rec["v1_34_prereg"]["tag"])
        self.assertTrue(rec["pass"])

    def test_every_tag_found_is_recorded(self):
        rec = self.build(self.ALL, lambda: ["v1.34-prereg-r1", "v1.34-prereg-r3"])
        f = rec["v1_34_prereg"]
        self.assertEqual((f["tags_found"], f["tag"], f["on_origin"]), (["v1.34-prereg-r1", "v1.34-prereg-r3"], "v1.34-prereg-r3", True))
        self.assertEqual(f["pattern"], "refs/tags/v1.34-prereg-r*")

    def test_the_writer_uses_the_acquisition_scripts_matching_function_and_pattern(self):
        self.assertIs(WA.AQ.match_v1_34_tags, AQ.match_v1_34_tags)
        out = "aaa\trefs/tags/v1.34-prereg-r2\nbbb\trefs/tags/v1.34-prereg-r2^{}\nccc\trefs/tags/v1.35-prereg-r1\n"
        with mock.patch.object(WA.subprocess, "run", return_value=NS(returncode=0, stdout=out)) as m:
            self.assertEqual(WA.tags_on_origin(), ["v1.34-prereg-r2"])
        self.assertIn("refs/tags/v1.34-prereg-r*", m.call_args[0][0])
        with mock.patch.object(WA.subprocess, "run", return_value=NS(returncode=2, stdout="")):
            self.assertIsNone(WA.tags_on_origin())
        self.assertNotIn("--v1-34-tag", Path(WA.__file__).read_text().split('"""')[1].split("Usage:")[1])

    def test_n3_missing_fails_pass(self):
        st = dict(self.ALL, **{"gemini-4-carbon": False})
        self.assertFalse(self.build(st, lambda: ["v1.34-prereg-r1"])["pass"])

    def test_every_model_must_be_stated(self):
        with self.assertRaises(SystemExit):
            self.build({"gpt-6-astra": True}, lambda: ["v1.34-prereg-r1"])

    def test_origin_failure_refuses(self):
        with self.assertRaises(SystemExit):
            self.build(self.ALL, lambda: None)

    def test_record_is_accepted_by_the_acquire_guard(self):
        for tags in ([], ["v1.34-prereg-r2"]):
            rec = self.build(self.ALL, lambda: tags)
            with tempfile.TemporaryDirectory() as t:
                p = Path(t) / "a.json"
                p.write_text(json.dumps(rec))
                logs = []
                dropped = AQ.availability_guard(p, log=logs.append, origin_check=lambda: [])
                self.assertEqual(dropped, [])
                self.assertTrue(any("record only" in l for l in logs))


class FakeModels:
    def __init__(self, ids):
        self.ids = ids

    def list(self):
        return [type("M", (), {"id": i})() for i in self.ids]


class FakeClient:
    def __init__(self, ids):
        self.models = FakeModels(ids)


def fake_out(served="gpt-6.3-astra", trace=False):
    return {"text": "ready", "served_model": served, "finish_reason": "completed", "tokens_in": 20, "tokens_out": 30,
            "tokens_thought": 25, "billed_searches": 0, "tool_trace": [] if not trace else [{"type": "web_search_call"}],
            "usage": {"input_tokens": 20, "output_tokens": 30}}


class TestPing(unittest.TestCase):
    def test_plan_is_capped(self):
        p = PG.plan()
        self.assertLessEqual(p["worst_case_total_usd"], PG.CAP_USD)
        self.assertLessEqual(p["pings"], 3)
        self.assertEqual(PG.MODEL, "gpt-6.3-astra")

    def test_stub_run_writes_a_record_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as t:
            rec = Path(t) / "ping.json"
            res = PG.run(FakeClient(["gpt-6.3-astra", "gpt-6-astra"]), lambda *a, **k: fake_out(), rec, log=lambda *_: None)
            self.assertTrue(rec.exists())
            self.assertTrue(res["models_list"]["model_listed"])
            self.assertEqual(len(res["pings"]), PG.plan()["pings"])
            self.assertLessEqual(res["total_cost_usd"], PG.CAP_USD)
            self.assertTrue(res["verdict"]["served_as_requested"])
            self.assertNotIn("sk-", rec.read_text())
            with self.assertRaises(SystemExit):
                PG.run(FakeClient(["gpt-6.3-astra"]), lambda *a, **k: fake_out(), rec, log=lambda *_: None)

    def test_not_listed_sends_no_ping(self):
        calls = []
        with tempfile.TemporaryDirectory() as t:
            res = PG.run(FakeClient(["gpt-6-astra"]), lambda *a, **k: calls.append(1) or fake_out(), Path(t) / "p.json", log=lambda *_: None)
        self.assertEqual(calls, [])
        self.assertFalse(res["verdict"]["all_of_it"])

    def test_served_other_model_is_flagged(self):
        with tempfile.TemporaryDirectory() as t:
            res = PG.run(FakeClient(["gpt-6.3-astra"]), lambda *a, **k: fake_out(served="gpt-6-astra"), Path(t) / "p.json", log=lambda *_: None)
        self.assertFalse(res["verdict"]["served_as_requested"])

    def test_error_stops_and_is_recorded(self):
        def boom(*a, **k):
            raise RuntimeError("x")
        with tempfile.TemporaryDirectory() as t:
            res = PG.run(FakeClient(["gpt-6.3-astra"]), boom, Path(t) / "p.json", log=lambda *_: None)
        self.assertEqual(res["stopped"], "error")
        self.assertEqual(len(res["pings"]), 1)

    def test_main_needs_a_key_for_run(self):
        r = run([SCR / "gpt63_interface_ping_v0_47.py", "--run"])
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("OPENAI_API_KEY", r.stderr)


class TestModelsSetter(unittest.TestCase):
    SRC = ("x = 1\n# >>> MODELS_BLOCK (note)\nMODELS_VERIFIED_ON = {}\nMODELS_REVERIFIED = False\nMODELS_TODO = (\"TODO\")\n"
           "# <<< MODELS_BLOCK\ny = 2\n")

    def test_apply_sets_true_with_date_and_pages(self):
        out = SM.apply(self.SRC, "2027-02-05", "vendor model pages A; B; deprecation page C")
        self.assertIn("MODELS_REVERIFIED = True", out)
        self.assertIn('"others": "2027-02-05"', out)
        self.assertIn("DONE:", out)
        self.assertIn("vendor model pages A", out)
        self.assertTrue(out.startswith("x = 1\n") and out.endswith("y = 2\n"))
        compile(out.replace("# >>>", "#").replace("# <<<", "#"), "x", "exec")

    def test_apply_refuses_bad_input(self):
        for date, pages in (("5 Feb", "long enough page list"), ("2027-02-05", "short")):
            with self.assertRaises(SystemExit):
                SM.apply(self.SRC, date, pages)
        with self.assertRaises(SystemExit):
            SM.apply("no markers", "2027-02-05", "long enough page list")

    def test_the_real_fork_source_has_one_block_and_applies(self):
        text = (SCR / "_fork_v0_47.py").read_text()
        out = SM.apply(text, "2027-02-05", "the vendors' model pages; the deprecation pages")
        self.assertEqual(out.count("# >>> MODELS_BLOCK"), 1)


import budget_v0_47 as BG_      # noqa: E402
BG_JR = BG_.JUDGE_RESERVE_USD


class TestCompletionRecord(unittest.TestCase):
    def test_record_from_a_raw_file(self):
        with tempfile.TemporaryDirectory() as t:
            raw = Path(t) / "t6_raw.jsonl"
            rows = [{"call_id": f"c{i}", "model_requested": "m1", "status": "ok", "text": "x", "error": None, "input_tokens": 100, "output_tokens": 50,
                     "started_utc": f"2027-02-12T06:0{i}:00Z", "finished_utc": f"2027-02-12T06:0{i}:30Z"} for i in range(4)]
            raw.write_text("\n".join(json.dumps(r) for r in rows) + "\n")
            (Path(t) / "t6_guard_m2.json").write_text("{}")
            rec = WC.build_record(raw, Path(t) / "state.json", "v0.47-acquisition-locked", {"m1": 4, "m2": 4}, 8, now="2027-02-14T00:00:00Z")
            self.assertEqual(rec["raw"]["lines"], 4)
            self.assertEqual(rec["raw"]["sha256"], hashlib.sha256(raw.read_bytes()).hexdigest())
            self.assertEqual(rec["first_call_started_utc"], "2027-02-12T06:00:00Z")
            self.assertEqual(rec["last_call_finished_utc"], "2027-02-12T06:03:30Z")
            self.assertEqual(rec["answered_by_model"], {"m1": 4})
            self.assertEqual(rec["models_with_guard_trigger"], ["m2"])
            self.assertEqual(rec["models_below_90_percent_answered"], ["m2"])
            self.assertEqual(rec["spend_usd"], 0.0)               # unknown model ids cost nothing in the ledger
            self.assertAlmostEqual(rec["spend_with_judge_reserve_usd"], BG_JR, places=6)

    def test_a_stopped_model_carries_its_trigger_and_its_unanswered_calls(self):
        """S8: reason, call ID and time of each trigger, the IDs of the calls the model did not answer, cleared triggers with their
        note, and the citation of the start-of-collection check of study v1.34's tag."""
        with tempfile.TemporaryDirectory() as t:
            raw = Path(t) / "t6_raw.jsonl"
            rows = [{"call_id": c, "model_requested": m, "status": "ok", "text": "x", "error": None, "input_tokens": 1, "output_tokens": 1,
                     "started_utc": "2027-02-12T06:00:00Z", "finished_utc": "2027-02-12T06:00:30Z"}
                    for c, m in (("a1", "m1"), ("a2", "m1"), ("b1", "m2"))]
            raw.write_text("\n".join(json.dumps(r) for r in rows) + "\n")
            (Path(t) / "t6_guard_m2.json").write_text(json.dumps({"model": "m2", "reason": "empty answer at the length limit",
                                                                   "call_id": "b2", "utc": "2027-02-12T07:00:00+00:00"}))
            (Path(t) / "t6_guard_cleared_m3_20270212T080000.json").write_text(json.dumps(
                {"model": "m3", "reason": "served-ID streak", "call_id": "c1", "utc": "2027-02-12T06:30:00+00:00",
                 "cleared_utc": "2027-02-12T08:00:00+00:00", "note": "restarted by the pre-registrant"}))
            (Path(t) / "t6_v1_34_start_check_v0_47.json").write_text(json.dumps(
                {"pattern": "p", "checks": [{"utc": "2027-02-12T05:59:00+00:00", "tags_found": ["v1.34-prereg-r2"], "on_origin": True}]}))
            ids = {"m1": ["a1", "a2"], "m2": ["b1", "b2", "b3"]}
            rec = WC.build_record(raw, Path(t) / "state.json", "v0.47-acquisition-locked", {"m1": 2, "m2": 3}, 5,
                                  now="2027-02-14T00:00:00Z", expected_ids_by_model=ids)
            st = rec["guard_stops"]["m2"]
            self.assertEqual((st["reason"], st["call_id"], st["utc"]), ("empty answer at the length limit", "b2", "2027-02-12T07:00:00+00:00"))
            self.assertEqual(st["unanswered_call_ids"], ["b2", "b3"])
            self.assertEqual(st["unanswered_calls"], 2)
            self.assertNotIn("m1", rec["guard_stops"])
            self.assertEqual(rec["guard_triggers_cleared"][0]["note"], "restarted by the pre-registrant")
            self.assertEqual(rec["v1_34_start_check"]["first_check"]["tags_found"], ["v1.34-prereg-r2"])
            self.assertEqual(len(rec["v1_34_start_check"]["sha256"]), 64)
            self.assertEqual(rec["models_with_guard_trigger"], ["m2"])
        with tempfile.TemporaryDirectory() as t:                      # no trigger and no start check: empty, not a failure
            raw = Path(t) / "t6_raw.jsonl"
            raw.write_text(json.dumps({"call_id": "a1", "model_requested": "m1", "status": "ok", "text": "x", "error": None,
                                       "input_tokens": 1, "output_tokens": 1}) + "\n")
            rec = WC.build_record(raw, Path(t) / "state.json", "t", {"m1": 1}, 1, now="n")
            self.assertEqual((rec["guard_stops"], rec["guard_triggers_cleared"], rec["v1_34_start_check"]), ({}, [], None))

    def test_refuses_without_raw_and_writes_once(self):
        with self.assertRaises(SystemExit):
            WC.build_record("/nonexistent/raw.jsonl", "/nonexistent/s.json", "t", {}, 0)
        self.assertEqual(WC.OUT.name, "t6_completion_v0_47.json")
        self.assertIn("refuse", Path(WC.__file__).read_text().lower())


class TestCompletionTag(unittest.TestCase):
    """S8: the completion record compares the local tag's commit with origin's peeled commit."""

    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        t = Path(self.t.name)
        self.g = lambda *a, cwd=None: subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True)
        self.g("init", "-q", "--bare", str(t / "origin.git"))
        self.g("clone", "-q", str(t / "origin.git"), str(t / "w"))
        self.w = t / "w"
        for k, v in (("user.email", "a@b"), ("user.name", "t")):
            self.g("config", k, v, cwd=self.w)
        (self.w / "f.txt").write_text("1")
        self.g("add", "-A", cwd=self.w)
        self.g("commit", "-q", "-m", "one", cwd=self.w)

    def head(self):
        return self.g("rev-parse", "HEAD", cwd=self.w).stdout.strip()

    def test_equal_commits_are_recorded(self):
        self.g("tag", "-a", WC.ACQ_TAG, "-m", "x", cwd=self.w)
        self.g("push", "-q", "origin", WC.ACQ_TAG, cwd=self.w)
        f = WC.tag_facts(root=self.w)
        self.assertEqual((f["commit"], f["origin_commit"], f["on_origin"]), (self.head(), self.head(), True))

    def test_a_tag_moved_locally_after_the_push_is_refused(self):
        self.g("tag", "-a", WC.ACQ_TAG, "-m", "x", cwd=self.w)
        self.g("push", "-q", "origin", WC.ACQ_TAG, cwd=self.w)
        (self.w / "f.txt").write_text("2")
        self.g("commit", "-q", "-am", "two", cwd=self.w)
        self.g("tag", "-f", "-a", WC.ACQ_TAG, "-m", "moved", cwd=self.w)
        with self.assertRaises(SystemExit) as cm:
            WC.tag_facts(root=self.w)
        self.assertIn("locally", str(cm.exception))
        self.assertIn("origin", str(cm.exception))

    def test_a_local_only_tag_is_refused(self):
        self.g("tag", "-a", WC.ACQ_TAG, "-m", "x", cwd=self.w)
        with self.assertRaises(SystemExit) as cm:
            WC.tag_facts(root=self.w)
        self.assertIn("not on origin", str(cm.exception))


class TestGroundingCarry(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        t = Path(self.t.name)
        g = lambda *a, cwd=None: subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True)
        g("init", "-q", "--bare", str(t / "origin.git"))
        g("clone", "-q", str(t / "origin.git"), str(t / "w"))
        self.w = t / "w"
        for k, v in (("user.email", "a@b"), ("user.name", "t")):
            g("config", k, v, cwd=self.w)
        (self.w / "osf/methodology/v1_22/outputs/stage2").mkdir(parents=True)          # the layout of study v1.22's own scorer
        self.body = json.dumps({"verdict": "CONFIRMED", "t6_panel": ["claude-fable-5-2", "gpt-6-astra"]}).encode()
        (self.w / "osf/methodology/v1_22/outputs/stage2/v122_stage2.json").write_bytes(self.body)
        g("add", "-A", cwd=self.w)
        g("commit", "-q", "-m", "stage2", cwd=self.w)
        self.g = g
        self.file = t / "v122_stage2.json"
        self.file.write_bytes(self.body)

    def tag_and_push(self):
        self.g("tag", "-a", "v1.22-stage2-scored", "-m", "x", cwd=self.w)
        self.g("push", "-q", "origin", "v1.22-stage2-scored", cwd=self.w)

    def test_refuses_without_the_tag_on_origin(self):
        self.g("tag", "-a", "v1.22-stage2-scored", "-m", "x", cwd=self.w)                  # local only
        with self.assertRaises(SystemExit) as cm:
            CG.build_record(self.file, root=self.w)
        self.assertIn("not on origin", str(cm.exception))

    def test_writes_the_record_with_the_label_when_the_file_equals_the_commit(self):
        self.tag_and_push()
        head = self.g("rev-parse", "HEAD", cwd=self.w).stdout if False else subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=self.w, capture_output=True, text=True).stdout.strip()
        rec = CG.build_record(self.file, root=self.w, now="2027-03-01T00:00:00Z",
                              label_fn=lambda o: "reduced panel at t6" if len(o["t6_panel"]) == 2 else None)
        self.assertEqual(rec["commit"], head)
        self.assertEqual(rec["tag"], "v1.22-stage2-scored")
        self.assertEqual(rec["sha256"], hashlib.sha256(self.body).hexdigest())
        self.assertEqual(rec["panel_label"], "reduced panel at t6")
        self.assertEqual(rec["verdict"], "CARRIED")

    def test_the_default_path_is_the_real_v122_layout(self):
        """B1: study v1.22's scorer writes outputs/stage2/v122_stage2.json under its study folder; step 15 needs no path option."""
        self.assertEqual(CG.PATH_IN_REPO, "osf/methodology/v1_22/outputs/stage2/v122_stage2.json")
        self.tag_and_push()
        rec = CG.build_record(self.file, root=self.w)                  # no path_in_repo given
        self.assertEqual(rec["path_in_repo"], "osf/methodology/v1_22/outputs/stage2/v122_stage2.json")
        self.assertEqual(rec["verdict"], "CARRIED")
        self.assertIn("osf/methodology/v1_22/outputs/stage2/v122_stage2.json", Path(CG.__file__).read_text().split('"""')[1])

    def test_a_missing_stage2_file_gives_a_refused_line_and_no_traceback(self):
        with tempfile.TemporaryDirectory() as t:
            r = run([D / "lock/carry_grounding_v0_47.py", "--stage2-file", Path(t) / "v122_stage2.json"], env={"AIAS_ROOT": t})
        self.assertEqual(r.returncode, 1)
        self.assertIn("REFUSED", r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        with self.assertRaises(SystemExit) as cm:
            CG.build_record(Path(self.t.name) / "nope" / "v122_stage2.json", root=self.w)
        self.assertIn("does not exist", str(cm.exception))

    def test_the_tag_name_is_the_one_in_the_text_and_the_steps(self):
        self.assertEqual(CG.TAG, "v1.22-stage2-scored")
        for f in (PREREG_TEXT, LOCK_STEPS):
            self.assertIn("v1.22-stage2-scored", f.read_text(encoding="utf-8"))
            self.assertIn("osf/methodology/v1_22/outputs/stage2/v122_stage2.json", f.read_text(encoding="utf-8"))

    def test_scorer_label_is_used_by_default(self):
        self.tag_and_push()
        rec = CG.build_record(self.file, root=self.w)
        self.assertIn("reduced panel at t6", rec["panel_label"])

    def test_refuses_a_file_that_differs_or_has_another_name(self):
        self.tag_and_push()
        self.file.write_bytes(self.body + b" ")
        with self.assertRaises(SystemExit) as cm:
            CG.build_record(self.file, root=self.w)
        self.assertIn("differs", str(cm.exception))
        other = Path(self.t.name) / "other.json"
        other.write_bytes(self.body)
        with self.assertRaises(SystemExit):
            CG.build_record(other, root=self.w)

    def test_written_once(self):
        src = Path(CG.__file__).read_text()
        self.assertIn("the carry is written once", src)
        self.assertEqual(CG.OUT.name, "v47_grounding_carried.json")


class TestApprovalWriter(unittest.TestCase):
    def test_records_once_before_the_first_call(self):
        with tempfile.TemporaryDirectory() as t:
            raw, st = Path(t) / "raw.jsonl", Path(t) / "state.json"
            ap = RA.record(raw, st)
            self.assertIn("D7", ap["past_80"]["note"])
            self.assertEqual(json.loads(st.read_text())["approvals"]["past_80"]["note"], RA.NOTE)
            self.assertNotIn("projection", json.loads(st.read_text())["approvals"])      # the projection pause stays unapproved
            with self.assertRaises(SystemExit):
                RA.record(raw, st)                                                        # once

    def test_refuses_an_unreadable_budget_state_and_leaves_it_alone(self):
        with tempfile.TemporaryDirectory() as t:
            raw, st = Path(t) / "raw.jsonl", Path(t) / "state.json"
            st.write_text("{not json")
            with self.assertRaises(SystemExit) as cm:
                RA.record(raw, st)
            self.assertIn("not valid JSON", str(cm.exception))
            self.assertEqual(st.read_text(), "{not json")                                # not overwritten
            with self.assertRaises(SystemExit):
                RA.record(raw, st, dry_run=True)

    def test_the_note_says_the_approval_covers_the_80_line_wherever_it_falls(self):
        self.assertIn("wherever it falls", RA.NOTE)
        self.assertIn("D7", RA.NOTE)

    def test_refuses_after_the_first_call_and_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as t:
            raw, st = Path(t) / "raw.jsonl", Path(t) / "state.json"
            RA.record(raw, st, dry_run=True)
            self.assertFalse(st.exists())
            raw.write_text('{"call_id": "c"}\n')
            with self.assertRaises(SystemExit) as cm:
                RA.record(raw, st)
            self.assertIn("first call", str(cm.exception))
            self.assertFalse(st.exists())


class TestScaffold(unittest.TestCase):
    def test_plan_has_no_excluded_or_duplicate_files(self):
        pl = SF.plan()
        names = [s.name for s, _ in pl]
        for c in ("r0_r1", "r1_r2", "r2_r3", "r3_r4", "r4_r5"):                  # N10: all five CHANGES files are deposited
            self.assertIn(f"CHANGES_{c}.md", names)
        self.assertNotIn("cost_t6_draft.py", names)
        self.assertNotIn("cost_t6_r2.py", names)
        self.assertEqual(len({d for _, d in pl}), len(pl))
        dests = {d.relative_to(ROOT).as_posix() for _, d in pl}
        for need in ("osf/v47/scripts/acquire_v0_47.py", "osf/v47/scripts/score_v0_47.py", "osf/v47/scripts/code_t6_v0_47.py",
                     "osf/v47/scripts/lock_manifest_v0_47.py", "osf/v47/scripts/dependencies_v0_47.txt",
                     "osf/v47/lock/write_anchor_v0_47.py", "osf/v47/lock/osf_verify_v0_47.py", "osf/v47/lock/status_v0_47.py",
                     "osf/v47/lock/write_availability_v0_47.py", "osf/v47/sensitivity/quotes_v0_47.py",
                     "osf/v47/prereg/probes_v0_47.jsonl", "osf/v47/prereg/cost_estimate_t6_r4.json",
                     "osf/v47/prereg/LOCK_STEPS.md", "osf/v47/prereg/CHANGES_r0_r1.md", "osf/v47/prereg/CHANGES_r1_r2.md", "osf/v47/lock/set_models_reverified_v0_47.py",
                     "osf/v47/lock/write_completion_v0_47.py", "osf/v47/lock/carry_grounding_v0_47.py", "osf/v47/lock/record_approval_v0_47.py",
                     "osf/v47/anchor/DEVIATIONS.md", "osf/v47/prereg/availability_template_v0_47.json",
                     "osf/v47/scripts/vendor_terms_v0_47.py"):
            self.assertIn(need, dests)

    def test_scaffold_into_a_temp_root_and_refuse_twice(self):
        with tempfile.TemporaryDirectory() as t:
            shutil_tree = Path(t) / "osf"
            import shutil
            shutil.copytree(DRAFT, Path(t) / "osf/t6_draft", ignore=shutil.ignore_patterns("__pycache__"))
            (Path(t) / "osf/t6_draft/prereg").mkdir(exist_ok=True)
            r = run([DRAFT / "scripts/scaffold_v0_47.py"], env={"AIAS_ROOT": t})
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue((Path(t) / "osf/v47/scripts/acquire_v0_47.py").exists())
            self.assertEqual(hashlib.sha256((Path(t) / "osf/v47/scripts/acquire_v0_47.py").read_bytes()).hexdigest(),
                             hashlib.sha256((DRAFT / "scripts/acquire_v0_47.py").read_bytes()).hexdigest())
            self.assertFalse((Path(t) / "osf/v47/scripts/cost_t6_r2.py").exists())
            self.assertTrue((Path(t) / "osf/v47/prereg/PRE_REGISTRATION_v0_47.md").exists())
            self.assertEqual(run([DRAFT / "scripts/scaffold_v0_47.py"], env={"AIAS_ROOT": t}).returncode, 3)
            for c in ("r0_r1", "r1_r2"):
                self.assertTrue((Path(t) / f"osf/v47/prereg/CHANGES_{c}.md").exists())

    def test_scaffolded_files_keep_the_same_depth(self):
        for sub in ("scripts", "lock", "sensitivity"):
            self.assertEqual((DRAFT / sub).relative_to(ROOT).parts[:2], ("osf", "t6_draft"))
            self.assertEqual(len((DRAFT / sub).relative_to(ROOT).parts), len(Path("osf/v47") .joinpath(sub).parts))
            self.assertEqual(len((TREE / sub).relative_to(ROOT).parts), len(Path("osf/v47") .joinpath(sub).parts))


class TestCodeDriver(unittest.TestCase):
    def test_tag_and_paths(self):
        import code_t6_v0_47 as K6
        self.assertEqual(K6.PREREG_TAG, AQ.PREREG_TAG)
        self.assertEqual(K6.JUDGE, "claude-sonnet-5-5")
        self.assertTrue(K6.J1_PATH.exists())
        self.assertTrue(K6.j1_names("claude-sonnet-5-5"))
        self.assertFalse(K6.j1_names("claude-sonnet-4-6"))

    def test_blob_pin_is_checked(self):
        import code_t6_v0_47 as K6
        ok, blob = K6.K5.coder_blob_ok()
        self.assertTrue(ok, blob)

    def test_refuses_the_real_file_before_the_lock(self):
        import code_t6_v0_47 as K6
        calls = []
        old = K6.tag_on_origin
        K6.tag_on_origin = lambda tag=K6.PREREG_TAG: calls.append(tag) or False
        real = K6.REAL_RAW
        try:
            rc = K6.main(["--code", str(real), "/tmp/never_written"])
        finally:
            K6.tag_on_origin = old
        self.assertEqual(rc, 3)
        self.assertFalse(Path("/tmp/never_written").exists())


class TestVendorTermsScript(unittest.TestCase):
    def test_pages_and_names(self):
        import vendor_terms_v0_47 as VT
        text = (SCR / "vendor_terms_v0_47.py").read_text()
        self.assertNotIn("Meta", text)
        self.assertNotIn("v64", text)
        names = [n for n, _ in VT.PAGES]
        for need in ("anthropic_commercial_terms", "anthropic_usage_policy", "openai_service_terms", "google_gemini_api_terms"):
            self.assertIn(need, names)

    def test_the_record_holds_the_model_pricing_and_deprecation_pages_of_4_3_and_4_5(self):
        import vendor_terms_v0_47 as VT
        names = [n for n, _ in VT.ALL_PAGES]
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual((len(VT.PAGES), len(VT.MODEL_PAGES), len(VT.ALL_PAGES)), (6, 14, 20))
        urls = [u for _, u in VT.ALL_PAGES]
        google = [u for u in urls if u.startswith("https://aistudio.google.com/docs/")]
        self.assertEqual(len(google), 6)
        text = PREREG_TEXT.read_text(encoding="utf-8")
        for u in google:                                   # Google's six pages are the six rows of the table in section 4.3
            self.assertIn(u, text)
        for need in ("anthropic_models_fable_5_2", "anthropic_deprecations", "anthropic_pricing", "openai_model_gpt_6_3_astra",
                     "openai_model_gpt_6_astra", "openai_models", "openai_pricing", "openai_deprecations"):
            self.assertIn(need, names)
        for u in urls:
            if "platform.claude.com" in u or "developers.openai.com" in u:
                self.assertIn(u.replace(".md", ""), text.replace(".md", ""), u)

    def test_main_writes_every_page_with_a_stub_and_no_network(self):
        import vendor_terms_v0_47 as VT
        with tempfile.TemporaryDirectory() as t, tempfile.TemporaryDirectory() as priv:
            with mock.patch.object(VT, "fetch", return_value=(200, b"page")), \
                    mock.patch.object(sys, "argv", ["x", "--out-dir", t, "--private-dir", priv]):
                self.assertEqual(VT.main(), 0)
            rows = (Path(t) / "vendor_terms_v0_47.txt").read_text().split("\n\n")[0].splitlines()[2:]
            self.assertEqual(len(rows), 20)
            self.assertTrue(all(hashlib.sha256(b"page").hexdigest() in r and "private copy, not deposited" in r for r in rows))
            self.assertEqual(len(list(Path(priv).glob("*.html"))), 20)

    def test_the_text_says_what_the_record_holds_and_step_0_writes_where_the_scaffold_copies(self):
        text = PREREG_TEXT.read_text(encoding="utf-8")
        self.assertIn("the six terms pages", text)
        self.assertIn("20 pages", text)
        steps = LOCK_STEPS.read_text(encoding="utf-8")
        self.assertIn("--out-dir osf/t6_draft/v47_tree/prereg", steps)                       # S3

    def test_refuses_private_dir_inside_repo(self):
        with tempfile.TemporaryDirectory() as t:
            r = run([SCR / "vendor_terms_v0_47.py", "--out-dir", t, "--private-dir", ROOT / "osf/t6_draft/_priv"])
            self.assertEqual(r.returncode, 2)
            self.assertIn("inside the repository", r.stderr)


class TestStatusScript(unittest.TestCase):
    def test_block_4x_lines_are_filed_under_their_own_label(self):
        """N12: the extra arms repeat the (phase, condition, run) of blocks 1 to 3; the status script files them under 4x."""
        import io
        import contextlib
        import status_v0_47 as ST
        with tempfile.TemporaryDirectory() as t:
            raw = Path(t) / "t6_raw.jsonl"
            rows = []
            for cid, model in (("c1", "claude-fable-5-2"), ("c2", "gpt-6.3-astra"), ("c3", "claude-opus-5-5")):
                rows.append({"call_id": cid, "model_requested": model, "phase": "B", "condition": "S0", "run": 1, "status": "ok",
                             "text": "x", "error": None, "served_model": model, "finish_reason": "stop", "input_tokens": 1,
                             "output_tokens": 1, "cost_usd": 0.0, "started_utc": "2027-02-12T06:00:00+00:00",
                             "finished_utc": "2027-02-12T06:00:05+00:00"})
            raw.write_text("\n".join(json.dumps(r) for r in rows) + "\n")
            out = io.StringIO()
            with mock.patch.object(AQ, "RAW_PATH", raw), mock.patch.object(AQ, "STATE_PATH", Path(t) / "state.json"), \
                    mock.patch.object(AQ, "BATCH_LOG", Path(t) / "batches.jsonl"), mock.patch.object(AQ, "process_table", return_value={}), \
                    contextlib.redirect_stdout(out), mock.patch.object(sys, "argv", ["status"]):
                ST.main()
        lines = [l.strip() for l in out.getvalue().splitlines() if l.strip().startswith("block ")]
        self.assertTrue(any(l.startswith("block 1 ") and "claude-fable-5-2" in l for l in lines), lines)
        self.assertTrue(any(l.startswith("block 4x-1 ") and "gpt-6.3-astra" in l for l in lines), lines)
        self.assertTrue(any(l.startswith("block 4x-1 ") and "claude-opus-5-5" in l for l in lines), lines)
        self.assertFalse([l for l in lines if l.startswith("block 1 ") and ("gpt-6.3-astra" in l or "claude-opus-5-5" in l)])


class TestLockDayRun(unittest.TestCase):
    def test_run_all_discovers_the_tests_next_to_itself(self):
        src = (HERE / "run_all_v0_47.py").read_text()
        self.assertIn("os.path.dirname(os.path.abspath(__file__))", src)
        self.assertNotIn('"t6_draft"', src)

    def test_the_lock_files_test_reads_the_tree_it_sits_in(self):
        self.assertEqual(TREE, HERE.parents[1])
        self.assertTrue((TREE / "lock/write_anchor_v0_47.py").exists())
        self.assertTrue(PREREG_TEXT.exists())

    def test_step_1c_checks_the_scaffold_with_an_empty_diff(self):
        steps = LOCK_STEPS.read_text(encoding="utf-8")
        self.assertIn("diff -r", steps)
        self.assertIn("osf/v47/scripts/tests/run_all_v0_47.py", steps)


class TestSQAndCost(unittest.TestCase):
    def test_sq_refuses_before_primary_run(self):
        import quotes_v0_47 as QS
        rc = QS.main(["--t4-dir", "a", "--t5-dir", "b", "--t6-dir", "c", "--j1", "d", "--availability", "e"])
        self.assertEqual(rc, 3)

    def test_sq_normalise_maps_only_the_two_quotes(self):
        import quotes_v0_47 as QS
        self.assertEqual(QS.Q.normalise("Paula’s ‘x‘ ′ é"), "Paula's 'x' ′ é")

    def test_cost_estimate_headline_matches_the_file(self):
        j = json.loads((PREREG_DIR / "cost_estimate_t6_r4.json").read_text())
        self.assertIn("commit 40628432", j["ratios"]["source"])
        d = j["designs"]["r4 t5 basis: N3 (Carbon S0 only) + extra arms, block 4x last"]
        self.assertEqual((round(d["central"], 2), round(d["high"], 2)), (79.29, 165.92))


if __name__ == "__main__":
    unittest.main()

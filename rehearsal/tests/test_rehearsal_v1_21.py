#!/usr/bin/env python3
"""Tests of the SYNTHETIC v1.21 rehearsal (rehearsal/scripts/rehearse_v1_21.py) and the paper path
(papers/v1_21/fill_paper_v1_21.py, scripts/build_paper_v1_21.py). Synthetic data and a stub judge only; no model
call. The four rehearsal cases run once (setUpClass) at 50 draws, in subprocesses given a FAKE API key that the
rehearsal must remove.

Run from the repository root:
  PYTHONDONTWRITEBYTECODE=1 ~/aias/venv/bin/python rehearsal/tests/test_rehearsal_v1_21.py
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PY = sys.executable
SCRIPT = ROOT / "rehearsal/scripts/rehearse_v1_21.py"
FILL = ROOT / "papers/v1_21/fill_paper_v1_21.py"
BUILD = ROOT / "scripts/build_paper_v1_21.py"
VOICE = Path.home() / "aias/_worktrees/_runner_tmp/voice/voice_check.py"
CASES = {"A": ("separable", "agree"), "B": ("tracks", "none"), "C": ("judge_fail", "none"), "D": ("separable", "noisy")}
FAKE_ENV = {"ANTHROPIC_API_KEY": "sk-fake-rehearsal", "OPENAI_API_KEY": "sk-fake-rehearsal", "PYTHONDONTWRITEBYTECODE": "1"}


def run(args, env_extra=None, **kw):
    env = {**os.environ, **(env_extra or {})}
    return subprocess.run([PY, *map(str, args)], cwd=ROOT, env=env, capture_output=True, text=True, **kw)


class Rehearsal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="v121_rehearsal_test_")
        cls.out = Path(cls.tmp.name)
        cls.rc, cls.rec = {}, {}
        for k, (case, labels) in CASES.items():
            r = run([SCRIPT, case, cls.out / k, "--draws", "50", "--labels", labels], FAKE_ENV)
            cls.rc[k] = (r.returncode, r.stdout[-2000:], r.stderr[-2000:])
            p = cls.out / k / "run_record_SYNTHETIC.json"
            cls.rec[k] = json.loads(p.read_text()) if p.exists() else None

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def verdicts(self, k):
        return json.loads((self.out / k / "scored/v1_21_verdicts.json").read_text())

    # --- no network, stub only ---
    def test_every_case_exits_zero_and_asserts_stub_only(self):
        for k in CASES:
            self.assertEqual(self.rc[k][0], 0, self.rc[k])
            nn = self.rec[k]["no_network"]
            self.assertTrue(nn["ASSERTED"], nn)
            self.assertEqual(nn["blocked_attempts"], [])
            self.assertEqual(nn["sdk_modules_loaded"], [])
            self.assertEqual(nn["ok_records_not_from_stub"], 0)
            self.assertGreater(nn["stub_calls_t5"], 0)

    def test_fake_api_keys_are_removed(self):
        for k in CASES:
            self.assertIn("ANTHROPIC_API_KEY", self.rec[k]["api_keys_removed_from_env"])
            self.assertIn("OPENAI_API_KEY", self.rec[k]["api_keys_removed_from_env"])
            self.assertEqual(self.rec[k]["no_network"]["api_keys_in_env_now"], [])

    def test_sdk_import_and_socket_are_blocked(self):
        code = ("import sys; sys.argv=['x']; sys.path.insert(0, %r); import rehearse_v1_21 as R\n"
                "try:\n import anthropic\n print('IMPORTED')\nexcept ImportError:\n print('IMPORT_BLOCKED')\n"
                "import socket\ntry:\n socket.create_connection(('api.anthropic.com', 443))\n print('CONNECTED')\n"
                "except RuntimeError:\n print('SOCKET_BLOCKED')\n"
                "try:\n R.J.DISPATCH['anthropic']({})\nexcept RuntimeError:\n print('DISPATCH_BLOCKED')\n"
                "print(len(R.BLOCKED))") % str(SCRIPT.parent)
        r = subprocess.run([PY, "-c", code], cwd=ROOT, capture_output=True, text=True,
                           env={**os.environ, **FAKE_ENV})
        self.assertIn("IMPORT_BLOCKED", r.stdout, r.stderr[-1500:])
        self.assertIn("SOCKET_BLOCKED", r.stdout)
        self.assertIn("DISPATCH_BLOCKED", r.stdout)
        self.assertEqual(r.stdout.strip().splitlines()[-1], "3")

    def test_refuses_output_inside_repository(self):
        r = run([SCRIPT, "separable", ROOT / "rehearsal/_should_not_exist", "--draws", "10"], FAKE_ENV)
        self.assertNotEqual(r.returncode, 0)
        self.assertFalse((ROOT / "rehearsal/_should_not_exist").exists())

    # --- judge run: batching, interruption, retries, freeze, cost lines ---
    def test_judge_run_batches_reattach_retry_and_freeze(self):
        j = self.rec["A"]["steps"]["3_judge_t5"]
        self.assertEqual((j["rc_run_1"], j["rc_run_2"], j["rc_freeze"]), (4, 0, 0))
        self.assertFalse(j["any_item_resent"])
        self.assertGreater(j["batches"], 2)
        self.assertGreater(sum(v for a, v in j["attempts_by_n"].items() if int(a) > 1), 0)   # retries happened
        fz = j["frozen"]
        self.assertEqual(fz["jobs_left"], 0)
        self.assertEqual(fz["roles"], {"J1": "claude-opus-5-5", "J2": "gpt-6.1-sol"})
        self.assertTrue(fz["dry_run"])

    def test_dry_run_reports_planning_figure_and_refuses_real_run_now(self):
        txt = self.rec["A"]["steps"]["3_judge_t5"]["dry_run_text"]
        self.assertIn("section 12 planning figure", txt)
        self.assertIn("US$7.99 at 1644 windows", txt)
        self.assertIn("REFUSED", txt)
        self.assertIn("provider SDKs imported: none", txt)

    # --- scoring: known answers ---
    def test_separable_world_passes_gate(self):
        d = self.verdicts("A")
        self.assertEqual(d["GATE"], "PASS")
        self.assertTrue(d["checks"]["Identity_S_cat_equals_S_ref"]["passes"])
        self.assertIn("SYNTHETIC", d)

    def test_tracking_world_fails_gate_on_presence(self):
        d = self.verdicts("B")
        self.assertEqual(d["VERDICTS"]["H2_t5"], "FALSIFIED")
        self.assertEqual(d["GATE"], "FAIL")
        self.assertTrue(d["CONSEQUENCE"].startswith("NOT PASS"))

    def test_judge_fail_halts_before_scoring(self):
        self.assertIn("JUDGE_FAIL above 2%", self.rec["C"]["steps"]["4_5_scoring_HALT"])
        self.assertFalse((self.out / "C/scored/v1_21_verdicts.json").exists())
        self.assertFalse((self.out / "C/scored/stage_j_v1_21.json").exists())

    def test_v45_pins_ran_on_the_scratch_checkout(self):
        pins = self.verdicts("A")["inputs"]["v45_pins"]
        self.assertEqual(len(pins["files"]), 12)
        self.assertEqual(pins["files"]["osf/v45/data/t5_raw.jsonl"]["tag"], "v0.45-acquisition-locked")

    # --- Paper B paths ---
    def test_paper_b_paths(self):
        pb = {k: json.loads((self.out / k / "paperB/paperB_rehearsal_SYNTHETIC.json").read_text()) for k in "ABD"}
        self.assertTrue(pb["B"]["status"].startswith("not run"))
        self.assertEqual(pb["A"]["PAPER_B_VERDICT"], "CONFIRMED")
        self.assertEqual(pb["D"]["PAPER_B_VERDICT"], "INCONCLUSIVE")
        self.assertIn("provisional", pb["D"]["sentiment_label"])

    # --- paper path ---
    def test_fill_build_and_watermark_rule(self):
        for k in ("A", "B"):
            md = self.out / k / "paper/v1_21_paper_draft.md"
            r = run([FILL, "--run-dir", self.out / k, "--out", md])
            self.assertEqual(r.returncode, 0, r.stderr[-1500:])
            text = md.read_text()
            self.assertNotIn("{{", text)
            self.assertIn("SYNTHETIC REHEARSAL BUILD", text)
            prov = json.loads(md.with_name("v1_21_paper_draft_provenance.json").read_text())
            self.assertTrue(prov["synthetic"])
            pdf = self.out / k / "paper/p.pdf"
            r = run([BUILD, "--source", md, "--output", pdf])
            self.assertNotEqual(r.returncode, 0)          # synthetic source without a watermark is refused
            self.assertFalse(pdf.exists())
            r = run([BUILD, "--source", md, "--output", pdf, "--watermark", "SYNTHETIC REHEARSAL - NOT RESULTS"],
                    timeout=180)
            self.assertEqual(r.returncode, 0, r.stdout[-1500:])
            self.assertIn("watermark on", r.stdout)
        self.assertIn("Human labels (Paper B) confirmed", (self.out / "A/paper/v1_21_paper_draft.md").read_text())
        self.assertIn("Paper B, on hold", (self.out / "B/paper/v1_21_paper_draft.md").read_text())

    def test_declarations_are_the_locked_text_verbatim(self):
        md = self.out / "A/paper/v1_21_paper_draft.md"
        if not md.exists():
            run([FILL, "--run-dir", self.out / "A", "--out", md])
        pre = subprocess.run(["git", "-C", str(ROOT), "show",
                              "v1.21-prereg-r1:osf/methodology/v1_21/prereg/PRE_REGISTRATION_v1_21.md"],
                             capture_output=True, text=True).stdout
        coi = re.search(r'Quoted text: "(.*?)"\n', pre, re.S).group(1)
        self.assertIn(coi, md.read_text())

    @unittest.skipUnless(VOICE.exists(), "voice checker not on this machine")
    def test_voice_zero_hard_hits_in_paper_prose(self):
        md = self.out / "A/paper/v1_21_paper_draft.md"
        if not md.exists():
            run([FILL, "--run-dir", self.out / "A", "--out", md])
        t = md.read_text()
        prose = t[t.index("# Abstract"):t.index("# Declarations")]     # declarations are verbatim locked text
        p = self.out / "prose.md"
        p.write_text(prose)
        r = subprocess.run([PY, str(VOICE), str(p)], capture_output=True, text=True)
        self.assertIn("TOTAL HARD: 0", r.stdout, r.stdout[-2000:])


if __name__ == "__main__":
    unittest.main(verbosity=1)

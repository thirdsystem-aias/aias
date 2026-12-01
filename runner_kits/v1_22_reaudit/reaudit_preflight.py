#!/usr/bin/env python3
"""v1.22 C11 re-audit (Part II pass 3): refusal checks before a start. Read-only; stdlib only; no network.

Written Tue 2026-12-01 by a lane of the AIAS runner (branch v1.22-reaudit-kit). It changes nothing locked and runs
nothing: it answers "may the re-audit start now?" and prints one JSON object (eligible true/false + every check).
The collector itself (v1.22-pipeline postlock/scripts/reaudit_pass3_v1_22.py, DEVIATIONS Entry 2) keeps its own
guard (tag on origin, anchor, records absent, no paid collection); these checks come on top of it.

Locked rule being enforced (prereg/PRE_REGISTRATION_v1_22.md at v1.22-prereg-r1):
  l.165 (§6) "Re-audit (C11) | right after t5's last call (v0.45's collection and, if used, the C5 arm), when no paid
         job runs on the Mac, est. Dec 3-5 | lock | Part II pass 3 (protocol unchanged; robots.txt; >= 10 s per host)"
  l.155 (§5) "scheduled after t5's collection ends (never beside a paid collection, the Mac rule)"

Environment overrides (rehearsal only; the defaults are the real paths):
  REAUDIT_NOW          ISO time used as "now"
  REAUDIT_NOT_AFTER    latest start (default 2026-12-06T05:59:59+00:00 = Sat Dec 5 23:59:59 CT; a KIT default taken
                       from "est. Dec 3-5", not a locked bound -- Pablo may move it)
  REAUDIT_V045         v0.45 phase dir (default ~/aias/_worktrees/v0.45/osf/v45)
  REAUDIT_PIPELINE     v1.22-pipeline worktree (default ~/aias/_worktrees/v1.22-pipeline)
  REAUDIT_RECORDS      pass-3 records path (default <pipeline>/osf/methodology/v1_22/data/reaudit/...pass3.jsonl)
  REAUDIT_PS_FILE      file with `ps -axo pid=,command=` text instead of the live process table
  REAUDIT_C5_RESOLVED  free-text note (who, when) that the C5 arm after a t5 pause is finished or declined
  REAUDIT_MIN_FREE_GB  default 2
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

HOME = Path.home()
T5_WINDOW_START = datetime(2026, 12, 3, 6, 0, 0, tzinfo=timezone.utc)      # v0.45 §4.6 / acquire_v0_45.py l.298
T5_HARD_END = datetime(2026, 12, 7, 5, 59, 59, tzinfo=timezone.utc)        # acquire_v0_45.py l.299
T5_WINDOW_HOURS = 72                                                       # acquire_v0_45.py l.297
T5_EXPECTED = 876                                                          # acquire_v0_45.py l.72
PREREG_TAG, PREREG_COMMIT = "v1.22-prereg-r1", "d62c711b2818b5922e1ba94a33a4d24bd809ad1f"
PIN = {  # SHA-256 pins: lock manifests and DEVIATIONS Entry 2
    "osf/methodology/v1_22/postlock/scripts/reaudit_pass3_v1_22.py":
        "b4ef2ab82f8a5ae0e5cbaeabe7ea90a7dc142094ec746911a4f0dc7a73d52a69",
    "osf/methodology/v1_13/scripts/audit_v1_13.py":
        "37ed8830a3c62fd5d4985542a8db8100ffa789374af949037ef630486885ab3a",
    "osf/methodology/v1_13/registries/brand_domains_v1_13.csv":
        "38198fdfa92ccff58dbba3fcc2e06930310a8df55d5933c9ca6d77646f9a855a",
}
MANIFESTS = ["osf/methodology/v1_22/prereg/LOCK_MANIFEST_v1_22.sha256",
             "osf/methodology/v1_13/prereg/LOCK_MANIFEST_v1_13.sha256"]
PAID = [re.compile(r"acquire_v[0-9][0-9_.]*\.py\b.*--collect"), re.compile(r"acquire_"),
        re.compile(r"code_t5_v0_45\.py.*(--judge|--parity|--code)"), re.compile(r"--parity\b"),
        re.compile(r"\bc5_.*\.py"), re.compile(r"--collect\b")]
NOT_PAID = re.compile(r"reaudit_pass3|reaudit_preflight|start_reaudit|post_check_reaudit|grep ")


def env_time(name, default):
    v = os.environ.get(name)
    return datetime.fromisoformat(v) if v else default


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(cwd, *args):
    return subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True)


def t5_state(v045, now):
    log, raw = v045 / "data" / "collect_v0_45.log", v045 / "data" / "t5_raw.jsonl"
    results = []
    if log.exists():
        for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("=== re-run pass"):
                results.append("RERUN_MARK")
            elif line.startswith("result:"):
                results.append(line.split()[1] if len(line.split()) > 1 else "?")
    answered, first = set(), None
    if raw.exists():
        for line in raw.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            t = r.get("started_utc")
            try:
                t = datetime.fromisoformat(t) if t else None
            except (TypeError, ValueError):
                t = None
            if t and (first is None or t < first):
                first = t
            if (r.get("text") or "").strip() and not r.get("error") and r.get("status", "ok") == "ok":
                answered.add(r.get("call_id"))
    deadline = min(first + timedelta(hours=T5_WINDOW_HOURS), T5_HARD_END) if first else T5_HARD_END
    last = next((x for x in reversed(results) if x != "RERUN_MARK"), None)
    rerun_done = "RERUN_MARK" in results and results[-1] != "RERUN_MARK"
    acq_tag = bool(git(v045, "rev-parse", "-q", "--verify", "refs/tags/v0.45-acquisition-locked").stdout.strip())
    st = {"log": str(log), "log_exists": log.exists(), "results": results, "last_result": last,
          "answered": len(answered), "expected": T5_EXPECTED, "first_call_utc": first.isoformat() if first else None,
          "t5_deadline_utc": deadline.isoformat(), "acquisition_tag_local": acq_tag, "rerun_pass_done": rerun_done}
    c5 = os.environ.get("REAUDIT_C5_RESOLVED", "").strip()
    if now > deadline:
        return True, "t5 window over (no t5 or C5 request can be sent after it)", st
    if last == "pause":
        if c5:
            return True, f"t5 paused; C5 arm resolved per note: {c5}", st
        return False, "t5 ended in PAUSE: Pablo's approval or the C5 arm may still send calls (set REAUDIT_C5_RESOLVED)", st
    if last == "stop":
        return True, "t5 ended in STOP (cap or window): collection over", st
    if last == "done" and len(answered) >= T5_EXPECTED:
        return True, f"t5 done, {len(answered)}/{T5_EXPECTED} answered", st
    if last == "done" and rerun_done:
        return True, f"t5 done after its one re-run pass ({len(answered)}/{T5_EXPECTED} answered)", st
    if last == "done":
        return False, (f"t5 done with {len(answered)}/{T5_EXPECTED} answered: the one re-run pass "
                       "(v0.45 LOCK_STEPS §11) may follow"), st
    if acq_tag:
        return True, "tag v0.45-acquisition-locked exists (t5 raw locked)", st
    return False, "t5 has not finished (no result line in its log, no acquisition tag)", st


def main():
    now = env_time("REAUDIT_NOW", datetime.now(timezone.utc))
    not_after = env_time("REAUDIT_NOT_AFTER", datetime(2026, 12, 6, 5, 59, 59, tzinfo=timezone.utc))
    v045 = Path(os.environ.get("REAUDIT_V045", HOME / "aias/_worktrees/v0.45/osf/v45"))
    pipe = Path(os.environ.get("REAUDIT_PIPELINE", HOME / "aias/_worktrees/v1.22-pipeline"))
    records = Path(os.environ.get("REAUDIT_RECORDS",
                                  pipe / "osf/methodology/v1_22/data/reaudit/v1_22_reaudit_records_pass3.jsonl"))
    checks = []

    def add(name, ok, detail):
        checks.append({"check": name, "ok": bool(ok), "detail": detail})

    add("clock_after_t5_window_open", now >= T5_WINDOW_START, f"now {now.isoformat()} vs {T5_WINDOW_START.isoformat()}")
    add("clock_not_after_kit_limit", now <= not_after, f"now {now.isoformat()} vs {not_after.isoformat()} (kit default)")
    ok, why, st = t5_state(v045, now)
    add("t5_last_call_passed", ok, {"why": why, **st})
    if os.environ.get("REAUDIT_PS_FILE"):
        ps = Path(os.environ["REAUDIT_PS_FILE"]).read_text(encoding="utf-8")
    else:
        ps = subprocess.run(["ps", "-axo", "pid=,command="], capture_output=True, text=True).stdout
    me = str(os.getpid())
    busy = [l.strip()[:160] for l in ps.splitlines()
            if l.strip() and l.split()[0] != me and not NOT_PAID.search(l) and any(p.search(l) for p in PAID)]
    add("no_paid_job_running", not busy, busy or "none")
    bad = {}
    for rel, want in PIN.items():
        p = pipe / rel
        got = sha(p) if p.exists() else "MISSING"
        if got != want:
            bad[rel] = got
    add("pinned_files_sha256", not bad, bad or f"{len(PIN)} files match")
    for m in MANIFESTS:
        r = subprocess.run(["shasum", "-a", "256", "-c", m], cwd=str(pipe), capture_output=True, text=True)
        n_ok = sum(1 for l in r.stdout.splitlines() if l.endswith(": OK"))
        n_bad = [l for l in r.stdout.splitlines() if not l.endswith(": OK")]
        add(f"manifest {Path(m).name}", r.returncode == 0 and not n_bad, f"{n_ok} OK, {len(n_bad)} not OK")
    tag_commit = git(pipe, "rev-list", "-n", "1", PREREG_TAG).stdout.strip()
    anchor = pipe / "osf/methodology/v1_22/anchor/osf_anchor_v1_22.json"
    a_commit = json.loads(anchor.read_text(encoding="utf-8")).get("commit") if anchor.exists() else None
    add("prereg_tag_and_anchor", tag_commit == PREREG_COMMIT == a_commit,
        {"tag_commit": tag_commit, "anchor_commit": a_commit, "expected": PREREG_COMMIT})
    dirty = git(pipe, "status", "--porcelain", "--untracked-files=no").stdout.strip()
    add("pipeline_worktree_clean", not dirty, {"head": git(pipe, "rev-parse", "HEAD").stdout.strip(),
                                                "dirty": dirty.splitlines()[:5]})
    add("records_absent", not records.exists(),
        f"{records} {'EXISTS: a pass 3 already ran or was cut off; see RESTART_RESUME.md' if records.exists() else 'absent'}")
    free_gb = shutil.disk_usage(str(pipe)).free / 2**30
    min_gb = float(os.environ.get("REAUDIT_MIN_FREE_GB", "2"))
    add("disk_free", free_gb >= min_gb, f"{free_gb:.1f} GiB free (min {min_gb})")
    out = {"kit": "v1.22-reaudit-kit reaudit_preflight.py", "now_utc": now.isoformat(),
           "eligible": all(c["ok"] for c in checks), "refusals": [c["check"] for c in checks if not c["ok"]],
           "checks": checks}
    print(json.dumps(out, indent=2, default=str))
    return 0 if out["eligible"] else 3


if __name__ == "__main__":
    sys.exit(main())

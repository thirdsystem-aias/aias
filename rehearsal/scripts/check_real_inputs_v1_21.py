#!/usr/bin/env python3
"""
check_real_inputs_v1_21.py - read-only check of the REAL inputs the v1.21 day-of chain will pin, by hash only.

No value is read: files are hashed as bytes from git objects (git show REF:PATH | sha256), never parsed, except
the frozen t4 record's "roles" field (two model ids). Nothing is written. No network, no model call.

Checks: the lock manifest hashes on this tree and v1.11's judge is the blob at its tag
(judge_t5_v1_21.locked_files_problems); the reused v1.11 constants equal the locked text
(judge_t5_v1_21.constants_problems); score_v1_21's code pins; v1.16's estimator blob at its tag; the t4 pins of
score_v1_21.T4_PINS against branch v1.15 (raw, units) and branch v1.14 (stage1); v1.20's verdicts file; which
tags the chain needs exist (v0.45-acquisition-locked is expected to be missing until v0.45 locks t5).
Usage (repository root of the run branch): python3 rehearsal/scripts/check_real_inputs_v1_21.py
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "osf/methodology/v1_21/scripts")]
import score_v1_21 as T  # noqa: E402
import judge_t5_v1_21 as JT  # noqa: E402


def git_bytes(ref_path: str):
    r = subprocess.run(["git", "-C", str(ROOT), "show", ref_path], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def rev(spec: str):
    r = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "-q", "--verify", spec], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def main() -> int:
    out, bad = {}, 0

    def row(name, ok, detail=""):
        nonlocal bad
        bad += not ok
        out[name] = {"ok": ok, "detail": detail}
        print(f"{'OK  ' if ok else 'FAIL'} {name} {detail}")
    p = JT.locked_files_problems(ROOT)
    row("lock manifest + v1.11 judge blob + code pins", not p, "; ".join(p))
    p = JT.constants_problems()
    row("v1.11 constants equal the locked text (prices, judges, cap, pause, seeds)", not p, "; ".join(p))
    row("v1.16 fit_bt blob at tag", rev(f"{T.V116_TAG}:{T.V116_PATH}") == T.V116_BLOB)
    for name, ref, want in (
            ("t4 raw (v1.15 frozen judge replies)", "v1.15:osf/methodology/v1_15/data/judge_raw_v1_15.jsonl",
             T.T4_PINS["raw_sha256"]),
            ("t4 units (v1.15 U0 table)", "v1.15:osf/methodology/v1_15/prereg/units_v1_15.csv", T.T4_PINS["units_sha256"]),
            ("t4 P/C* (v1.14 Stage 1)", "v1.14:osf/methodology/v1_14/outputs/stage1/stage1_v1_14.json",
             T.T4_PINS["stage1_sha256"])):
        b, where = git_bytes(ref), ref
        if b is None:      # not committed: look for the file on disk in that branch's worktree
            disk = Path.home() / "aias/_worktrees" / ref.split(":")[0] / ref.split(":", 1)[1]
            b = disk.read_bytes() if disk.exists() else None
            where = f"{disk} (NOT IN GIT: untracked file on disk only)" if b is not None else f"{ref} (absent)"
        got = hashlib.sha256(b).hexdigest() if b is not None else None
        row(name, got == want, f"{where} sha256 {str(got)[:16]} (pin {want[:16]})")
    b = git_bytes("v1.15:osf/methodology/v1_15/outputs/judge_outputs_frozen_v1_15.json")
    roles = json.loads(b).get("roles") if b else None
    row("t4 frozen roles", roles == T.T4_PINS["roles"], str(roles))
    row("v1.20 verdicts file on this tree (S_ref replication row)", (ROOT / T.V120_VERDICTS_REL).exists())
    for tag, need in (("v1.21-prereg-r1", True), ("v1.11-prereg-r1", True), ("v1.20-prereg-r1", True),
                      ("v0.45-prereg-r1", True), ("v0.45-acquisition-locked", False)):
        have = rev(f"refs/tags/{tag}") is not None
        row(f"tag {tag}", have or not need, "present" if have else "missing (expected until v0.45 locks t5)"
            if not need else "MISSING")
    row("anchor file on this tree", (ROOT / JT.ANCHOR_REL).exists())
    print(f"{len(out) - bad} of {len(out)} OK")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

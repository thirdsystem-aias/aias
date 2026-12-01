#!/usr/bin/env python3
"""SYNTHETIC: codes a small fixture raw file with the locked code_t5_v0_45.code_t5 and the successor-judge proxy over
whatever `anthropic` is first on the path. Refuses unless that is the rehearsal stub (rehearsal_stub/), so it can
never make a paid call.  python3 fixture_judge_t5.py WORKTREE FIXTURE.jsonl"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve() / "osf/v45/scripts"))
import anthropic  # noqa: E402

if not getattr(anthropic, "STUB", False):
    sys.exit("REFUSED: the real anthropic SDK is first on the path; put t5_postcollect/rehearsal_stub on PYTHONPATH")
import code_t5_v0_45 as K  # noqa: E402

A, B = K.code_t5(K.C.dedupe_calls(K.C.read_raw(sys.argv[2])), "claude-sonnet-5-5", anthropic.Anthropic())
print(f"Phase A rows {len(A)}, Phase B rows {len(B)}")
for r in (A.values() if isinstance(A, dict) else A):
    print("  A:", r)

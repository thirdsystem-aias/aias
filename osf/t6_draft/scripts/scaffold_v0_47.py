#!/usr/bin/env python3
"""scaffold_v0_47.py -- builds osf/v47/ from the draft tree osf/t6_draft/ (lock-day step 1 of osf/v47/prereg/LOCK_STEPS.md).
No network, no model call. Run from the branch v0.47 (made from the t6 pre-registration branch) at the repository root.

Copy map (byte copies; hidden files and __pycache__ skipped):
  osf/t6_draft/scripts/**        -> osf/v47/scripts/**       (except the r1 and r2 cost files, which stay out)
  osf/t6_draft/lock/*            -> osf/v47/lock/
  osf/t6_draft/sensitivity/**    -> osf/v47/sensitivity/
  osf/t6_draft/v47_tree/**       -> osf/v47/**               (prereg/, anchor/, data/ files that are part of the lock)
  osf/t6_draft/prereg/PRE_REGISTRATION_t6_r5.md -> osf/v47/prereg/PRE_REGISTRATION_v0_47.md
  osf/t6_draft/prereg/CHANGES_r0_r1.md ... CHANGES_r4_r5.md (all five) -> osf/v47/prereg/
  osf/t6_draft/LOCK_STEPS.md     -> osf/v47/prereg/LOCK_STEPS.md
Refuses if osf/v47 exists. --dry-run lists the copies. AIAS_ROOT overrides the repository root (tests).
"""
import argparse
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
DRAFT = "osf/t6_draft"
DEST = "osf/v47"
EXCLUDE_NAMES = {"cost_t6_draft.py", "cost_t6_r2.py", ".DS_Store"}
SINGLE = [("prereg/PRE_REGISTRATION_t6_r5.md", "prereg/PRE_REGISTRATION_v0_47.md"),
          ("prereg/CHANGES_r0_r1.md", "prereg/CHANGES_r0_r1.md"),
          ("prereg/CHANGES_r1_r2.md", "prereg/CHANGES_r1_r2.md"),
          ("prereg/CHANGES_r2_r3.md", "prereg/CHANGES_r2_r3.md"),
          ("prereg/CHANGES_r3_r4.md", "prereg/CHANGES_r3_r4.md"),
          ("prereg/CHANGES_r4_r5.md", "prereg/CHANGES_r4_r5.md"),
          ("LOCK_STEPS.md", "prereg/LOCK_STEPS.md")]
TREES = [("scripts", "scripts"), ("lock", "lock"), ("sensitivity", "sensitivity"), ("v47_tree", ".")]


def plan(root=ROOT):
    out = []
    for src, dst in TREES:
        base = root / DRAFT / src
        for p in sorted(base.rglob("*")):
            rel = p.relative_to(base)
            if not p.is_file() or p.name in EXCLUDE_NAMES or any(x == "__pycache__" or x.startswith(".") for x in rel.parts):
                continue
            out.append((p, root / DEST / dst / rel))
    for src, dst in SINGLE:
        out.append((root / DRAFT / src, root / DEST / dst))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    pl = plan()
    missing = [str(s) for s, _ in pl if not s.exists()]
    if missing:
        print("REFUSED: missing source files: " + ", ".join(missing), file=sys.stderr)
        return 3
    dests = [d for _, d in pl]
    if len(set(dests)) != len(dests):
        print("REFUSED: two sources map to one destination", file=sys.stderr)
        return 3
    if a.dry_run:
        for s, d in pl:
            print(f"{s.relative_to(ROOT)} -> {d.relative_to(ROOT)}")
        print(f"{len(pl)} files")
        return 0
    if (ROOT / DEST).exists():
        print(f"REFUSED: {DEST} exists", file=sys.stderr)
        return 3
    for s, d in pl:
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(s, d)
    print(f"copied {len(pl)} files into {DEST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

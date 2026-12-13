#!/usr/bin/env python3
"""One-time Grounding carry for t6 (osf/v47/prereg/LOCK_STEPS.md step 15; pre-registration sections 2.7, 4.6 and 6).

Study v1.22 Stage 2 needs t6's scored outputs, so t6's single scoring run writes Grounding as PENDING. After Stage 2 has run,
this script writes the carried verdict as its own record, osf/v47/data/v47_grounding_carried.json, once. It refuses unless
  1. the tag `v1.22-stage2-scored` is on origin (`git ls-remote`), and its commit is present locally;
  2. the file given (`--stage2-file`, named `v122_stage2.json`) is byte-equal to `osf/methodology/v1_22/outputs/stage2/v122_stage2.json` at that commit.
It stores the SHA-256, the tag and the commit, the carried object, and the reduced-panel label (the scorer's own rule: a t6
panel of two models in the carried object). The record is written once and never overwritten. No model call.

Usage: python3 osf/v47/lock/carry_grounding_v0_47.py --stage2-file PATH [--path-in-repo osf/methodology/v1_22/outputs/stage2/v122_stage2.json] [--dry-run]
"""
import argparse
import datetime
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
sys.path.insert(0, str(ROOT / "osf/v47/scripts"))
TAG = "v1.22-stage2-scored"
PATH_IN_REPO = "osf/methodology/v1_22/outputs/stage2/v122_stage2.json"
OUT = ROOT / "osf/v47/data/v47_grounding_carried.json"


def _git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, timeout=120)


def tag_commit_on_origin(root=ROOT, tag=TAG):
    """The commit that `tag` peels to on origin, or a SystemExit when the tag is not there."""
    r = _git(root, "ls-remote", "--tags", "origin", f"refs/tags/{tag}*")
    if r.returncode:
        raise SystemExit(f"REFUSED: git ls-remote failed ({r.stderr.decode()[:120]})")
    obj = peeled = None
    for line in r.stdout.decode().splitlines():
        h, _, ref = line.partition("\t")
        if ref == f"refs/tags/{tag}":
            obj = h
        elif ref == f"refs/tags/{tag}^{{}}":
            peeled = h
    if not obj:
        raise SystemExit(f"REFUSED: {tag} is not on origin")
    return peeled or obj


def file_at_commit(commit, path, root=ROOT):
    r = _git(root, "show", f"{commit}:{path}")
    if r.returncode:
        raise SystemExit(f"REFUSED: {path} is not readable at {commit[:8]} (fetch the commit first): {r.stderr.decode()[:120]}")
    return r.stdout


def build_record(stage2_file, root=ROOT, now=None, path_in_repo=PATH_IN_REPO, label_fn=None):
    p = Path(stage2_file)
    if not p.is_file():
        raise SystemExit(f"REFUSED: --stage2-file {p} does not exist or is not a file")
    if p.name != "v122_stage2.json":
        raise SystemExit(f"REFUSED: the carried file must be v122_stage2.json, not {p.name}")
    commit = tag_commit_on_origin(root)
    at_commit = file_at_commit(commit, path_in_repo, root)
    mine = p.read_bytes()
    if mine != at_commit:
        raise SystemExit(f"REFUSED: {p} differs from {path_in_repo} at {commit[:8]}")
    carried = json.loads(mine.decode("utf-8"))
    if label_fn is None:
        import score_v0_47 as SC
        label = SC.grounding_carried(p, commit).get("panel_label")
    else:
        label = label_fn(carried)
    return {"verdict": "CARRIED", "owner": "study v1.22 Stage 2, HB45_t4t6 (seed 122452)", "carried": carried,
            "sha256": hashlib.sha256(mine).hexdigest(), "tag": TAG, "commit": commit, "path_in_repo": path_in_repo,
            "panel_label": label, "rule": "one test, one owner (v0.45 section 2.6 precedent; section 2.7); no t6 seed is used",
            "recorded_utc": now or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage2-file", required=True)
    ap.add_argument("--path-in-repo", default=PATH_IN_REPO)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    if OUT.exists():
        raise SystemExit(f"REFUSED: {OUT} exists; the carry is written once")
    rec = build_record(a.stage2_file, path_in_repo=a.path_in_repo)
    text = json.dumps(rec, indent=2) + "\n"
    if a.dry_run:
        print(text)
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT}: carried at {rec['commit'][:8]}; label: {rec['panel_label']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

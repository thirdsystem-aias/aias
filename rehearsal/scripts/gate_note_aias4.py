"""AIAS 4.0, at GB's issue: draft the dated records that pre-registration section 1.4 and Appendix A require within one
day of GB (no statistic; reads only v1.22's Stage 1 GB word and the commit of its scored ref).

  (a) the dated note beside v0.43's Grounding amendment (v43/prereg/): "in force" with PASS, "void" otherwise;
  (b) with GB != PASS only: the DEVIATIONS entry text "not run" for osf/aias_4_0/anchor/DEVIATIONS.md.

Writes DRAFT text to OUT_DIR (outside the repository). Nothing is appended, committed or uploaded here: those are the
coordinator's steps (OSF upload list with SHA-256).

  python3 gate_note_aias4.py OUT_DIR [--ref v1.22-stage1-scored] [--root REPO]
"""
import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve()
STAGE1 = "osf/methodology/v1_22/outputs/stage1/v122_stage1.json"


def git(root, *a):
    r = subprocess.run(["git", "-C", str(root), *a], capture_output=True)
    if r.returncode != 0:
        sys.exit(f"git {' '.join(a)} failed: {r.stderr.decode().strip()}")
    return r.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--ref", default="v1.22-stage1-scored")
    ap.add_argument("--root", type=Path, default=HERE.parents[2])
    a = ap.parse_args()
    commit = git(a.root, "rev-parse", f"{a.ref}^{{commit}}").decode().strip()
    b = git(a.root, "show", f"{a.ref}:{STAGE1}")
    doc = json.loads(b)
    if doc.get("phase") != "v1.22" or str(doc.get("stage")) != "1":
        sys.exit(f"{a.ref}:{STAGE1} is not v1.22's Stage 1 output")
    gb = (doc.get("verdicts") or {}).get("GB")
    if doc.get("status") != "RUN":
        gb = gb or f"not issued (status {doc.get('status')})"
    sha = hashlib.sha256(b).hexdigest()
    today = datetime.now(timezone.utc).astimezone().strftime("%a %Y-%m-%d")
    state = "in force" if gb == "PASS" else "void"
    a.out_dir.mkdir(parents=True, exist_ok=True)
    note = (f"# AIAS v0.43: dated note on the Grounding amendment (AMENDMENT_v0_43_grounding.md, deposited 2026-11-29)\n\n"
            f"DRAFT, {today}. v1.22's completion rule GB returned **{gb}** (Stage 1 output `{STAGE1}` at "
            f"`{a.ref}` = commit `{commit}`, SHA-256 `{sha}`). Under the amendment's own condition it is therefore "
            f"**{state}**. "
            + ("H_Pred_Grounding_Confirm (SECONDARY) joins v0.43's Stage 2 as written there; nothing else changes.\n"
               if state == "in force" else
               "H_Pred_Grounding_Confirm is not added to v0.43's Stage 2; nothing else changes.\n"))
    p1 = a.out_dir / "v43_grounding_amendment_note_DRAFT.md"
    p1.write_text(note, encoding="utf-8")
    out = {"GB": gb, "ref": a.ref, "commit": commit, "stage1_sha256": sha, "amendment": state,
           "files": {str(p1): hashlib.sha256(p1.read_bytes()).hexdigest()}}
    if gb != "PASS":
        entry = (f"\n## Entry N ({today}; within one day of GB's issue). Not run.\n\n"
                 f"v1.22's GB = **{gb}** (`{a.ref}` = `{commit}`, `{STAGE1}` SHA-256 `{sha}`). By section 1.4 and "
                 f"MQ_Gate this pre-registration is not run; no AIAS 4.0 statistic was computed. The v0.43 Grounding "
                 f"amendment is void (dated note beside it in v43/prereg/).\n")
        p2 = a.out_dir / "DEVIATIONS_not_run_entry_DRAFT.md"
        p2.write_text(entry, encoding="utf-8")
        out["files"][str(p2)] = hashlib.sha256(p2.read_bytes()).hexdigest()
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()

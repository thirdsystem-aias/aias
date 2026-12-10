#!/usr/bin/env python3
"""
write_anchor_v0_64.py -- AIAS(TM) v0.64: write osf/v64/anchor/osf_anchor_v0_64.json after the lock tag is pushed.

Adapted from osf/v45/lock/write_anchor_v0_45.py (v0.45). Records the tag (object, peeled commit, tree, tagger date, the
remote refs), every locked file (SHA-256 from osf/v64/prereg/LOCK_MANIFEST_v0_64.sha256, checked on disk AND at the tag,
plus its git blob at the tag), the pinned model id and the frozen-input lines of the manifest, and the coder pin
(code_t4_v0_42.py blob 2d36735d...). `acquire_v0_64.py --collect` refuses unless this file names the commit of the tag on origin.
Refuses if: the tag is not on origin; origin's tag object or peeled commit differs from the local tag; a manifested file
differs on disk or at the tag; the coder blob at the tag is not the pin; osf/v64/data/v64_raw.jsonl exists (the anchor must
precede every study call). Writes only the anchor file. Network: `git ls-remote` (read-only). No model is called.

--dry-run prints instead of writing. --ref REV (with --dry-run, testing only) reads blobs at REV, skips the origin checks and
marks the record TEST_ONLY. AIAS_ROOT overrides the repository root.
"""
import argparse
import datetime
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import config_v0_64 as CFG  # noqa: E402

ROOT = Path(os.environ.get("AIAS_ROOT", str(HERE.parents[2])))
TAG = CFG.PREREG_TAG
MANIFEST = f"osf/v64/prereg/{CFG.MANIFEST_NAME}"
OUT = ROOT / "osf/v64/anchor" / CFG.ANCHOR_NAME
RAW = ROOT / "osf/v64/data" / CFG.RAW_NAME
CODER = "osf/v42/scripts/code_t4_v0_42.py"


def git(*a, check=True, raw=False):
    r = subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=not raw)
    if r.returncode:
        if check:
            sys.exit(f"git {' '.join(a)} failed: {(r.stderr if not raw else r.stderr.decode()).strip()}")
        return None
    return r.stdout if raw else r.stdout.strip()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--ref", default=None, help="testing only (with --dry-run): read blobs at this revision")
    a = ap.parse_args(argv)
    if a.ref and not a.dry_run:
        sys.exit("--ref is for testing and needs --dry-run")
    ref = a.ref or TAG
    if RAW.exists():
        sys.exit(f"REFUSED: {RAW} exists: the anchor must precede every study call")
    remote = git("ls-remote", "origin", f"refs/tags/{TAG}*") or ""
    commit = git("rev-parse", f"{ref}^{{commit}}")
    if not a.ref:
        refs = dict(reversed(l.split("\t")) for l in remote.splitlines())
        if f"refs/tags/{TAG}" not in refs:
            sys.exit(f"REFUSED: tag {TAG} is not on origin; push it first")
        if refs[f"refs/tags/{TAG}"] != git("rev-parse", TAG):
            sys.exit(f"REFUSED: origin's {TAG} object {refs[f'refs/tags/{TAG}']} differs from the local tag")
        peeled = refs.get(f"refs/tags/{TAG}^{{}}")
        if peeled is not None and peeled != commit:
            sys.exit(f"REFUSED: origin's {TAG} -> commit {peeled}, local -> {commit}")
    files, header = {}, []
    for line in (ROOT / MANIFEST).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        if line.startswith("#"):
            header.append(line)
            continue
        h, p = line.split(None, 1)
        p = p.strip()
        disk = hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
        at_ref = hashlib.sha256(git("show", f"{ref}:{p}", raw=True)).hexdigest()
        if disk != h or at_ref != h:
            sys.exit(f"REFUSED: {p}: manifest {h[:12]}, disk {disk[:12]}, at {ref} {at_ref[:12]}")
        files[p] = {"sha256": h, "git_blob": git("rev-parse", f"{ref}:{p}")}
    msha = hashlib.sha256((ROOT / MANIFEST).read_bytes()).hexdigest()
    if hashlib.sha256(git("show", f"{ref}:{MANIFEST}", raw=True)).hexdigest() != msha:
        sys.exit(f"REFUSED: the manifest on disk differs from the manifest at {ref}")
    files[MANIFEST] = {"sha256": msha, "git_blob": git("rev-parse", f"{ref}:{MANIFEST}")}
    coder_blob = git("rev-parse", f"{ref}:{CODER}")
    if coder_blob != CFG.CODER_V42_BLOB:
        sys.exit(f"REFUSED: coder blob at {ref} is {coder_blob}, not the pinned {CFG.CODER_V42_BLOB}")
    pinned = next((l.split(":", 1)[1].strip() for l in header if l.startswith("# pinned_model_id:")), None)
    rec = {
        "phase": CFG.PHASE, "tag": TAG, "tag_object": git("rev-parse", ref), "commit": commit,
        "tree": git("rev-parse", f"{ref}^{{tree}}"), "branch": "v0.64",
        "tagger_date": None if a.ref else git("for-each-ref", "--format=%(taggerdate:iso-strict)", f"refs/tags/{TAG}"),
        "remote_tag_refs": remote,
        "recorded_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repository": git("remote", "get-url", "origin", check=False),
        "osf_deposit": "https://osf.io/ec6wh/ (osfstorage: v64/prereg, v64/prereg/scripts, v64/anchor)",
        "pinned_model_id": pinned, "manifest_header_lines": header, "locked_files": files,
        "coder_pin": {"path": CODER, "git_blob": coder_blob},
        "collection": {"raw_file": "osf/v64/data/" + CFG.RAW_NAME, "exists_at_anchor": False,
                       "command": "acquire_v0_64.py --collect (refuses unless this file names the tag's commit)"},
    }
    if a.ref:
        rec["TEST_ONLY"] = f"blobs read at {a.ref}, not at the tag; origin not checked; not an anchor"
    text = json.dumps(rec, indent=2, ensure_ascii=False) + "\n"
    if a.dry_run:
        print(text)
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} (tag {TAG} -> commit {commit}; {len(files)} locked files incl. the manifest)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

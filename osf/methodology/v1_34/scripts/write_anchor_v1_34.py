#!/usr/bin/env python3
"""
write_anchor_v1_34.py -- AIAS(TM) v1.34: write osf/methodology/v1_34/anchor/osf_anchor_v1_34.json after the lock tag is pushed.

Adapted from write_anchor_v0_64.py (v0.64). Written after the lock commit and tag are pushed (lock order, section 14, step 7).
Records the tag (object, peeled commit, tree, tagger date, the
remote refs), every locked file (SHA-256 from this study's LOCK_MANIFEST_v1_34.sha256, checked on disk AND at the tag,
plus its git blob at the tag), the pinned-blob and frozen-input lines of the manifest, and the pins of config_v1_34.PINNED_TAG_BLOBS. Stage 1 refuses
unless this file names the commit of the tag on origin.
Refuses if: the tag is not on origin; origin's tag object or peeled commit differs from the local tag; a manifested file
differs on disk or at the tag; a pinned tag blob at the tag is not its pin; any t6 record exists in any checkout of the
repository or on origin (the same check as Stage 0's guard; the anchor must precede every t6 record).
--registration URL records the pre-registration's address on OSF (project ec6wh); the deposit routes are recorded beside it. Writes only the anchor file. Network: `git ls-remote` (read-only). No model is called.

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
import config_v1_34 as CFG  # noqa: E402

ROOT = Path(os.environ.get("AIAS_ROOT", str(HERE.parents[3])))
TAG = CFG.PREREG_TAG
MANIFEST = CFG.MANIFEST
OUT = ROOT / CFG.ANCHOR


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
    ap.add_argument("--registration", default=None, help="the pre-registration's OSF address (required unless --dry-run)")
    ap.add_argument("--ref", default=None, help="testing only (with --dry-run): read blobs at this revision")
    a = ap.parse_args(argv)
    if a.ref and not a.dry_run:
        sys.exit("--ref is for testing and needs --dry-run")
    ref = a.ref or TAG
    if not a.dry_run and not a.registration:
        sys.exit("REFUSED: --registration URL is required (the pre-registration's OSF address is recorded in the anchor)")
    import score_v1_34 as SC
    hits = SC.t6_hits(strict=not a.dry_run)
    if hits:
        sys.exit(f"REFUSED: {len(hits)} t6 record(s) exist: the anchor must precede every t6 record")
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
    pins = {}
    for (tag, path), blob in sorted(CFG.PINNED_TAG_BLOBS.items()):
        got = git("rev-parse", f"{tag}:{path}")
        if got != blob:
            sys.exit(f"REFUSED: {tag}:{path} is {got}, not the pinned {blob}")
        pins[f"{tag}:{path}"] = got
    for path, (blob, _sha) in CFG.PINNED_FILES.items():
        got = git("rev-parse", f"{ref}:{path}")
        if got != blob:
            sys.exit(f"REFUSED: {path} at {ref} is {got}, not the pinned {blob}")
        pins[f"{ref}:{path}"] = got
    rec = {
        "phase": "v1.34", "tag": TAG, "tag_object": git("rev-parse", ref), "commit": commit,
        "tree": git("rev-parse", f"{ref}^{{tree}}"), "branch": "grounding-redesign-prereg",
        "tagger_date": None if a.ref else git("for-each-ref", "--format=%(taggerdate:iso-strict)", f"refs/tags/{TAG}"),
        "remote_tag_refs": remote,
        "recorded_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repository": git("remote", "get-url", "origin", check=False),
        "registration": a.registration,
        "osf_deposit": "https://osf.io/ec6wh/ (osfstorage: methodology/v1_34/prereg, methodology/v1_34/scripts, methodology/v1_34/anchor)",
        "deposit_routes": {"prereg_anchor_stage0": "OSF project ec6wh",
                           "stage1": f"OSF project ec6wh before {CFG.STAGE1_OSF_UNTIL}; Zenodo on or after it"},
        "manifest_header_lines": header, "locked_files": files, "pins": pins,
        "stage1": {"exists_at_anchor": False, "command": "score_v1_34.py --stage 1 (refuses unless this file names the tag's commit)"},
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

#!/usr/bin/env python3
"""
write_anchor_aias_4_0_calibration.py: AIAS(TM) 4.0 calibration pre-registration: write
osf/aias_4_0_calibration/anchor/anchor_aias_4_0_calibration.json after the lock tag is pushed.

Modelled on write_anchor_v1_34.py. Records the tag (object, peeled commit, tree, tagger date, remote refs), every locked file
(SHA-256 from the lock manifest, checked on disk AND at the tag, plus its git blob at the tag), the manifest's header lines and
the pins. Refuses if: the tag is not on origin; origin's tag object or peeled commit differs from the local tag; a manifested
file differs on disk or at the tag; a pinned blob is missing or of the wrong type.

Unlike v1.34's anchor, a t6 raw file on disk does not refuse: section 8.2 allows a lock after GR is known. The record carries
`registered_after_t6` (true if any t6 raw file exists when the anchor is written) so that the header of the plan can say so.
Writes only the anchor file. Network: `git ls-remote` (read-only). No model is called.

--dry-run prints instead of writing. --ref REV (with --dry-run, testing only) reads blobs at REV, skips the origin checks and
marks the record TEST_ONLY. AIAS_ROOT overrides the repository root.
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import config_aias_4_0_calibration as CFG  # noqa: E402

ROOT = Path(os.environ.get("AIAS_ROOT", str(HERE.parents[2])))
TAG = CFG.PREREG_TAG
OUT = ROOT / CFG.ANCHOR
T6_RAW_GLOBS = ("osf/v47/data/*raw*", "osf/t6/data/*raw*", "osf/t6_*/data/*raw*")


def git(*a, check=True, raw=False):
    r = subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=not raw)
    if r.returncode:
        if check:
            sys.exit(f"git {' '.join(a)} failed: {(r.stderr if not raw else r.stderr.decode()).strip()}")
        return None
    return r.stdout if raw else r.stdout.strip()


def t6_started():
    """True if a t6 raw file exists in any checkout of this repository (git worktree list) or a ref matching t6's acquisition,
    collected, raw or scored tags exists locally or on origin (v1.34's Stage 0 guard, mirrored)."""
    import re
    roots = [ROOT]
    wl = git("worktree", "list", "--porcelain", check=False) or ""
    roots += [Path(l.split(" ", 1)[1]) for l in wl.splitlines() if l.startswith("worktree ")]
    if any(glob.glob(str(r / g)) for r in roots for g in T6_RAW_GLOBS):
        return True
    refs = (git("for-each-ref", "--format=%(refname:short)", check=False) or "").splitlines()
    remote = (git("ls-remote", "--refs", "origin", check=False) or "").splitlines()
    names = refs + [l.split("\t")[-1].replace("refs/tags/", "").replace("refs/heads/", "") for l in remote]
    pat = re.compile(r"^(v0\.47|t6)[-_].*(acquisition|collected|raw|scored)")
    return any(pat.match(n) for n in names)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--ref", default=None, help="testing only (with --dry-run): read blobs at this revision")
    a = ap.parse_args(argv)
    if a.ref and not a.dry_run:
        sys.exit("--ref is for testing and needs --dry-run")
    ref = a.ref or TAG
    after_t6 = t6_started()
    remote = git("ls-remote", "origin", f"refs/tags/{TAG}*") or ""
    commit = git("rev-parse", f"{ref}^{{commit}}")
    if not a.ref:
        refs = dict(reversed(l.split("\t")) for l in remote.splitlines())
        if f"refs/tags/{TAG}" not in refs:
            sys.exit(f"REFUSED: tag {TAG} is not on origin; push it first")
        if refs[f"refs/tags/{TAG}"] != git("rev-parse", TAG):
            sys.exit(f"REFUSED: origin's {TAG} object differs from the local tag")
        peeled = refs.get(f"refs/tags/{TAG}^{{}}")
        if peeled is not None and peeled != commit:
            sys.exit(f"REFUSED: origin's {TAG} -> commit {peeled}, local -> {commit}")
    files, header = {}, []
    for line in (ROOT / CFG.MANIFEST).read_text(encoding="utf-8").splitlines():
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
    msha = hashlib.sha256((ROOT / CFG.MANIFEST).read_bytes()).hexdigest()
    if hashlib.sha256(git("show", f"{ref}:{CFG.MANIFEST}", raw=True)).hexdigest() != msha:
        sys.exit(f"REFUSED: the manifest on disk differs from the manifest at {ref}")
    files[CFG.MANIFEST] = {"sha256": msha, "git_blob": git("rev-parse", f"{ref}:{CFG.MANIFEST}")}
    pins = {}
    for label, blob in sorted(CFG.PINNED_BLOBS.items()):
        if git("cat-file", "-t", blob, check=False) != "blob":
            sys.exit(f"REFUSED: pinned blob for {label} is missing")
        pins[label] = blob
    rec = {
        "phase": "AIAS 4.0 calibration", "tag": TAG, "tag_object": git("rev-parse", ref), "commit": commit,
        "tree": git("rev-parse", f"{ref}^{{tree}}"), "branch": CFG.BRANCH,
        "tagger_date": None if a.ref else git("for-each-ref", "--format=%(taggerdate:iso-strict)", f"refs/tags/{TAG}"),
        "remote_tag_refs": remote,
        "recorded_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "registered_after_t6": after_t6,
        "osf_deposit": "https://osf.io/ec6wh/ (osfstorage: aias_4_0_calibration/prereg, /scripts, /anchor); Zenodo after 2027-02-19",
        "manifest_header_lines": header, "locked_files": files, "pins": pins,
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

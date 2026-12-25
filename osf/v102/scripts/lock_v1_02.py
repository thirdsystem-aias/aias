#!/usr/bin/env python3
"""lock_v1_02.py -- the lock tag as origin has it, the manifest and the anchor file. No model is called.

--manifest   writes prereg/LOCK_MANIFEST_v1_02.sha256 (SHA-256 of every locked file)
--check      exit 1 if a file differs from the manifest
--anchor     once the tag is on origin: writes anchor/osf_anchor_v1_02.json naming the tag's commit
--verify-anchor   exit 1 unless the anchor names the commit of the tag on origin and the manifest as it stands
Not listed: DEVIATIONS.md, LOCK_STEPS.md and design/ (the tag fixes their text), data/ and __pycache__.
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone

import config_v1_02 as K

MANIFEST = K.PREREG / "LOCK_MANIFEST_v1_02.sha256"


def _remote(tag):
    r = subprocess.run(["git", "ls-remote", "--tags", "origin", tag + "*"], cwd=K.ROOT, capture_output=True, text=True)
    return r.returncode, {ln.split("\t")[1]: ln.split("\t")[0] for ln in r.stdout.splitlines()}


def lock_commit(tag=K.PREREG_TAG):
    rc, sha = _remote(tag)
    t = "refs/tags/" + tag
    if rc or t not in sha:
        sys.exit(f"REFUSED: tag {tag} is not on origin; nothing runs before the lock")
    commit = sha.get(t + "^{}", sha[t])
    if subprocess.run(["git", "diff", "--quiet", commit, "--", str(K.PREREG), str(K.STUDY / "scripts"), *K.DEPS], cwd=K.ROOT).returncode:
        sys.exit("REFUSED: a locked file differs from the tagged commit")
    return commit


def git_bytes(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, check=True).stdout


def build():
    fs = [p for p in K.PREREG.rglob("*") if p.is_file() and p != MANIFEST and not p.name.startswith(".")]
    fs += [p for p in (K.STUDY / "scripts").rglob("*.py") if "__pycache__" not in p.parts]
    names = sorted(p.relative_to(K.ROOT).as_posix() for p in fs) + list(K.DEPS)
    return "".join(f"{hashlib.sha256((K.ROOT / n).read_bytes()).hexdigest()}  {n}\n" for n in names)


def anchor_fault(commit):
    """What is wrong with the anchor file, or nothing."""
    p = K.ANCHOR / "osf_anchor_v1_02.json"
    if not p.exists():
        return "there is no anchor file"
    a = json.loads(p.read_text(encoding="utf-8"))
    if a.get("tag") != K.PREREG_TAG or a.get("commit") != commit:
        return "the anchor doesn't name the tag's commit"
    if not MANIFEST.exists() or a.get("manifest_sha256") != hashlib.sha256(MANIFEST.read_bytes()).hexdigest() or MANIFEST.read_text(encoding="utf-8") != build():
        return "the anchor's manifest isn't the one of the files"
    return ""


def said(name, want):
    """A step is refused until the file of the step before it says what it has to say."""
    p = K.DATA / name
    r = json.loads(p.read_text(encoding="utf-8"))["result"] if p.exists() else "not read yet"
    if r != want:
        sys.exit(f"REFUSED: {name}: {r}")
    return True


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--manifest"]:
        MANIFEST.write_text(build(), encoding="utf-8")
        print(build().count("\n"), "files in the manifest")
    elif a == ["--check"]:
        same = MANIFEST.exists() and MANIFEST.read_text(encoding="utf-8") == build()
        print("manifest up to date" if same else "manifest DIFFERS")
        sys.exit(0 if same else 1)
    elif a == ["--anchor"]:
        commit = lock_commit()
        if MANIFEST.read_text(encoding="utf-8") != build():
            sys.exit("REFUSED: the manifest differs from the files")
        K.ANCHOR.mkdir(exist_ok=True)
        (K.ANCHOR / "osf_anchor_v1_02.json").write_text(json.dumps(
            {"study": "v1.02", "tag": K.PREREG_TAG, "commit": commit, "tag_object": _remote(K.PREREG_TAG)[1]["refs/tags/" + K.PREREG_TAG],
             "osf": "ec6wh/v102", "written_utc": datetime.now(timezone.utc).isoformat(),
             "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest()}, indent=1) + "\n", encoding="utf-8")
        print("anchor written for", commit)
    elif a == ["--verify-anchor"]:
        bad = anchor_fault(lock_commit())
        print("STOP: " + bad if bad else "anchor verified")
        sys.exit(1 if bad else 0)
    else:
        sys.exit(__doc__)

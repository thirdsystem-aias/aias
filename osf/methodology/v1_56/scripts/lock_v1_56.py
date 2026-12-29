#!/usr/bin/env python3
"""lock_v1_56.py -- the lock tag as origin has it, the manifest and the anchor file. No model is called.

--manifest   writes prereg/LOCK_MANIFEST_v1_56.sha256 (SHA-256 of every locked file)
--check      exit 1 if a file differs from the manifest
--anchor     once the tag is on origin: writes anchor/osf_anchor_v1_56.json naming the tag's commit
Not listed: DEVIATIONS.md and LOCK_NOW.md (the tag fixes their text), data/ and __pycache__.
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone

import config_v1_56 as K

MANIFEST = K.PREREG / "LOCK_MANIFEST_v1_56.sha256"


def _remote(tag):
    r = subprocess.run(["git", "ls-remote", "--tags", "origin", tag + "*"], cwd=K.ROOT, capture_output=True, text=True)
    return r.returncode, {ln.split("\t")[1]: ln.split("\t")[0] for ln in r.stdout.splitlines()}


def lock_commit(tag=K.PREREG_TAG):
    rc, sha = _remote(tag)
    t = "refs/tags/" + tag
    if rc or t not in sha:
        sys.exit(f"REFUSED: tag {tag} is not on origin; nothing runs before the lock")
    commit = sha.get(t + "^{}", sha[t])
    if subprocess.run(["git", "diff", "--quiet", commit, "--", str(K.PREREG), str(K.STUDY / "scripts"), str(K.STUDY / "checks"), *K.DEPS], cwd=K.ROOT).returncode:
        sys.exit("REFUSED: a locked file differs from the tagged commit")
    return commit


def git_bytes(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, check=True).stdout


def build():
    fs = [p for p in K.PREREG.rglob("*") if p.is_file() and p != MANIFEST and not p.name.startswith(".")]
    for d in ("scripts", "checks"):      # programs, shell scripts, the second scorer and its brief
        fs += [p for p in (K.STUDY / d).rglob("*") if p.is_file() and "__pycache__" not in p.parts and not p.name.startswith(".")]
    names = sorted(p.relative_to(K.ROOT).as_posix() for p in fs) + list(K.DEPS)
    return "".join(f"{hashlib.sha256((K.ROOT / n).read_bytes()).hexdigest()}  {n}\n" for n in names)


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
        (K.ANCHOR / "osf_anchor_v1_56.json").write_text(json.dumps(
            {"study": "v1.56", "tag": K.PREREG_TAG, "commit": commit, "tag_object": _remote(K.PREREG_TAG)[1]["refs/tags/" + K.PREREG_TAG],
             "osf": "ec6wh/methodology/v1_56", "written_utc": datetime.now(timezone.utc).isoformat(),
             "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest()}, indent=1) + "\n", encoding="utf-8")
        print("anchor written for", commit)
    else:
        sys.exit(__doc__)

#!/usr/bin/env python3
"""lock_v1_38.py -- the lock tag as origin has it, the manifest and the anchor file. No model is called.

--manifest   writes prereg/LOCK_MANIFEST_v1_38.sha256 (SHA-256 of every locked file)
--check      exit 1 if a file differs from the manifest
--anchor     once the tag is on origin: writes anchor/osf_anchor_v1_38.json naming the tag's commit and the time
Not listed: DEVIATIONS.md (it grows by entries; the tag fixes its text), data/, anchor/ and __pycache__. The files of v0.68 that
the scorer runs are listed too.
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone

import config_v1_38 as K

MANIFEST = K.PREREG / "LOCK_MANIFEST_v1_38.sha256"


def git(*a):
    return subprocess.run(["git", "-C", str(K.ROOT), *a], capture_output=True, text=True)


def remote(tag):
    r = git("ls-remote", "--tags", "origin", tag + "*")
    return r.returncode, {x.split("\t")[1]: x.split("\t")[0] for x in r.stdout.splitlines()}


def on_origin(tag):
    """The commit a tag points at on origin, or None."""
    rc, sha = remote(tag)
    t = "refs/tags/" + tag
    return None if rc or t not in sha else sha.get(t + "^{}", sha[t])


def v68_files():
    """v0.68's locked files that the scorer runs or reads: its own manifest names them all."""
    m = K.ROOT / "osf/v68/prereg/LOCK_MANIFEST_v0_68.sha256"
    return [m.relative_to(K.ROOT).as_posix()] + [x.split("  ", 1)[1] for x in m.read_text(encoding="utf-8").splitlines()]


def lock_commit(tag=K.PREREG_TAG):
    commit = on_origin(tag)
    if commit is None:
        sys.exit(f"REFUSED: tag {tag} is not on origin; nothing runs before the lock")
    if git("diff", "--quiet", commit, "--", str(K.PREREG), str(K.STUDY / "scripts"), *v68_files()).returncode:
        sys.exit("REFUSED: a locked file differs from the tagged commit")
    if not MANIFEST.exists() or MANIFEST.read_text(encoding="utf-8") != build():
        sys.exit("REFUSED: the files differ from the manifest (one was added, removed or changed)")
    return commit


def build():
    fs = [p for p in K.PREREG.rglob("*") if p.is_file() and p != MANIFEST and not p.name.startswith(".")]
    fs += [p for p in (K.STUDY / "scripts").rglob("*") if p.is_file() and "__pycache__" not in p.parts and not p.name.startswith(".")]
    names = sorted(p.relative_to(K.ROOT).as_posix() for p in fs) + v68_files()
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
        f = K.ANCHOR / "osf_anchor_v1_38.json"
        if f.exists():
            sys.exit("REFUSED: the anchor exists")
        K.ANCHOR.mkdir(exist_ok=True)
        f.write_text(json.dumps({"study": "v1.38", "tag": K.PREREG_TAG, "commit": commit, "tag_object": remote(K.PREREG_TAG)[1]["refs/tags/" + K.PREREG_TAG],
                                 "osf": "ec6wh/methodology/v1_38", "written_utc": datetime.now(timezone.utc).isoformat(),
                                 "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest()}, indent=1) + "\n", encoding="utf-8")
        print("anchor written for", commit)
    else:
        sys.exit(__doc__)

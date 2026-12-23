#!/usr/bin/env python3
"""lock_v1_42.py -- the lock tag as origin has it, the manifest and the anchor file. No model is called.

--manifest   writes prereg/LOCK_MANIFEST_v1_42.sha256 (SHA-256 of every locked file)
--check      exit 1 if a file differs from the manifest, or if a key with codes lies in the kit
--anchor     once the tag is on origin: writes anchor/osf_anchor_v1_42.json naming the tag's commit
Not listed: DEVIATIONS.md (the tag fixes its text), data/, anchor/ and __pycache__.
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone

import config_v1_42 as K

MANIFEST = K.PREREG / "LOCK_MANIFEST_v1_42.sha256"


def _remote(tag):
    r = subprocess.run(["git", "ls-remote", "--tags", "origin", tag + "*"], cwd=K.STUDY, capture_output=True, text=True)
    return r.returncode, {ln.split("\t")[1]: ln.split("\t")[0] for ln in r.stdout.splitlines()}


def lock_commit(tag=K.PREREG_TAG):
    rc, sha = _remote(tag)
    t = "refs/tags/" + tag
    if rc or t not in sha:
        sys.exit(f"REFUSED: tag {tag} is not on origin; no reading is scored before the lock")
    commit = sha.get(t + "^{}", sha[t])
    if subprocess.run(["git", "diff", "--quiet", commit, "--", str(K.PREREG), str(K.STUDY / "scripts"), str(K.TOOL)], cwd=K.STUDY).returncode:
        sys.exit("REFUSED: a locked file differs from the tagged commit")
    return commit


def files():
    return sorted(p for d in (K.PREREG, K.STUDY / "scripts", K.TOOL) for p in d.rglob("*") if p.is_file() and p != MANIFEST and "__pycache__" not in p.parts and not p.name.startswith("."))


def build():
    return "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  osf/methodology/v1_42/{p.relative_to(K.STUDY).as_posix()}\n" for p in files())


def stray_key():
    return [p.name for p in files() if p.suffix == ".json" or b'"codes"' in p.read_bytes() and p.suffix != ".py"]


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--manifest"]:
        MANIFEST.write_text(build(), encoding="utf-8")
        print(build().count("\n"), "files in the manifest")
    elif a == ["--check"]:
        same = MANIFEST.exists() and MANIFEST.read_text(encoding="utf-8") == build()
        print("manifest up to date" if same else "manifest DIFFERS")
        if stray_key():
            print("STOP: codes in the kit:", stray_key())
        sys.exit(0 if same and not stray_key() else 1)
    elif a == ["--anchor"]:
        commit = lock_commit()
        if MANIFEST.read_text(encoding="utf-8") != build():
            sys.exit("REFUSED: the manifest differs from the files")
        K.ANCHOR.mkdir(exist_ok=True)
        (K.ANCHOR / "osf_anchor_v1_42.json").write_text(json.dumps(
            {"study": "v1.42", "tag": K.PREREG_TAG, "commit": commit, "tag_object": _remote(K.PREREG_TAG)[1]["refs/tags/" + K.PREREG_TAG],
             "osf": "ec6wh/v1_42", "written_utc": datetime.now(timezone.utc).isoformat(), "key_sha256": K.KEY_HASH.read_text().split()[0],
             "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest()}, indent=1) + "\n", encoding="utf-8")
        print("anchor written for", commit)
    else:
        sys.exit(__doc__)

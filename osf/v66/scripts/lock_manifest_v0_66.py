#!/usr/bin/env python3
"""lock_manifest_v0_66.py -- SHA-256 of every locked file, and the anchor file. No model is called.

(no option)  writes prereg/LOCK_MANIFEST_v0_66.sha256
--check      exit 1 if a file differs from the manifest
--anchor     after the tag is on origin: writes anchor/osf_anchor_v0_66.json naming the tag's commit
Not listed: DEVIATIONS.md (it grows by entries; the tag fixes its text at the lock), data/, __pycache__.
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone

import config_v0_66 as K

MANIFEST = K.PREREG / "LOCK_MANIFEST_v0_66.sha256"
DEPS = K.DEPS


def build():
    fs = [p for p in K.PREREG.iterdir() if p.is_file() and p != MANIFEST and "DRYRUN" not in p.name and not p.name.startswith(".")]
    fs += list((K.STUDY / "scripts").glob("*.py")) + list((K.STUDY / "scripts/tests").glob("*.py"))
    names = sorted(p.relative_to(K.ROOT).as_posix() for p in fs) + DEPS
    return "".join(f"{hashlib.sha256((K.ROOT / n).read_bytes()).hexdigest()}  {n}\n" for n in names)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--check"]:
        same = MANIFEST.exists() and MANIFEST.read_text(encoding="utf-8") == build()
        print("manifest up to date" if same else "manifest DIFFERS")
        sys.exit(0 if same else 1)
    if a == ["--anchor"]:
        from lock_v0_66 import lock_commit
        commit = lock_commit()
        if MANIFEST.read_text(encoding="utf-8") != build():
            sys.exit("REFUSED: manifest differs from the files")
        r = subprocess.run(["git", "ls-remote", "--tags", "origin", K.PREREG_TAG], cwd=K.ROOT, capture_output=True, text=True, check=True)
        tag_object = r.stdout.split()[0]      # all that the collector's guard sees for an annotated tag
        K.ANCHOR.mkdir(exist_ok=True)
        (K.ANCHOR / "osf_anchor_v0_66.json").write_text(json.dumps(
            {"tag": K.PREREG_TAG, "commit": commit, "tag_object": tag_object, "written_utc": datetime.now(timezone.utc).isoformat(),
             "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest()}, indent=1) + "\n", encoding="utf-8")
        print("anchor written for", commit)
    elif not a:
        MANIFEST.write_text(build(), encoding="utf-8")
        print(build().count("\n"), "files in the manifest")
    else:
        sys.exit(__doc__)

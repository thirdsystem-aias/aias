#!/usr/bin/env python3
"""lock_v1_37.py -- the lock manifest, the anchor file and the run guard. No model is called.

(no option)  writes prereg/LOCK_MANIFEST_v1_37.sha256
--check      exit 1 if a file differs from the manifest
--anchor     after the tag is on origin: writes anchor/osf_anchor_v1_37.json naming the tag's commit
Not listed: DEVIATIONS.md (it grows by entries; the tag fixes its text at the lock), anchor/, outputs/.
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[2]
TAG = "v1.37-prereg-r1"
MANIFEST = STUDY / "prereg" / "LOCK_MANIFEST_v1_37.sha256"
ANCHOR = STUDY / "anchor" / "osf_anchor_v1_37.json"


def build():
    fs = [f for d in ("prereg", "scripts") for f in (STUDY / d).rglob("*")
          if f.is_file() and f != MANIFEST and f.suffix != ".pyc" and not f.name.startswith(".")]
    return "".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(STUDY).as_posix()}\n" for f in sorted(fs))


def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True)


def lock_commit():
    """The tag's commit as origin has it. Refuses without the tag, or if a file in prereg/ or scripts/ differs from it."""
    r = git("ls-remote", "--tags", "origin", TAG + "*")
    sha = {x.split("\t")[1]: x.split("\t")[0] for x in r.stdout.splitlines()}
    t = "refs/tags/" + TAG
    if r.returncode or t not in sha:
        sys.exit(f"REFUSED: tag {TAG} is not on origin")
    commit = sha.get(t + "^{}", sha[t])
    if git("diff", "--quiet", commit, "--", str(STUDY / "prereg"), str(STUDY / "scripts")).returncode:
        sys.exit("REFUSED: a locked file differs from the tagged commit")
    if not MANIFEST.exists() or MANIFEST.read_text(encoding="utf-8") != build():
        sys.exit("REFUSED: the files differ from the manifest (a file was added, removed or changed)")
    return commit


def run_guard(out):
    """Tag on origin, unchanged files (inputs and pins included), an anchor that names the commit, no earlier result."""
    commit = lock_commit()
    if not ANCHOR.exists() or json.loads(ANCHOR.read_text(encoding="utf-8")).get("commit") != commit:
        sys.exit("REFUSED: the anchor file is missing or doesn't name the tag's commit")
    if out.exists():
        sys.exit("REFUSED: already run once")
    return commit


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--check"]:
        same = MANIFEST.exists() and MANIFEST.read_text(encoding="utf-8") == build()
        print("manifest up to date" if same else "manifest DIFFERS")
        sys.exit(0 if same else 1)
    if a == ["--anchor"]:
        commit = lock_commit()
        ANCHOR.parent.mkdir(exist_ok=True)
        ANCHOR.write_text(json.dumps({"tag": TAG, "commit": commit, "written_utc": datetime.now(timezone.utc).isoformat(),
                                      "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest()}, indent=1) + "\n", encoding="utf-8")
        print("anchor written for", commit)
    elif not a:
        MANIFEST.write_text(build(), encoding="utf-8")
        print(build().count("\n"), "files in the manifest")
    else:
        sys.exit(__doc__)

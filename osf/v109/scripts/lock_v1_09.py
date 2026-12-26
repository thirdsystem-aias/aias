"""lock_v1_09.py: manifest, the tag as origin has it, and the anchor file. Opens no answer.

--manifest   writes prereg/LOCK_MANIFEST_v1_09.sha256
--check      exit 1 if a file differs from it
--anchor     once the tag is on origin and the deposit is made: writes anchor/osf_anchor_v1_09.json
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone

import config_v1_09 as K

MANIFEST = K.PREREG / "LOCK_MANIFEST_v1_09.sha256"
ANCHOR = K.ANCHOR / "osf_anchor_v1_09.json"


def git(*a):
    r = subprocess.run(["git", *a], cwd=K.ROOT, capture_output=True, text=True)
    return r.returncode, r.stdout


def build():
    fs = [p for p in K.PREREG.rglob("*") if p.is_file() and p != MANIFEST and not p.name.startswith(".")]
    fs += [p for p in (K.STUDY / "scripts").rglob("*.py")]
    fs += [p for p in (K.STUDY / "texts").rglob("*") if p.is_file() and not p.name.startswith(".")]
    fs += [p for p in (K.STUDY / "review").rglob("*") if p.is_file() and p.suffix in (".py", ".json")]
    return "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(K.ROOT).as_posix()}\n" for p in sorted(fs))


def lock_commit():
    """The commit of the tag on origin. Refuses without it, or if a locked file has changed since."""
    rc, s = git("ls-remote", "--tags", "origin", K.PREREG_TAG + "*")
    sha = {x.split("\t")[1]: x.split("\t")[0] for x in s.splitlines()}
    t = "refs/tags/" + K.PREREG_TAG
    if rc or t not in sha:
        sys.exit(f"REFUSED: tag {K.PREREG_TAG} is not on origin; nothing is scored before the lock")
    commit = sha.get(t + "^{}", sha[t])
    if git("diff", "--quiet", commit, "--", str(K.PREREG), str(K.STUDY / "scripts"), str(K.STUDY / "review"), str(K.STUDY / "texts"))[0]:
        sys.exit("REFUSED: a locked file differs from the tagged commit")
    if not MANIFEST.exists() or MANIFEST.read_text() != build():
        sys.exit("REFUSED: the manifest differs from the files")
    return commit


def guard():
    """What the scorers call first."""
    commit = lock_commit()
    if not ANCHOR.exists() or json.loads(ANCHOR.read_text())["commit"] != commit:
        sys.exit("REFUSED: the anchor file is missing or names another commit")
    return commit


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--manifest"]:
        MANIFEST.write_text(build())
        print(build().count("\n"), "files; manifest", hashlib.sha256(MANIFEST.read_bytes()).hexdigest())
    elif a == ["--check"]:
        same = MANIFEST.exists() and MANIFEST.read_text() == build()
        print("manifest up to date" if same else "manifest DIFFERS")
        sys.exit(not same)
    elif a == ["--anchor"]:
        c = lock_commit()
        K.ANCHOR.mkdir(exist_ok=True)
        ANCHOR.write_text(json.dumps({"study": "v1.09", "tag": K.PREREG_TAG, "commit": c, "osf": "ec6wh/v109", "written_utc": datetime.now(timezone.utc).isoformat(),
                                      "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest()}, indent=1) + "\n")
        print("anchor written for", c)
    else:
        sys.exit(__doc__)

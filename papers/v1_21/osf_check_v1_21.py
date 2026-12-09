#!/usr/bin/env python3
"""
osf_check_v1_21.py - lists the OSF deposit of v1.21 and v1.33 (project ec6wh, osfstorage methodology/v1_21 and
methodology/v1_33) through the public OSF API (read only), and checks each deposited file's SHA-256
(extra.hashes.sha256) against the same path in git (osf/<path>) on this branch, origin/v1.21-u0 or
origin/sentiment-typology-prereg. Output: osf_deposit_check_v1_21.json (read by fill_paper_v1_21.py).
"""
import hashlib
import json
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
NODE = "ec6wh"
BASE = f"https://api.osf.io/v2/nodes/{NODE}/files/osfstorage/"
REFS = ("HEAD", "origin/v1.21-u0", "origin/sentiment-typology-prereg")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "osf-deposit-check"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)


def items(url):
    while url:
        d = get(url)
        yield from d["data"]
        url = d["links"].get("next")


def child(folder_url, name):
    return next((x for x in items(folder_url) if x["attributes"]["name"] == name), None)


def walk(folder, prefix, out):
    for x in items(folder["relationships"]["files"]["links"]["related"]["href"]):
        a = x["attributes"]
        if a["kind"] == "folder":
            walk(x, prefix + a["name"] + "/", out)
        else:
            out.append({"path": prefix + a["name"], "sha256": a["extra"]["hashes"].get("sha256"), "size": a["size"]})


def git_sha(ref, path):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:{path}"], capture_output=True)
    return hashlib.sha256(r.stdout).hexdigest() if r.returncode == 0 else None


def main() -> int:
    meth = child(BASE, "methodology")
    files = []
    for sub in ("v1_21", "v1_33"):
        f = child(meth["relationships"]["files"]["links"]["related"]["href"], sub)
        if f is None:
            sys.exit(f"methodology/{sub} not found on OSF")
        walk(f, f"methodology/{sub}/", files)
    for o in files:
        o["git"] = {}
        for ref in REFS:
            s = git_sha(ref, "osf/" + o["path"])
            if s is not None:
                o["git"][ref] = s == o["sha256"]
        o["match"] = bool(o["git"]) and all(o["git"].values())
    doc = {"node": NODE, "checked_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "files": files, "n_files": len(files), "n_match": sum(o["match"] for o in files),
           "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE / "osf_deposit_check_v1_21.json").write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    print(f"{doc['n_match']} of {doc['n_files']} deposited files match git")
    for o in files:
        if not o["match"]:
            print("NO MATCH:", o["path"], o["git"])
    return 0


if __name__ == "__main__":
    sys.exit(main())

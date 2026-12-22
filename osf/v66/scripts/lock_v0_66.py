#!/usr/bin/env python3
"""lock_v0_66.py -- the lock tag as origin has it, and the public random value drawn after the deposit.

--draw-seed DEPOSIT_UTC   (after the OSF deposit; needs the network, no key, no cost) DEPOSIT_UTC is the time OSF gives for
    the anchor file, as YYYY-MM-DDTHH:MM:SSZ. Writes anchor/seed_v0_66.json once and never overwrites it.
Source: the drand beacon "quicknet" (public randomness, one value every 3 seconds). Rule: the first round published 600
seconds or more after DEPOSIT_UTC. Nobody can know it at the deposit.
"""
import hashlib
import json
import math
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone

import config_v0_66 as K

CHAIN = "52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971"
GENESIS, PERIOD, WAIT = 1692803367, 3, 600
URL = "https://api.drand.sh/{chain}/public/{n}"
SEED_FILE = K.ANCHOR / "seed_v0_66.json"


def lock_commit(tag=K.PREREG_TAG):
    r = subprocess.run(["git", "ls-remote", "--tags", "origin", tag + "*"], cwd=K.ROOT, capture_output=True, text=True)
    sha = {ln.split("\t")[1]: ln.split("\t")[0] for ln in r.stdout.splitlines()}
    t = "refs/tags/" + tag
    if r.returncode or t not in sha:
        sys.exit(f"REFUSED: tag {tag} is not on origin; nothing runs before the lock")
    commit = sha.get(t + "^{}", sha[t])
    d = subprocess.run(["git", "diff", "--quiet", commit, "--", str(K.PREREG), str(K.STUDY / "scripts"), *K.DEPS], cwd=K.ROOT)
    if d.returncode:
        sys.exit("REFUSED: a locked file differs from the tagged commit")
    return commit


def git_bytes(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, check=True).stdout


def round_for(deposit_utc):
    """Number of the first round whose time is at least WAIT seconds after the deposit (round 1 is at GENESIS)."""
    t = datetime.strptime(deposit_utc, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp() + WAIT
    return math.ceil((t - GENESIS) / PERIOD) + 1


def round_time(n):
    return GENESIS + (n - 1) * PERIOD


def check_round(obj, n):
    """The beacon's value is the SHA-256 of its signature; refuse anything else."""
    if obj.get("round") != n or hashlib.sha256(bytes.fromhex(obj["signature"])).hexdigest() != obj["randomness"]:
        raise ValueError("the beacon's answer fails its own check")
    return obj["randomness"]


def draw(deposit_utc, fetch=None, now=None, path=None):
    path = path or SEED_FILE
    if path.exists():
        sys.exit(f"REFUSED: {path} exists; the seed is drawn once")
    n = round_for(deposit_utc)
    now = now or datetime.now(timezone.utc).timestamp()
    if now < round_time(n) + PERIOD:
        sys.exit(f"WAIT: round {n} is published in {round_time(n) - now:.0f} s")
    url = URL.format(chain=CHAIN, n=n)
    obj = json.loads((fetch or (lambda u: urllib.request.urlopen(u, timeout=30).read()))(url))
    rec = {"source": "drand quicknet", "url": url, "deposit_utc": deposit_utc, "round": n, "randomness": check_round(obj, n),
           "signature": obj["signature"], "drawn_utc": datetime.fromtimestamp(now, timezone.utc).isoformat()}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    return rec


def seed(purpose, path=None):
    """Integer seed for one named use; refuses if the public value was not drawn."""
    path = path or SEED_FILE
    if not path.exists():
        sys.exit("REFUSED: the public random value has not been drawn (lock_v0_66.py --draw-seed)")
    v = json.loads(path.read_text(encoding="utf-8"))["randomness"]
    return int(hashlib.sha256(f"{v}|{purpose}".encode()).hexdigest(), 16)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "--draw-seed":
        sys.exit(__doc__)
    lock_commit()
    print(draw(sys.argv[2]))

"""inputs_v1_45.py -- v0.80's published coding as shares. Refuses while v0.80's own result isn't public. Only the scorers call it, after the guard."""
import csv
import io
import json
import subprocess
import sys
from collections import defaultdict
from datetime import datetime

import numpy as np

import config_v1_45 as K


def git(*a):
    r = subprocess.run(["git", "-C", str(K.ROOT), *a], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def in_time(commit):
    """This study's anchor has to be older than v0.80's first call. Reads the times in the raw file and nothing else of it."""
    raw = git("show", f"{commit}:{K.RAW}")
    times = [json.loads(x).get("started_utc") for x in (raw or b"").decode("utf-8").splitlines() if x.strip()]
    if not any(times):
        sys.exit("REFUSED: v0.80's raw file gives no time of a first call")
    first = min((t for t in times if t), key=datetime.fromisoformat)
    mine = json.loads((K.ANCHOR / "osf_anchor_v1_45.json").read_text())["written_utc"]
    if not datetime.fromisoformat(mine) < datetime.fromisoformat(first):
        sys.exit(f"REFUSED: anchored {mine}, after v0.80's first call {first}; these answers are no unseen test")
    return {"anchored_utc": mine, "first_call_utc": first}


def fetch():
    """-> (commit of v0.80 read, coded rows, joins, ties)"""
    commit = git("rev-parse", "--verify", K.TEST_REF)
    if commit is None:
        sys.exit("REFUSED: v0.80's branch isn't here; fetch it first")
    commit = commit.decode().strip()
    if git("cat-file", "-e", f"{commit}:{K.RESULT}") is None:
        sys.exit("REFUSED: v0.80 has no published result yet")
    if git("merge-base", "--is-ancestor", K.TEST_TAG, commit) is None:
        sys.exit("REFUSED: v0.80's collection isn't closed")
    def rows(p):
        b = git("show", f"{commit}:{p}")
        return [] if b is None else list(csv.DictReader(io.StringIO(b.decode("utf-8"))))
    return commit, rows(K.CODED), rows(K.JOINS), rows("osf/v80/prereg/ties_v0_80.csv")


def usable(coded):
    """Categories in which each of the three models gave 90% of its 48 answers (v0.80's rule) and all three answered 8 questions of every set."""
    who, out = defaultdict(set), []
    for r in coded:
        if r["set"] in K.SETS:
            who[r["category"], r["set"], r["model"]].add(r["question"])
    for c in K.CATEGORIES:
        enough = all(sum(len(who[c, s, m]) for s in K.SETS) >= K.MIN_ANSWERED * K.PER_SET * len(K.SETS) for m in K.MODELS)
        if enough and all(len(set.intersection(*(who[c, s, m] for m in K.MODELS))) >= K.MIN_PER_SET for s in K.SETS):
            out.append(c)
    return out


def cubes(coded, joins, models=K.MODELS):
    """{category: (names, {set: array brand x question})} for the usable categories. A question counts if all the models answered it.
    The file of joins gives a name as the answers print it; in the codes a name outside v0.80's list has a ~ in front."""
    J = {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in joins}
    got = {}
    for r in coded:
        if r["set"] in K.SETS and r["model"] in models:
            named = {J.get((r["category"], b), b) for b in r["brands"].split("|") if b}
            got.setdefault((r["category"], r["set"], r["question"]), {})[r["model"]] = named - {""}
    out = {}
    for c in usable(coded):
        full = {k: v for k, v in got.items() if k[0] == c and len(v) == len(models)}
        names = sorted({b for v in full.values() for s in v.values() for b in s})
        x = {s: np.array([[np.mean([b in v[m] for m in models]) for b in names] for k, v in sorted(full.items()) if k[1] == s]).T for s in K.SETS}
        out[c] = (names, x)
    return out

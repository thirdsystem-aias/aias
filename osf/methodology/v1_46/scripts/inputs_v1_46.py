"""inputs_v1_46.py -- the answers of the test, read with git at fixed commits and checked against their SHA-256.

--check  prints how many answers, questions and brands there are, and how many cells differ from v0.44's published codes. It prints no brand and no rate.
"""
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
import unicodedata
from collections import defaultdict

import config_v1_46 as K

LINK = re.compile(r"\[([^\]]*)\]\(\s*(?:<[^>]*>|(?:[^()\s]|\([^()\s]*\))+)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)")
URL = re.compile(r"https?://[^\s<>\"'\])]+", re.I)
MARKS = str.maketrans({"\u2018": "'", "\u2019": "'", "\u02bc": "'", "\u2010": "-", "\u2011": "-", "\u2012": "-", "\u00a0": " ", "\u202f": " "})


def blob(commit, path):
    b = subprocess.run(["git", "-C", str(K.ROOT), "show", f"{commit}:{path}"], capture_output=True, check=True).stdout
    pins = json.loads((K.PREREG / "input_pins_v1_46.json").read_text())
    if hashlib.sha256(b).hexdigest() != pins[f"{commit}:{path}"]:
        sys.exit(f"REFUSED: {path} differs from its pin")
    return b.decode("utf-8-sig")


def clean(s):
    return unicodedata.normalize("NFC", URL.sub(" ", LINK.sub(r"\1", s or ""))).translate(MARKS)


def registry(c):
    """{unit: [patterns]} by v0.44's rule: an accepted name as a whole word, with its capitals where the registry asks for them."""
    rows = csv.DictReader(io.StringIO(blob(K.C044, f"osf/v44/registries/{K.REGISTRY[c]}.csv")))
    return {r["unit_id"]: [re.compile(r"(?<![^\W_])" + re.escape(unicodedata.normalize("NFC", a.strip()).translate(MARKS)) + r"(?![^\W_])", re.I if r["match_rule"].strip() == "ci" else 0)
                           for a in r["aliases"].split("|") if a.strip()] for r in rows}


def ordered(text, reg):
    """The listed brands of an answer, in the order of their first mention."""
    t, at = clean(text), {}
    for u, rx in reg.items():
        hits = [m.start() for m in (x.search(t) for x in rx) if m]
        if hits:
            at[u] = min(hits)
    return sorted(at, key=lambda u: (at[u], u))


def usable(r):
    return r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error") and r["condition"] == "S0" and r.get("served_ok", True) and r.get("phase") != "A"


def nested(cells):
    """{(question, AI): [answers]} -> questions in alphabetical order, AIs in alphabetical order. Every AI has to have answered every question."""
    qs, ais = sorted({q for q, _ in cells}), sorted({m for _, m in cells})
    if len(ais) != 3 or any(len(cells.get((q, m), [])) != K.RUNS for q in qs for m in ais):
        sys.exit("REFUSED: a question lacks answers")
    return [[cells[(q, m)] for m in ais] for q in qs]


def load():
    """{category: (brands, [set 1, set 2])}. Services: the six questions of v0.44, then the 14 situations of v1.28. Headphones and cars: v1.29's two sets of 14."""
    out, ids = {}, {}
    raw = [[json.loads(x) for x in blob(*p).splitlines() if x.strip()] for p in (K.SIX, K.SITUATIONS)]
    for c in K.SERVICES:
        reg, sets = registry(c), []
        for rs in raw:
            last = {r["call_id"]: r for r in rs if r["substrate"] == c and usable(r) and not r["probe_id"].endswith("-C0")}
            cells = defaultdict(list)
            for i in sorted(last):
                a = ordered(last[i]["text"], reg)
                ids[(c, i)] = set(a)
                cells[(last[i]["probe_id"], last[i]["model_requested"])].append(a)
            sets.append(nested(cells))
        out[c] = (sorted(reg), sets)
    got, names = defaultdict(dict), defaultdict(set)
    for r in csv.DictReader(io.StringIO(blob(*K.CODED129))):
        if r["substrate"] in K.PRODUCTS and r["probe_id"][:2] in ("P0", "P1"):
            names[r["substrate"]].add(r["brand"])
            got[(r["substrate"], r["probe_id"][:2], r["probe_id"], r["model"], int(r["run"]))][r["brand"]] = r["mentioned"] == "1"
    for c in K.PRODUCTS:
        sets = []
        for s in ("P0", "P1"):
            cells = defaultdict(list)
            for k in sorted(k for k in got if k[:2] == (c, s)):
                if set(got[k]) != names[c]:
                    sys.exit("REFUSED: an answer isn't coded for every brand")
                cells[(k[2], k[3])].append(sorted(b for b, x in got[k].items() if x))      # no order in this table: only share and mentions are used
            sets.append(nested(cells))
        out[c] = (sorted(names[c]), sets)
    return out, ids


if __name__ == "__main__" and sys.argv[1:] == ["--check"]:
    data, ids = load()
    print("answers", sum(len(ai) for _, s in data.values() for t in s for q in t for ai in q))
    for c, (b, s) in data.items():
        print(c, len(b), "brands,", [len(t) for t in s], "questions")
    cells = diff = 0
    for r in csv.DictReader(io.StringIO(blob(*K.CODED044))):
        if (r["substrate"], r["call_id"]) in ids:
            cells += 1
            diff += (r["brand"] in ids[(r["substrate"], r["call_id"])]) != (r["mentioned"] == "1")
    print("against v0.44's published codes:", cells, "cells,", diff, "differ")

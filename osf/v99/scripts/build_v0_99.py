#!/usr/bin/env python3
"""build_v0_99.py -- draws the searches, puts the sets together and writes the questions.
--write   prereg/probes_v0_99.jsonl. Without it: says whether the file comes out the same.
The searches in prereg/searches_v0_99.csv are Amazon's, word for word (Apache License 2.0, see prereg/inputs/). The sentences in prereg/twins_v0_99.csv
were written by Claude Opus 5.6 before any answer. Our own questions are v0.80's, word for word."""
import csv
import hashlib
import json
import re
import sys

import config_v0_99 as K


# the kind of a search, by its words; the first that fits
KINDS = [("best", r"\b(best|top (rated|seller)|good)\b"), ("popular", r"\bpopular\b"), ("price", r"\b(cheap|sale|clearance|under \$?\d|dollar|budget|affordable)\b"),
         ("buyer", r"\b(m[ae]n'?s?|wom[ae]n'?s?|ladies|girl'?s?|boy'?s?|kids?|bab(y|ys|ies)|toddlers?|youth|teens?|adults?|infants?|beginners?|guys|husky|petite|big (&|and) tall|plus|maternity|pregnancy|\dt|humans|blondes?)\b"),
         ("occasion", r"\b(work(ing)?|travel|camp(er|ing)|backpacking|hunting|ski|snowboard|running|winter|fall|autumn|international|rv|weekender|dorm|night|day|flight|trip)\b")]


def kind(search):
    s = search.lower().replace("\u2019", "'")
    return next((k for k, r in KINDS if re.search(r, s)), "feature")


def rows(name):
    return list(csv.DictReader((K.PREREG / name).open(encoding="utf-8")))


def place(query_id):
    """The draw: searches stand in the order of this sum. Anybody can repeat it with the numbers alone."""
    return hashlib.sha256(f"{K.SEED_DRAW}|{query_id}".encode()).hexdigest()


def ours():
    """Eight of v0.80's twelve questions from the grid, from OpenAI and from Google, by the same kind of draw."""
    q = {}
    for x in (K.PREREG / "inputs" / "v80_questions.jsonl").read_text(encoding="utf-8").splitlines():
        p = json.loads(x)
        q.setdefault((p["category"], p["set"]), []).append(p)
    return {k: drawn_p(v)[:K.N_EACH] for k, v in q.items()}


def drawn_p(ps):
    return sorted(ps, key=lambda p: place(p["question"]))


def probes():
    out, own = [], ours()
    S, T = {}, {(r["category"], int(r["place"])): r["sentence"] for r in rows("twins_v0_99.csv")}
    for r in rows("searches_v0_99.csv"):
        S.setdefault(r["category"], []).append(r)

    def add(phase, frame, c, n, prompt, ref):
        out.append({"substrate": c, "phase": phase, "probe_id": f"{c}-{frame}-{n:03d}", "brand_id": None, "frame_id": frame, "runs": [1], "system": None, "ref": ref, "prompt": prompt})
    for i_, c in enumerate(K.CATEGORIES):
        main = "1" if i_ < K.FIRST else "2"
        s = sorted(S[c], key=lambda r: int(r["place"]))
        for i, r in enumerate(s):
            n = i + 1
            if n <= K.N_PEOPLE:
                add(main, "people", c, n, f"{r['search'].rstrip(' .,')}. {K.ASK} {K.ENDING}", r["query_id"])
            else:
                add("4", "more", c, n, f"{r['search'].rstrip(' .,')}. {K.ASK} {K.ENDING}", r["query_id"])
            if n <= K.N_TWINS:
                add(main, "twins", c, n, f"{T[c, n]} {K.ASK} {K.ENDING}", r["query_id"])
            if n <= K.N_BARE:
                add("3", "bare", c, n, f"{r['search'].rstrip(' .,')}. {K.ENDING}", r["query_id"])
        n = 0
        for a in K.OURS:
            for p in own[c, a]:
                n += 1
                add(main, "ours", c, n, p["prompt"], p["question"])
    return out


def text():
    return "".join(json.dumps(p, ensure_ascii=False) + "\n" for p in probes())


if __name__ == "__main__":
    f = K.PREREG / "probes_v0_99.jsonl"
    t = text()
    if sys.argv[1:] == ["--write"]:
        f.write_text(t, encoding="utf-8")
    same = f.exists() and f.read_text(encoding="utf-8") == t
    n = t.count("\n")
    print(f"{len(K.CATEGORIES)} categories, {n} questions, {n * len(K.MODELS)} calls; " + ("comes out the same" if same else "DIFFERENT from the file"))
    sys.exit(0 if same and n == K.N_PROBES else 1)

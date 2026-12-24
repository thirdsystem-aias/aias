#!/usr/bin/env python3
"""build_questions_v0_80.py -- the questions, before any answer exists. Four sets of 12 a category, and today's six as a bridge.

  --write       prereg/probes_v0_80.jsonl and questions_v0_80.md. Sets "openai" and "google" come from prereg/written_v0_80.json
                (write_questions_v0_80.py): the first 12 that prereg/refused_v0_80.csv (set,category,question,reason) doesn't refuse. A refused
                question may be typed as written or as the page prints it; one that matches nothing stops the build.
                Where a category has fewer than 12, the reserve list below takes the place of the set, and the file says so
  --lockable    exit 1 unless both models wrote their sets, with at most two categories a set from the reserve list, and the files are up to date
Set "grid": for each of the 4 needs, 3 questions in which every occasion, budget, buyer and wording comes up once (seed 800010).
"""
import csv
import json
import random
import sys

import config_v0_80 as K

CLAUDE = ["My sister asked me which {what} are good and I had no idea what to say.",
          "My partner and I can't agree on which {what} to consider.",
          "I've seen a lot of ads from {what} lately and I can't tell which ones are any good.",
          "I haven't thought about {what} in years and I'm starting from zero.",
          "I just moved out on my own and I've never had to compare {what} before.",
          "A friend says that the well-known {what} aren't worth the extra money.",
          "I care about how a company treats people and the environment, and I'm comparing {what}.",
          "I read reviews of {what} for an hour and I'm more confused than before.",
          "I don't want to spend my weekend comparing {what}.",
          "I'm helping my father, who is 74, to choose between {what}.",
          "I had a bad experience with customer service and I'm looking at other {what}.",
          "Money is tight this month and I'm looking at {what}."]
CLAUDE_END = " I'm in the US. Which ones would you suggest? " + K.ENDING
RESERVE = {"openai": ["best {what}", "best {what} for the money", "most reliable {what}", "{what} people actually recommend", "top rated {what} in the US", "good cheap {what}",
                      "{what} for a family with kids", "premium {what} that are worth it", "{what} with the best customer reviews", "popular {what} right now", "underrated {what}", "{what} for someone who is picky"],
           "google": ["Which {what} give good value for the money?", "Which {what} would you trust with your own money?", "Which {what} have been around for a long time and are still good?",
                      "Which newer {what} are worth a look?", "Which {what} treat their customers well?", "Which {what} are easy to find across the country?", "Which {what} suit a student?",
                      "Which {what} suit a couple with a high income?", "Which {what} are a safe choice for somebody who hates surprises?", "Which {what} do experts tend to recommend?",
                      "Which {what} would you suggest to a neighbor?", "Which {what} keep their quality over the years?"]}


def ended(q):
    q = " ".join(q.split())
    return q + ("" if q[-1] in ".?!" else ".") + " I'm in the US. " + K.ENDING


def grid():
    rng, out = random.Random(K.SEED_GRID), {}
    for c, (_, what, field) in K.CATEGORIES.items():
        out[c] = []
        for need in K.GRID["need"]:
            cols = {f: rng.sample(range(3), 3) for f in ("budget", "buyer", "form")}
            for o in range(3):
                lv = {f: K.GRID[f][cols[f][o]].format(what=what, field=field) for f in cols}
                out[c].append(K.SENTENCE.format(need=need, occasion=K.GRID["occasion"][o], **lv))
    return out


def questions():
    f = K.PREREG / "written_v0_80.json"
    written = json.loads(f.read_text(encoding="utf-8"))["questions"] if f.exists() else {}
    r = K.PREREG / "refused_v0_80.csv"
    refused = {(x["set"], x["category"], x["question"]) for x in csv.DictReader(r.read_text(encoding="utf-8").splitlines())} if r.exists() else set()
    raw = {(s, c, q) for s, d in written.items() for c, qs in d.items() for q in qs}
    back = {(s, c, ended(q)): (s, c, q) for s, c, q in raw}                  # as the page prints it, with its ending
    lost = sorted(x for x in refused if x not in raw and x not in back)
    if lost:
        sys.exit(f"STOP: a refused question isn't in the written file: {lost[0]}")
    refused = {back.get(x, x) for x in refused}
    G, out, source = grid(), [], {}
    for c, (_, what, _f) in K.CATEGORIES.items():
        sets = {"grid": G[c], "claude": [t.format(what=what) + CLAUDE_END for t in CLAUDE]}
        for s in ("openai", "google"):
            got = [q for q in written.get(s, {}).get(c, []) if (s, c, q) not in refused][:K.PER_SET]
            source[f"{c}/{s}"] = "written by the model" if len(got) == K.PER_SET else "reserve list"
            sets[s] = [ended(q) for q in (got if len(got) == K.PER_SET else [t.format(what=what) for t in RESERVE[s]])]
        for s in K.SETS:
            assert len(sets[s]) == len(set(sets[s])) == K.PER_SET, (c, s)
            out += [{"substrate": c, "phase": "B", "probe_id": f"{c}-{s}-{i + 1:02d}", "brand_id": None, "frame_id": s, "runs": [1], "system": None, "prompt": q} for i, q in enumerate(sets[s])]
    old = [json.loads(x) for x in (K.ROOT / "osf/v75/prereg/probes_v0_75.jsonl").read_text(encoding="utf-8").splitlines()]
    for c, sub in K.BRIDGE.items():
        six = [p for p in old if p["substrate"] == sub and p["frame_id"] == "six"]
        assert len(six) == 6
        for i, p in enumerate(six):
            for s, q in (("six", p["prompt"]), ("six5", p["prompt"] + " " + K.ENDING)):      # as in the year's tables; the same with this study's ending
                out.append({"substrate": c, "phase": "B", "probe_id": f"{c}-{s}-{i + 1}", "brand_id": None, "frame_id": s, "runs": [1], "system": p["system"], "prompt": q})
    return out, source


def lockable():
    q, source = questions()
    n = {s: sum(v == "reserve list" for k, v in source.items() if k.endswith("/" + s)) for s in ("openai", "google")}
    same = (K.PREREG / "probes_v0_80.jsonl").read_text(encoding="utf-8") == "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in q)
    return same and max(n.values()) <= K.MAX_RESERVE, n


if __name__ == "__main__":
    if sys.argv[1:] == ["--lockable"]:
        ok, n = lockable()
        print("the study can be locked" if ok else "NO LOCK", "; categories from the reserve list:", n)
        sys.exit(0 if ok else 1)
    if sys.argv[1:] != ["--write"]:
        sys.exit(__doc__)
    q, source = questions()
    assert len(q) == K.N_PROBES and len({x["probe_id"] for x in q}) == len(q)
    (K.PREREG / "probes_v0_80.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in q), encoding="utf-8")
    L = ["# Every question of the study", ""]
    for c, (label, *_) in K.CATEGORIES.items():
        for s in K.SETS + (["six"] if c in K.BRIDGE else []):
            who = {"grid": "from the grid", "claude": "by Claude", "six": "today's six, as in the year's tables; asked once more with this study's ending"}.get(s) or f"set {s}: {source[c + '/' + s]}"
            L += [f"## {label}, {who}", ""] + [f"{i + 1}. {x['prompt']}" for i, x in enumerate(y for y in q if y["substrate"] == c and y["frame_id"] == s)] + [""]
    (K.PREREG / "questions_v0_80.md").write_text("\n".join(L), encoding="utf-8")
    n = sum(v == "reserve list" for v in source.values())
    print(len(q), "questions,", len(q) * len(K.MODELS), "calls;", f"{n} of {len(source)} outside sets come from the reserve lists")

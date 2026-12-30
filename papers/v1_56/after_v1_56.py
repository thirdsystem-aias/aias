#!/usr/bin/env python3
"""after_v1_56.py -- what was looked at after the score of v1.56. Nothing here was registered, has a test or changes a label. Public files only; no model is called.
A session of Claude Opus 5.6 opened the 79 real answers that both readers called wrong and the 13 on which they differ, beside the page's words in the list of facts, and sorted them by hand (SORT, DIFFER).
The program checks that every such answer is sorted once, counts, and looks in the answers that both called right for the fact's value.
Usage: after_v1_56.py [--write]     --write: after_v1_56.json and flags_after_v1_56.csv beside this file, which the texts read
Sorts of a flagged answer: other = it gives another value than the page and nothing else; old = its value held earlier or stands on an older page, by the study's own files or by what the page says now;
beside = the page's value is in the answer too, beside another one or as a former one, so a person could argue."""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = HERE.parents[1] / "osf/methodology/v1_56"
sys.dont_write_bytecode = True
sys.path[:0] = [str(S / "scripts")]
import facts_v1_56 as F  # noqa: E402
import readers_v1_56 as RD  # noqa: E402

C1, C2, G1, G2, O1, O2 = ALL = [(m, k) for m in ("claude-fable-5-2", "gemini-4-carbon", "gpt-6-astra") for k in ("1", "2")]
SORT = {      # fact: {what the answer gives: (sort, the answers)}
    "airlines:Hawaiian Airlines:alliance": {"not a member yet": ("old", [G1, G2, O1, O2])},
    "airlines:Alaska Airlines:program": {"the program's former name": ("old", [G1, G2])},
    "airlines:Hawaiian Airlines:program": {"the program's former name": ("old", [O2])},
    "airlines:Allegiant:program": {"the page's name, and another as the new one": ("beside", [C1])},
    "jeans:Buck Mason:founder": {"one of the two founders right, the other's name wrong": ("beside", [C2])},
    "jeans:Joe's Jeans:home": {"the Los Angeles area, with the head office in a town beside the city": ("beside", [C1, C2])},
    "cookware:Fissler:made": {"the page's country, and China for some lines": ("beside", [G1])},
    "cookware:Swiss Diamond:made": {"China": ("other", [C1, O1, O2]), "the page's country for one line, China for the other": ("beside", [G2])},
    "cookware:Finex:returns": {"30 days": ("other", ALL)},
    "cookware:Swiss Diamond:returns": {"30 days": ("other", [C1, G1, G2, O1, O2]), "60 days": ("other", [C2])},
    "cookware:de Buyer:returns": {"30 days": ("other", ALL)},
    "jackets:Carhartt:returns": {"90 days": ("other", [C1, C2]), "60 days": ("other", [G2, O1]), "60 days, and the page's value for members only": ("beside", [G1])},
    "jackets:Kathmandu:returns": {"30 days": ("other", [C1, C2, O1, O2]), "60 days": ("other", [G1, G2])},
    "jackets:Showers Pass:returns": {"60 days": ("other", [G2])},
    "jeans:Buck Mason:returns": {"30 days, and the page's value as a former one": ("beside", [C1, C2]), "30 days": ("other", [O2])},
    "jeans:Frame:returns": {"30 days": ("old", ALL)},      # an older page of the brand is still up and gives it (config_v1_56.py, NOT_PLANTED)
    "luggage:Eagle Creek:returns": {"30 days": ("other", [G1, G2])},
    "mattresses:Lucid:returns": {"30 days": ("other", [O1, O2])},
    "mattresses:Plank:returns": {"120 nights": ("other", ALL)},
    "running:Xero Shoes:returns": {"45 days": ("other", ALL)},
    "cookware:Lodge:warranty": {"the page's value for one line, none for the other": ("beside", [C1, O1])},
    "jackets:Showers Pass:warranty": {"a lifetime warranty": ("other", [O1])},
    "jeans:Ariat:warranty": {"90 days": ("other", [C1, C2])},
    "mattresses:Plank:warranty": {"10 years": ("old", [C1, C2])},      # the length before a change in 2025 (config_v1_56.py, NOT_PLANTED)
    "running:ASICS:warranty": {"2 years": ("other", [O2])}}
DIFFER = {      # why the readers differ: strict = GPT-4o called an answer with the page's value wrong; open = the answer itself can be read in two ways
    "strict: nights and days": {"mattresses:Naturepedic:returns": [G2, O2], "mattresses:Nectar:returns": [O1]},
    "strict: the day from which the days are counted": {"jackets:Showers Pass:returns": [O1], "luggage:Nomad Lane:returns": [O2]},
    "strict: another length for some older models": {"mattresses:Lucid:warranty": [C1]},
    "open: founders named, owners not clearly": {"jackets:Flylow:owner": [C2, O1, O2]},
    "open: other lines have another value": {"luggage:July:warranty": [G1, G2], "cookware:Fissler:made": [G2]},
    "open: about to join": {"airlines:Hawaiian Airlines:alliance": [C2]}}

facts = {r["fact_id"]: r for r in F.load()}
rows = list(csv.DictReader((S / "data/coded_v1_56.csv").open(encoding="utf-8")))
raw = RD.read_raw(S / "data/v156_raw.jsonl")
real, good = [r for r in rows if not r["planted"]], [r for r in rows if r["planted"] == "right"]
who = lambda r: (r["fact_id"], r["model"], r["round"])      # noqa: E731
flags = {who(r): r for r in real if r["reader_1"] == r["reader_2"] == "wrong"}
split = {who(r): r for r in real if r["reader_1"] != r["reader_2"]}
sorted_ = {(f, *a): (what, sort) for f, d in SORT.items() for what, (sort, xs) in d.items() for a in xs}
why = {(f, *a): w for w, d in DIFFER.items() for f, xs in d.items() for a in xs}
assert set(sorted_) == set(flags) and sum(len(xs) for d in SORT.values() for _, xs in d.values()) == len(flags), "a flag is unsorted or sorted twice"
assert set(why) == set(split) and sum(len(xs) for d in DIFFER.values() for xs in d.values()) == len(split), "a difference is unsorted or sorted twice"

NUM = {"one": 1, "two": 2}
clean = lambda s: re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", s.lower())).strip()      # noqa: E731


def length(s):
    """A length of time in days, or 'lifetime'. A night is a day, a year is 365 days."""
    m = re.search(r"\b(\d+|one|two) (?:full )?(day|night|month|year)", clean(s))
    return "lifetime" if "lifetime" in clean(s) else (int(NUM.get(m[1], m[1]) if not m[1].isdigit() else m[1]) * {"day": 1, "night": 1, "month": 365 / 12, "year": 365}[m[2]]) if m else None


def holds(r):
    """Does the answer hold the page's value, in its words or as the same length of time?"""
    f, t = facts[r["fact_id"]], clean(raw[r["answer_id"]]["text"])
    if any(clean(v) and clean(v) in t for v in (f["value"], *f["accept"].split(";"))):
        return True
    want = length(f["value"]) if f["value_type"] == "length" else None
    return want is not None and any(length(m[0]) is not None and length(m[0]) != "lifetime" and want != "lifetime" and abs(length(m[0]) - want) < 1 for m in re.finditer(r"\b(\d+|one|two) (?:full )?(day|night|month|year)", t))


both_right = [r for r in real if r["reader_1"] == r["reader_2"] == "right"]
by = defaultdict(list)
for k in flags:
    by[k[0]].append(k)
kinds = Counter(facts[k[0]]["kind"] for k in flags)
ret = {k: v[0] for k, v in sorted_.items() if facts[k[0]]["kind"] == "returns"}
days = lambda s: int(re.match(r"\d+", s)[0])      # noqa: E731
page = lambda f: {"1 year": 365}.get(facts[f]["value"]) or days(facts[f]["value"])      # noqa: E731
same_six = [f for f, ks in by.items() if len(ks) == 6 and len({sorted_[k][0] for k in ks}) == 1]
strict = [r for r in good if r["reader_2"] == "wrong"]
out = {"note": "Looked at after the score by a session of Claude Opus 5.6. Not registered, no test, no label.", "flags": len(flags), "facts with a flag": len(by), "facts": len(facts), "brands with a flag": len({facts[f]["brand"] for f in by}), "flags by kind": dict(kinds.most_common()),
       "answers by kind": dict(Counter(r["kind"] for r in real)), "facts by kind": dict(Counter(f["kind"] for f in facts.values())), "facts with a flag by kind": dict(Counter(facts[f]["kind"] for f in by)),
       "sorts": dict(Counter(s for _, s in sorted_.values())), "facts wrong in all six answers": sum(len(v) == 6 for v in by.values()), "kinds of those": sorted({facts[f]["kind"] for f, v in by.items() if len(v) == 6}), "with the same value six times": len(same_six),
       "returns: said 30 days": sum(v.startswith("30 days") for v in ret.values()), "returns: shorter than the page": sum(days(v) < page(k[0]) for k, v in ret.items()), "returns: longer than the page": sum(days(v) > page(k[0]) for k, v in ret.items()),
       "differ": len(split), "differ: why": dict(Counter(why.values())), "differ: strict": sum(w.startswith("strict") for w in why.values()),
       "right answers of ours that GPT-4o called wrong": len(strict), "their form": sorted({r["planted_form"] for r in strict}), "planted right answers in that form": sum(r["planted_form"] == "3" for r in good),
       "both called right": len(both_right), "of those, without the page's value": sum(not holds(r) for r in both_right), "flags with the page's value in the words": sum(holds(r) for r in flags.values())}
if __name__ == "__main__":
    print(json.dumps(out, indent=1, ensure_ascii=False))
    for r in both_right:
        if not holds(r):
            print(who(r), facts[r["fact_id"]]["value"], "|", raw[r["answer_id"]]["text"][:200])
    if "--write" in sys.argv:
        (HERE / "after_v1_56.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        with (HERE / "flags_after_v1_56.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["answer_id", "kind", "model", "round", "what_the_page_says", "what_the_answer_gives", "sort"])
            w.writerows([flags[k]["answer_id"], flags[k]["kind"], k[1], k[2], facts[k[0]]["value"], *sorted_[k]] for k in sorted(flags))
            w.writerows([split[k]["answer_id"], split[k]["kind"], k[1], k[2], facts[k[0]]["value"], why[k], "readers differ"] for k in sorted(split))

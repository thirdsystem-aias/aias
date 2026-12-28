#!/usr/bin/env python3
"""test_texts_v0_99.py -- builds the paper text, the report and the site entry for every ending from made-up answers, and checks what each one has to say. No model is called.
Usage: test_texts_v0_99.py KIT WORK_DIR [--pdf] [--six]     KIT: the folder with reports/ts_layout.py, scripts/ and brand/. --pdf builds the papers too. --six: the study with six categories."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import madeup_v0_99 as Q  # noqa: E402
import fill_v0_99 as F  # noqa: E402
import texts_v0_99 as T  # noqa: E402
import values_v0_99 as V  # noqa: E402

KIT, WORK = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
flat = lambda t: re.sub(r"\s+", " ", re.sub("[“”]", '"', t.replace("’", "'")))      # noqa: E731
WORDS = {"yes": "registered label is yes", "no": "registered label is no", "cant": "registered label is undetermined"}
SITE = {"yes": "**Yes.**", "no": "**No.**", "cant": "**Can't tell.**"}
# a sentence may speak of asking an AI only to say that these words don't show it
ASKED = re.compile(r"(people|shoppers|buyers|users|consumers|customers)( who)?[^.]{0,40}\b(ask|asked|type|typed)\b[^.]{0,30}\b(an AI|AI|assistants?|chatbots?)\b", re.I)
DENIED = re.compile(r"doesn't show|does not show|can't say|cannot say|nobody|no public|were missing|nothing about|missing piece|were never|terms", re.I)
faults, n, seen = [], 0, set()


def check(ok, what):
    global n
    n += 1
    if not ok:
        faults.append(what)


for name, (want, *_) in Q.WORLDS.items():
    d, out = WORK / "madeup", WORK / "out" / name
    res = Q.make(name, d)
    seen.add((res.key, res.shade)), seen.add(res.side), seen.add(res.near), seen.add("odd" if res.odd else "")
    check(Q.SIX or Q.right(res, want), f"{name}: ending {res.key}, {res.shade}, {res.side}, {res.near}")
    p = subprocess.run([str(HERE / "make_texts_v0_99.sh"), str(d / name), str(out), str(KIT), *([] if "--pdf" in sys.argv else ["no-pdf"])], capture_output=True, text=True)
    check(p.returncode == 0 and "PASS" in p.stdout and "WARNING" not in p.stdout, f"{name}: {(p.stdout + p.stderr)[-700:]}")
    if p.returncode:
        continue
    t = {x: flat((out / x).read_text(encoding="utf-8")) for x in ("PAPER.md", "REPORT.md", "SITE_PAGE.md")}
    for x, s in t.items():
        check(flat(res.registered()) in s, f"{name}: {x} lacks the registered sentence")
        for y in (flat(T.P_LIMIT if x == "PAPER.md" else T.LIMIT), "takes responsibility for the publication", "Amazon sells products under brands of its own" if x == "PAPER.md" else "sells products under brands of its own"):
            check(y in s, f"{name}: {x} doesn't say '{y[:60]}'")
        check("MADE-UP" in s and "DRAFT" in s, f"{name}: {x} isn't marked as made-up")
        check(not re.search(r"\{\{|\bnan\b|\bNone\b(?!\. No)|@@", s), f"{name}: {x} has something open")
        check("\u2014" not in s, f"{name}: {x} has an em dash")
        check(not re.search(r"(?<![\d.])1 points", s), f"{name}: {x} says '1 points'")
        check(not re.search(r"(?<!cannot )proves?\b|real questions|people's questions|what people ask AI", s), f"{name}: {x} claims too much")
        for y in re.split(r"(?<=[.?!]) |\n+", (out / x).read_text(encoding="utf-8").replace("’", "'")):
            check(not re.search(r"(shoppers|people)['’]s? (own )?(words|searches)", y, re.I) or "Amazon" in y or y.lstrip("*- ").startswith(("On average over these categories, a figure from questions like ours", "For a brand manager: On average over these categories, a figure")), f"{name}: {x} speaks of shoppers' words without Amazon: {y[:160]}")
            check(not ASKED.search(y) or DENIED.search(y), f"{name}: {x} speaks of people who ask an AI: {y[:160]}")
        if x != "PAPER.md":
            check(not re.search(r"\b(I|my|me)\b", re.sub(r'"[^"]*"|> .*? \*\*', "", s)), f"{name}: {x} speaks as I")
            check(not re.search("Samsung|Harman|SDS", s), f"{name}: {x} names the employer")
        if res.lost:
            check(not re.search(r"We gave three|models answered|models got", s) and "log" in s, f"{name}: {x} says that every question was asked")
        if res.odd:
            check(flat(res.val["odd"]).split(" or ")[0][:30] in s, f"{name}: {x} hides that the answer changes")
        if res.lost:
            check(res.val["lost_names"] in s or res.key == "few", f"{name}: {x} doesn't name the lost categories")
    title = t["SITE_PAGE.md"].split("# ", 1)[1].split(" AIAS")[0]
    check("Amazon" in title and "Amazon" in json.loads((out / "site_entries.json").read_text())["plain.json"]["v0.99"]["found"], f"{name}: the title or the short line doesn't name Amazon")
    do = t["REPORT.md"].split("## What to do on Monday")[1].split("## ")[0]
    if res.key in WORDS:
        check(WORDS[res.key] in t["PAPER.md"] and SITE[res.key] in t["SITE_PAGE.md"], f"{name}: the label is missing")
        check(flat(" ".join(T.todo(res)).replace("**", "")) in t["SITE_PAGE.md"], f"{name}: the site lacks the advice")
        check(not [w for k, w in WORDS.items() if k != res.key and w in t["PAPER.md"]], f"{name}: another ending's label")
        check(all(flat(y) in s for y in res.beside() for s in t.values()), f"{name}: the second or third question")
        a = V.advice({"yes": "Yes", "no": "No", "cant": "Can't tell"}[res.key])
        check(flat(do.replace("- ", "").replace("**", "").replace('"Shoppers\' words" are the searches on Amazon.', "").replace("What we do with our 24 questions a category: ", "")).strip() == flat(" ".join(a)) and all(flat(x).replace('"', "")[1:] in flat(V.REG.replace("*", "")) for x in a), f"{name}: the advice isn't the registered one")
    else:
        check("No result" in t["SITE_PAGE.md"] and "stays open" in t["REPORT.md"] and "No advice" in do, f"{name}: a stop has to say that there's no result")
    check(json.loads((out / "provenance.json").read_text())["made_up"], f"{name}: provenance")

reg = V.REG      # the rows of section 5, the average and the writers of the registration
for name in Q.WORLDS:
    p = flat((WORK / "out" / name / "PAPER.md").read_text(encoding="utf-8")) if (WORK / "out" / name / "PAPER.md").exists() else ""
    r = flat((WORK / "out" / name / "REPORT.md").read_text(encoding="utf-8")) if p else ""
    k = json.loads((WORK / "out" / name / "provenance.json").read_text())["ending"] if p else ""
    d = json.loads((V.STUDY / "design/made_up_ais_v0_99.json").read_text())["rows_with_six_categories" if Q.SIX else "rows"]
    want_rows = [x for x in d if x["made_up_ai"] in F.SHOWN] + V.mixed()
    check(len(want_rows) == 16 and all(f"| {x['order']:.2f} | {x['yes']:g} | {x['no']:g} | {x['cant_tell']:g} |" in p for x in want_rows), f"{name}: the paper lacks a row of section 5")
    if not Q.SIX:
        check(all(f"{x['yes']:g} / {x['no']:g} / {x['cant_tell']:g} |" in reg for x in want_rows), f"{name}: a row isn't the registration's")
    check("Two models of Anthropic wrote the registration" in p and "Claude Fable 5.2, one of the three models that answered, changed" in r, f"{name}: one writer is missing")
    check(k not in ("yes", "no") or (p.count("On average over these categories") >= 2 and "On average over these categories" in r), f"{name}: the average isn't named")
    check(k != "yes" or (p.count("still yes in 63% of studies") == 2 and "still yes in 63% of studies" in r), f"{name}: a yes hides that a category can differ")
    check("95% margin" not in p or "It is not a 95% margin" in p, f"{name}: the margin")
if not Q.SIX:
    for x in (("yes", ""), ("no", "order"), ("no", "move"), ("no", "both"), ("cant", ""), ("few", ""), "kind", "writer", "cant", "none", "moved", "claude", "odd"):
        check(x in seen, f"no made-up result shows {x}")
for w in V.S.WRITERS:
    check(V.S.near_text({"compared": True, "label": w}) in {V.S.NEAR["claim"].format(w=y) for y in V.S.WRITERS.values()}, w)
for why in T.NOT_RUN_WHY:
    x = T.NOT_RUN.replace("{why}", T.NOT_RUN_WHY[why]).replace("{{day}}", "27 December 2026")
    check("{" not in x and "there's no result" in x and "Amazon" in x, f"not run, {why}")
check("February 28, 2027" in T.NOT_RUN_WHY["window"] and "February 28, 2027" in V.REG, "the last day")
for k in ("Conflict of interest.", "The makers of the models.", "Amazon.", "Financial interests.", "No early use."):
    check(len(F.locked(k)) > 40, f"the registration's paragraph on {k}")
for f, x, want in ((V.rho, .6996, "0.6996"), (V.rho, .7, "0.70"), (V.rho, .7004, "0.7004"), (V.pts, .1504, "15.04"), (V.pts, .15, "15"), (V.gap, .002, "0.002"), (V.gap, -.004, "\u22120.004"), (V.gap, 0, "0.00")):
    check(f(x) == want, f"rounding {x}: {f(x)}")
with tempfile.TemporaryDirectory() as d:      # dates and cost come from the raw lines
    s = Q.T.AQ.build_specs(Q.T.AQ.load_probes())[:3]
    o = [Q.T.AQ._record(x, {"text": "1. A", "served_model": x["model"]["model_id"], "finish_reason": "stop", "tokens_in": 60, "tokens_out": 900, "tokens_thought": 0}, "ok", None, 1, False, a, b, [Q.T.AQ._part({"tokens_in": 60, "tokens_out": 900, "tokens_thought": 0, "served_model": x["model"]["model_id"], "finish_reason": "stop", "text": "1. A"}, x["model"]["mode"], "S0")])
         for x, a, b in zip(s, ("2027-01-06T10:00:00+00:00",) * 3, ("2027-01-07T01:00:00+00:00",) * 3)]
    (Path(d) / "v99_raw.jsonl").write_text("".join(json.dumps(x) + "\n" for x in o))
    e = V.events(d)
    check(e["collected_on"] == "January 6, 2027 to January 7, 2027" and e["hours"] == "15.0" and float(e["cost"]) > 0, f"events: {e}")
print(f"{len(Q.WORLDS)} made-up results, {n} checks, {len(faults)} faults")
print("\n".join(faults))
sys.exit(bool(faults))

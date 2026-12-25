#!/usr/bin/env python3
"""v0.75: what Entry 8 found, put into the texts after the registered programs have filled them. Written on December 24 and 25, 2026, after the coding and
before the scoring (Entry 9 of DEVIATIONS.md). The nine files whose checksums Entry 7 made public stay as they are.

  after_fill_v0_75.py --data DATA --out OUT [--chart FILE] [--released] [--final]

OUT is the folder that the registered programs wrote to. This adds the passages below to PAPER.md, REPORT.md, SITE_PAGE.md and site_entries.json, each at a
place that must be there exactly once, and builds the report's PDF again with them. The registered versions stay in OUT/as_registered. No number of a
test is touched and no word depends on a verdict, except one clause on the two spellings that were counted (Entry 7).

The site's summary ("In short") has a limit: 11 sentences, 258 words, 45 words a sentence. Where the registered summary is longer, whole statements move,
in the fixed order of summary() and only until it fits, to a paragraph under the table of tests. Which ones move depends on length alone."""
import argparse
import csv
import json
import re
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(ROOT / "reports"), str(ROOT / "scripts")]
import brief_v0_75_content as C  # noqa: E402
import site_v0_75 as S  # noqa: E402
import texts_v0_75 as T  # noqa: E402
import values_v0_75 as V  # noqa: E402

# Entry 8. With the real codes every figure is counted again, and another figure stops this program.
NONE = {"v0.23": 41, "v0.20": 32, "v0.21": 21, "HOT": 11, "INS": 0}
BY_MODEL, LOW_COST, SPIRITS, READ = {"gpt-6-astra": 28, "claude-fable-5-2": 11, "gemini-4-carbon": 2}, 25, 378, 1890
AUTHOR = "The author takes responsibility for the publication."

P_SPIRITS = ("Premium spirits has the most of these answers, 41 of 378 (10.8%). Skincare has 32, makeup 21, hotels 11 and car insurance none. A program listed the names that the 41 answers give in lists, bold text, headings and tables, and a Claude model read them beside the accepted names. "
             "It found no accepted name among them. The answers recommend bottles that the study does not list, such as Wild Turkey, Ketel One, Tanqueray, Espolòn and Appleton Estate. GPT-6 Astra gave 28 of the 41, Claude Fable 5.2 gave 11 and Gemini 4 Carbon gave 2. "
             "Twenty-five come from questions by a buyer who wants to keep the cost low. The list of brands was made for earlier questions and may cover less of what AI recommends to such a buyer.")
P_GAP_OLD = "The reader has one known gap, since it takes NARS and Rhode only in their usual capitals."
P_GAP_NEW = "The reader misses some names in unusual capitals. It takes NARS and Rhode only in their usual ones, and the answers were searched again for these two."
P_GAP_MORE = " A test on made-up answers found more names of this kind. \"Usaa\" and \"Ihg\" are missed like \"Nars\". Written all in small letters, 22 brands are missed, NARS and Rhode among them. How many answers write the other names so was not counted."
P_ORDER_OLD = "The study's log of deviations lists them."
P_ORDER_NEW = P_ORDER_OLD + " What this paper says about answers without a listed brand in premium spirits, and about names in unusual capitals other than NARS and Rhode, was added after the coding and before the scoring."
P_LIMIT_OLD = "A name that nobody listed is missed."
P_LIMIT_NEW = P_LIMIT_OLD + " In premium spirits, 41 of 378 answers name no brand of the list (Section 3.1)."

R_SPIRITS = "In premium spirits, 41 of 378 answers name none of our brands. They recommend bottles that aren't on our list, such as Wild Turkey and Ketel One. In 25 of the 41, the buyer had asked to keep the cost low."
R_WHEN = "The notes on spirits and on capitals were added after the answers were coded and before the scoring. "
GAP = {"none": " No answer writes the first two that way, and we haven't counted the others.", "same": " Counting the first two changes none of the three results. We haven't counted the others.", "moves": " Only the first two have been counted."}
R_GAP = "Our reader misses some names in unusual capitals, such as \u201cNars\u201d, \u201crhode\u201d, \u201cUsaa\u201d and \u201cIhg\u201d."

S_OLD = "On the first, older answers pointed to a miss."
S_SPIRITS = " In premium spirits, 41 of 378 answers name none of my brands. They recommend bottles that aren't on my list, such as Wild Turkey and Ketel One, and in 25 of the 41 the buyer had asked to keep the cost low."
SENTENCES, WORDS, LONGEST = 11, 258, 45             # tests/unit/plain.test.ts of the site
MORE = "More on this result"
OF_THEIR_OWN = {"misfit": "In premium spirits my own six questions rank brands in a way of their own.", "open": "In premium spirits I still have a doubt about my own six questions.",
                "fits": "In premium spirits my own six questions did fine here, unlike in older answers.", "out": "In premium spirits I still have a doubt about my own six questions."}
WHY = "This study can't say why the margin fell short. "         # goes before the registered sentence on the causes, which has lost the sentence it followed
curly = lambda s: s.replace("'", "\u2019")      # noqa: E731
mine = lambda s: s.replace("Our reader", "The program that reads the answers").replace("we haven't", "I haven't").replace("We haven't", "I haven't")      # noqa: E731


def stop(why):
    raise SystemExit("REFUSED: " + why)


def swap(text, old, new, where):
    if text.count(old) != 1:
        stop(f"{where}: this place is there {text.count(old)} times: {old[:70]!r}")
    return text.replace(old, new)


def check_codes(data, res):
    """The figures of Entry 8 against the codes and the locked questions."""
    rows = list(csv.DictReader(open(data / "v75_coded.csv", encoding="utf-8", newline="")))
    low = {p["probe_id"]: (p.get("levels") or {}).get("budget") for p in map(json.loads, open(V.STUDY / "prereg/probes_v0_75.jsonl", encoding="utf-8"))}
    none = [r for r in rows if not r["named"]]
    c, s = Counter(r["category"] for r in none), [r for r in none if r["category"] == "v0.23"]
    got = [len(rows), sum(r["category"] == "v0.23" for r in rows), {k: c[k] for k in NONE}, dict(Counter(r["model"] for r in s)), sum(low[r["question"]] == 0 for r in s), int(res.val["silent_total"])]
    if got != [READ, SPIRITS, NONE, BY_MODEL, LOW_COST, sum(NONE.values())]:
        stop(f"the codes don't give the figures of Entry 8: {got}")


parts = lambda s: re.split(r"(?<=[.?!])\s+(?=[A-Z])", s.strip())      # noqa: E731   the site's own way of counting


def fits(s):
    return len(parts(s)) <= SENTENCES and len(s.split()) <= WORDS and max(len(x.split()) for x in parts(s)) <= LONGEST


def cautions(hold):
    """The registered line of cautions in sentences of at most 45 words. Every caution stays, in its own words."""
    out = []
    for x in hold.removeprefix("Caution: ").removesuffix(".").split("; ") if hold else []:
        if out and len(f"{out[-1]}; {x}".split()) < LONGEST:
            out[-1] += "; " + x
        else:
            out.append(x)
    return " ".join(("Caution: " + x if not i else x[0].upper() + x[1:]) + "." for i, x in enumerate(out))


def summary(res, registered):
    """(In short, what moved). The pieces are those of site_v0_75.py, and put together again they must give the registered summary."""
    t, y, s = T.letters(res)
    f = lambda x: curly(V.fill(x, res)[0].strip())      # noqa: E731
    p = {"open": f(S.OPEN), "main": f(S.MID[t]), "why": "" if t == "C" else f(S.WHY), "six": f(S.SIX[y] + S.SPIRITS[res.spirits]), "order": f(S.ORDER[s])}
    head, last = " ".join(x for x in p.values() if x), f(S.LAST)
    if not (registered.startswith(head + " ") and registered.endswith(last)):
        stop("the site's summary isn't the one that the registered program writes")
    p["hold"], p["last"] = registered[len(head):-len(last)].strip(), last
    if p["hold"] and not re.fullmatch(r"Caution: .+\.", p["hold"]):
        stop("the site's summary has words that this program doesn't know")
    say, moved = lambda: " ".join(x for x in p.values() if x), {}      # noqa: E731
    if fits(say()):
        return say(), ""
    p["hold"] = cautions(p["hold"])
    # first the note on premium spirits, which belongs to no test; then the possible causes; then the two second tests, which the table prints in full
    for k in ("spirits", "why", "order", "six"):
        if fits(say()):
            break
        if k == "spirits":
            p["six"] = f(S.SIX[y]).removesuffix(",") + "."
            moved[k] = OF_THEIR_OWN[res.spirits]
        elif p[k]:
            moved[k] = curly(WHY) + p[k] if k == "why" else p[k]
            p[k] = ""
    if not fits(say()):
        stop("the site's summary is too long even so")
    return say(), " ".join(moved[k] for k in ("why", "six", "spirits", "order") if k in moved)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--chart", type=Path)
    a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true")
    a = a.parse_args()
    a.data, a.out, a.chart = a.data.resolve(), a.out.resolve(), a.chart and a.chart.resolve()
    res = V.Result(a.data, a.released)
    if res.short:
        return print("no result by the study's own rule: nothing to add")
    if not res.madeup:
        check_codes(a.data, res)
    keep = a.out / "as_registered"
    if keep.exists():
        stop(f"{keep} is there: this has run already. Fill the texts again into an empty folder first")
    names = ("PAPER.md", "REPORT.md", "SITE_PAGE.md", "site_entries.json")
    old = {n: (a.out / n).read_text(encoding="utf-8") for n in names}
    open_line = res.val["author_read"]
    gap = R_GAP + GAP[res.spell]

    # the paper
    t = old["PAPER.md"]
    fill = lambda s: V.fill(s, res)[0]      # noqa: E731
    spelled = fill(T.SPELLINGS[res.spell])
    t = swap(t, spelled, P_SPIRITS + "\n\n" + swap(spelled, P_GAP_OLD, P_GAP_NEW, "the block on spellings") + P_GAP_MORE, "PAPER.md")
    t = swap(swap(t, P_ORDER_OLD, P_ORDER_NEW, "PAPER.md"), P_LIMIT_OLD, P_LIMIT_NEW, "PAPER.md")
    new = {"PAPER.md": swap(t, open_line, AUTHOR, "PAPER.md") if open_line != AUTHOR else t}

    # the report: two lines more under "What to keep in mind", in the registered program's own text. If that column is full, under "What it can't show".
    # If the page is full, in the first note at the foot of page 1, after the number of brands
    first, first_note, place = C.text, C.NOTES[0], ["What to keep in mind"]

    def text(r):
        x = first(r)
        C.NOTES[0] = first_note if place[0] else f"{first_note} {R_SPIRITS} {gap}"
        if not place[0]:
            return x
        s, k = x["sections"], [h for h, _ in x["sections"]]
        if place[0] not in k:
            s.insert(k.index("What to do"), ("What to keep in mind", []))
        i = [h for h, _ in s].index(place[0])
        s[i] = (place[0], [*s[i][1], R_SPIRITS, gap])
        return x
    if C.report(res) != old["REPORT.md"]:
        stop("REPORT.md isn't the one that the registered program writes from these files")
    C.text = text
    res.set("author_read", AUTHOR, R_WHEN + AUTHOR, "standing rule of December 24, 2026")
    new["REPORT.md"] = C.report(res)

    # the page
    more = curly(S_SPIRITS + " " + mine(gap))
    for n in names[2:]:
        new[n] = swap(old[n], S_OLD, S_OLD + (json.dumps(more, ensure_ascii=False)[1:-1] if n.endswith("json") else more), n)
    e = json.loads(new["site_entries.json"])
    was = e["plain.json"]["v0.75"]["short"]
    short, moved = summary(res, was)
    e["plain.json"]["v0.75"]["short"], e["study-results.json"]["v0.75"]["gate"] = short, moved
    for r in e["study-results.json"]["v0.75"]["rows"]:
        r["verdict"] = r["verdict"].upper()                      # the site colours a verdict by its word in capitals
    new["site_entries.json"] = json.dumps(e, indent=1, ensure_ascii=False) + "\n"
    source = e["study-results.json"]["v0.75"]["source"]
    new["SITE_PAGE.md"] = swap(swap(new["SITE_PAGE.md"], was, short, "SITE_PAGE.md"), source, (f"**{MORE}.** {moved}\n\n" if moved else "") + source, "SITE_PAGE.md")
    for n in names[1:]:
        if re.search("Samsung|Cheil|\\{\\{", new[n]):
            stop(n + ": the employer is named, or a number is open")

    with tempfile.TemporaryDirectory() as d:                     # everything is made before anything is replaced
        if a.chart:
            import build_brief_v0_75 as B
            for place[0] in ("What to keep in mind", "What it can't show", None):
                try:
                    B.build(res, a.chart, Path(d), a.final)
                    break
                except B.L.LayoutOverflow:
                    if not place[0]:
                        raise
            new["REPORT.md"] = C.report(res)
        for n in names:
            (Path(d) / n).write_text(new[n], encoding="utf-8")
        keep.mkdir()
        for f in sorted(Path(d).iterdir()):
            if (a.out / f.name).exists():
                (a.out / f.name).rename(keep / f.name)
            shutil.copy(f, a.out / f.name)
    print("after the fill:", *res.h.values(), "| spellings:", res.spell, "| changed:", ", ".join(names), "+ the report's PDF" if a.chart else "", "| notes in the report:", place[0] or "at the foot of page 1", "| moved on the site:", len(parts(moved)) if moved else 0, "| words", len(short.split()))


if __name__ == "__main__":
    main()

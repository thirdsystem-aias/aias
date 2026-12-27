#!/usr/bin/env python3
"""side_sentence.py -- the sentences that the entries of v0.79, v0.80 and v0.81 promise on the side reading: how many answers it changes, by model, zero
included, and which labels would change. Written before any AI was asked in these studies. The words follow from the file that side_reading.py
wrote with --compare; nobody chooses them. The same file serves the three studies, and no file named in the entries changes.

  side_sentence.py SIDE.json                      prints the sentences (v0.81: for fill_paper_v0_81.py --changes)
  side_sentence.py SIDE.json --release FILE       puts them into "changes" of the release file (v0.80, v0.81), where the paper, the page and the report
                                                  of v0.80 read them, and a shorter form for the page and the report of v0.81. A second run replaces the first"""
import argparse
import json
from pathlib import Path

AI = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon", "deepseek-flash": "DeepSeek"}
ENTRY = {"v79": 6, "v80": 7, "v81": 4}
TEST = {"v80": {"H_NumberOne": "the test of whether the first name stays", "H_One": "the test of whether two models share a first name", "check_holds": "the check before a top is shown"},
        "v81": {"H_Further": "the main test"},
        "v79": {"H_Adds": "the first main test (known, at equal searches)", "H_Closer": "the second main test (known or searched)", "H_Cheap": "the test on price", "H_Liked": "the test on liking", "H_Old": "the test on age",
                "H_Searched": "the test on searches", "H_Known": "the check on known brands"}}
WORD = {"CONFIRMED": "confirmed", "FALSIFIED": "falsified", "UNDETERMINED": "undetermined", "KNOWN": "known is closer", "SEARCHES": "searches are closer"}
CATS = {"running": "running shoes", "jackets": "outdoor jackets", "coffee": "packaged coffee", "dogfood": "dog food", "hotels": "hotel chains", "insurance": "car insurance"}
SHORT = "A second reading that takes in rare forms of a name"
START = "The program that reads the names misses some written forms"


def stop(why):
    raise SystemExit("side_sentence: REFUSED: " + why)


def words(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def sentences(d):
    s = d.get("study")
    if s not in TEST:
        stop(f"no sentences for the study {s!r}")
    if d.get("locked_labels_are_those_of_the_study") is not True:
        stop("side_reading.py hasn't compared the labels with the study's own result, or they differ")
    n, by, of = d["answers_whose_brands_change"], d["by_model"], d["answers_read_by_model"]
    if n != sum(by.values()) or d["answers_read"] != sum(of.values()) or set(of) - set(AI):
        stop("the counts by model don't add up")
    t = START + f" of a name, such as one with a possessive ({"Kroger’s" if s == "v79" else "Olay’s"}) or a raised footnote number. A second reading takes them in (Entry {ENTRY[s]} of the deviations file). "
    t += f"It finds other brands in {n:,} of {d['answers_read']:,} answers: " + words(f"{by.get(m, 0):,} of {of[m]:,} from {AI[m]}" for m in AI if m in of) + ". " if n else f"It finds the same brands in all {d['answers_read']:,} answers. "
    a, b = d["labels"]["locked_reader"], d["labels"]["side_reading"]
    if set(a) != set(b) or set(a) - set(TEST[s]) or not a:
        stop("the labels aren't those of this study")
    moved = [h for h in TEST[s] if h in a and a[h] != b[h]]
    if moved != sorted(d["labels_that_change"], key=list(TEST[s]).index):
        stop("the list of labels that change doesn't fit the labels")
    if moved:
        t += "**With it, a verdict would change:** " + "; ".join(f"{TEST[s][h]} would go from “{WORD[a[h]]}” to “{WORD[b[h]]}”" for h in moved) + ". The registered verdict stands, and it should be read with this in mind."
    else:
        t += "No verdict changes."
    if s == "v80" and a.get("check_holds") == "CONFIRMED":
        c = [CATS.get(k, k) for k in d["tops_that_change"]]
        t += " The brands at the top stay the same in every category." if not c else f" The brands at the top would change in {words(c)}." if len(c) < 6 else f" The brands at the top would change in {len(c)} of the 16 categories."
    return t


def short(d):
    """v0.81's page and report have little room. The paper has the whole text."""
    t = sentences(d)                                      # its checks come first
    n, by = d["answers_whose_brands_change"], d["by_model"]
    say = SHORT + f", such as “Olay’s”, finds other brands in {n:,} of {d['answers_read']:,} answers" + (" (" + words(f"{by[m]:,} from {AI[m].split()[0]}" for m in AI if by.get(m)) + ")" if n else "") + ". "
    return say + (t[t.index("With it, a verdict would change"):].replace("**", "").replace("With it, a verdict would change: the", "With it, the").split(" The registered verdict stands")[0] + " The registered verdict stands." if d["labels_that_change"] else "No verdict changes.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("side", type=Path), p.add_argument("--release", type=Path)
    a = p.parse_args()
    d = json.loads(a.side.read_text(encoding="utf-8"))
    t = sentences(d)
    if a.release:
        r = json.loads(a.release.read_text(encoding="utf-8"))
        r["changes"] = [x for x in r.get("changes", []) if START not in x and SHORT not in x] + [short(d) if d["study"] == "v81" else t.replace("**", "")]
        a.release.write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(t)


if __name__ == "__main__":
    main()

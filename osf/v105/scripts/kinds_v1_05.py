"""kinds_v1_05.py -- writes prereg/kinds_v1_05.csv: the kind of each of v0.80's 768 questions, set by reading the public questions before any answer existed.

S special   it asks for something that the product or service itself has to do, contain, fit or come with, and that not every ordinary one
            in the category offers: a body or a condition, a use or a place, a material or a way of making, a size, a function, a look or a
            taste, a type of service. An ethic counts. With a price beside it, it's still S
M money     none of that, but it says something about money or price level
O other     neither
U unclear   it can be read both ways; it's in no test

These are no special need: quality in general (lasting, dependable, comfortable, tasty, worth it), being easy to find, who the buyer is or what the
occasion is when no need is stated, haste, and not knowing the category.
Letters stand in the order of the questions, 1 to 12, first the set of GPT-6 Astra, then that of Gemini 4 Carbon.

    python3 kinds_v1_05.py            writes the file
    python3 kinds_v1_05.py --second F compares it with a second reader's file (question,kind); differing questions become unclear with --merge
"""
import csv
import json
import subprocess
import sys

import config_v1_05 as K

LETTER = {"S": K.SPECIAL, "M": K.MONEY, "O": K.OTHER, "U": K.UNCLEAR}
CODES = {
    "skincare": ("SSSMSSMSSSSS", "SSSSSSSSSSSS"),
    "makeup": ("MUSUMSSOMSSS", "MSSMSSSUSMSS"),
    "shampoo": ("SSSSSSSSSUUS", "SSSSSSSSSUSS"),
    "toothpaste": ("MSSSSSSSUSSM", "SSSSUSSUSMMS"),
    "mattresses": ("SSSMMSSMSSSM", "SSMSSSSMSSMS"),
    "cookware": ("MMSOSSMMMUSM", "MSSSSOSSMSMS"),
    "luggage": ("MMMSUSMUSMOM", "MMUSSSSSSSMS"),
    "running": ("MMSOSOSSMSSU", "SSSSMUSSSSSS"),
    "jeans": ("MSSUSMSSSSSU", "SSSMMSSSUUSS"),
    "jackets": ("SUSSSSUSSSSS", "SSSSUSMSSSSS"),
    "coffee": ("MMSOMMSOUSMU", "MSSSSMSSSSSM"),
    "dogfood": ("MSOSMSMSOMUS", "USSSSMSSSSSS"),
    "hotels": ("MSSMMSSSSMSM", "SMSSUSSSSUSS"),
    "airlines": ("SSMSSSMSSUSS", "MSSSSSUMOSSS"),
    "insurance": ("MUSSSSUUSSOO", "MSSSSUSSSSSU"),
    "chocolate": ("MSOMSMMSMSOS", "MSMSSSSUMSUS")}
# The set written by a Claude model uses the same 12 situations in every category. Eight name no need; four say something that could steer the
# choice (6 famous names aren't worth it, 7 people and the environment, 11 customer service, 12 money is tight) and are left aside.
CLAUDE = {6: "aside", 7: "aside", 11: "aside", 12: "aside"}
STARTS = {1: "My sister asked me which", 2: "My partner and I can't agree", 3: "I've seen a lot of ads", 4: "I haven't thought about", 5: "I just moved out on my own", 6: "A friend says",
          7: "I care about how a company", 8: "I read reviews", 9: "I don't want to spend my weekend", 10: "I'm helping my father", 11: "I had a bad experience", 12: "Money is tight"}
DIFFERENT = "it isn't what everybody else picks"


def build():
    r = subprocess.run(["git", "-C", str(K.ROOT), "show", f"{K.PROBES80_COMMIT}:{K.PROBES80}"], capture_output=True, check=True)
    out = []
    for p in map(json.loads, r.stdout.decode("utf-8").splitlines()):
        c, s, n, text = p["substrate"], p["frame_id"], int(p["probe_id"][-2:]), p["prompt"]
        if s in ("six", "six5"):
            continue
        if s == "claude":
            if not text.replace("\u2019", "'").startswith(STARTS[n]):
                sys.exit(f"STOP: {p['probe_id']} isn't situation {n}")
            kind = CLAUDE.get(n, K.EVERYDAY)
        elif s == "grid":
            kind = "grid, something different" if DIFFERENT in text.replace("\u2019", "'") else "grid"
        else:
            kind = LETTER[CODES[c][s == "google"][n - 1]]
        out.append({"category": c, "set": s, "question": p["probe_id"], "kind": kind, "text": text})
    if len(out) != 768 or len({r["question"] for r in out}) != 768:
        sys.exit("STOP: not 768 questions")
    return out


def write(rows):
    with open(K.KINDS, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["category", "set", "question", "kind", "text"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def table(rows):
    kinds = [K.EVERYDAY, K.SPECIAL, K.MONEY, K.OTHER, K.UNCLEAR]
    print("category", *kinds, sep=" | ")
    for c in list(CODES) + [None]:
        print(c or "all", *(sum(r["kind"] == k for r in rows if c in (None, r["category"])) for k in kinds), sep=" | ")


def main(a):
    if not a:
        rows = build()
        write(rows)
        return table(rows)
    rows = list(csv.DictReader(open(K.KINDS, encoding="utf-8")))
    two = {r["question"]: r["kind"] for r in csv.DictReader(open(a[1], encoding="utf-8"))}
    mine = [r for r in rows if r["set"] in ("openai", "google")]
    if set(two) != {r["question"] for r in mine}:
        sys.exit("STOP: the second file has other questions")
    apart = [r for r in mine if two[r["question"]] != r["kind"]]
    n, ks = len(mine), {r["kind"] for r in mine} | set(two.values())
    by_luck = sum(sum(r["kind"] == k for r in mine) * sum(v == k for v in two.values()) for k in ks) / n ** 2
    print(f"same kind {n - len(apart)} of {n}; kappa {((n - len(apart)) / n - by_luck) / (1 - by_luck):.2f}")
    for r in apart:
        print(r["question"], r["kind"], "|", two[r["question"]], "|", r["text"][:110])
    if "--merge" in a:
        for r in apart:
            r["kind"] = K.UNCLEAR
        write(rows)
        table(rows)


if __name__ == "__main__":
    main(sys.argv[1:])

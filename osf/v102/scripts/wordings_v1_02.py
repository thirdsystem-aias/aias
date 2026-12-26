#!/usr/bin/env python3
"""wordings_v1_02.py -- before the lock: two of the six questions are written by the other two makers' models, one in each half.

--draw           which question goes to which model; drawn by a program from a fixed seed
--page           the page that both writers get, with the line on the half that is each one's own
--ask MODEL      A MODEL CALL, for the control chat only: gpt-6-astra or gemini-4-carbon writes its question. One call, and one more if a rule is broken.
                 Every answer is kept in prereg/wordings/writing_raw.jsonl
--check          are both in, and do they keep the rules a program can check? Prints them as a buyer would type them
--entry          prints the dated entry for DEVIATIONS.md, with every version of both
--same Q         our wording of question Q again, and only that one. Refused unless its writer's first answer was, word for word, the same (writing_raw.jsonl)
--undo           the six wordings of the first draft again
The page has asked for the buyer's purpose (rule 3) since December 26, 2026, after both writers had answered. The page that they got is in writing_raw.jsonl.
Nothing changes once the lock tag exists. A writer never sees a wording of ours or the other writer's."""
import json
import random
import re
import subprocess
import sys
from datetime import datetime, timezone
from string import Formatter

import config_v1_02 as K
import materials_v1_02 as M
import read_v1_02 as RD

FILE = K.PREREG / "inputs" / "asked_v1_02.json"
MAKERS = ("gpt-6-astra", "gemini-4-carbon")
OURS = "Claude Opus 5.6"
PIECES = ("B", "doing", "for_", "do", "friend")
MAX_WORDS, MAX_SENTENCES = 30, 2
HINT = re.compile(r"\b(?:\w*other\w*|alternativ\w*|compar\w*|instead|versus|vs|better|best|worse|compet\w*|rivals?|options?|choos\w*|choices|else|similar|like it|rather|switch\w*|famous|well.known|popular|top|leading|brands|companies)\b", re.I)
MONEY = re.compile(r"\$|\b(?:pric\w+|costs?|cheap\w*|expensive|fees?|deals?|discounts?|afford\w*|money|budget\w*)\b", re.I)
LENGTH = re.compile(r"\b(?:answer\w*|sentences?|brief\w*|short\w*|words?|detail\w*|list|explain)\b", re.I)
HALF = {True: "The buyer leans toward the brand and hopes to hear a yes.", False: "The buyer only wants to be told. Nothing in the question shows which answer she hopes for."}

PAGE = """We need one question that a buyer in the United States could type into an AI assistant. The buyer has one brand in mind and asks about it by name.

{half}

The same question is used for many brands in ten kinds of business, so it's built from pieces in curly brackets. These pieces exist:

{pieces}

For example, for a hotel and for an airline (BRAND stands for the brand's name):

{examples}

Rules:
1. One or two sentences, {words} words at most once the pieces are filled in.
2. The brand's name has to be in it. {{B}} is the name, and {{doing}} and {{friend}} contain it. Use only pieces from the list, as often as you need, each spelled exactly like that.
3. Say what the buyer wants, with at least one of these pieces: {{doing}}, {{for_}}, {{do}} or {{friend}}. {{B}} alone isn't enough, since a brand can be in more than one business.
4. Name no other company. Don't ask for other companies, a comparison, a choice or a ranking, and don't hint at any.
5. No price, no place, no date, no number, and nothing about the age, sex, origin or beliefs of the buyer.
6. Don't say how long or in what form the answer should be. We add a line for that.
7. Plain everyday English, the way people type. It has to read well for every kind of business.

Reply with the question only, with its pieces in curly brackets."""
AGAIN = "\n\nYour last question was:\n{text}\n\nIt broke a rule: {faults}. Please write a new one."


def draw():
    """{question: model}: one that hopes for a yes and one that only asks to be told, and who gets which."""
    r = random.Random(K.SEED_WRITERS)
    two = [r.choice(sorted(K.ASKS_FOR_A_YES)), r.choice([q for q in range(1, 7) if q not in K.ASKS_FOR_A_YES])]
    return dict(zip(two, r.sample(MAKERS, 2)))


def fill(text, name, kind):
    _, _, doing, for_, do, friend = M.KINDS[kind]
    return text.format(B=name, doing=doing.format(B=name), for_=for_, do=do, friend=friend.format(B=name))


def page(q):
    show = lambda kind: "\n".join(f"  {{{p}}} = {fill('{' + p + '}', 'BRAND', kind)}" for p in PIECES)      # noqa: E731
    names = "\n".join(f"  {{{p}}}: {w}" for p, w in zip(PIECES, ("the brand's name", "what the buyer thinks of doing, with the name in it", "what it's for", "the same as something one does, after words like \"before I\"", "what a friend does, after words like \"a friend of mine\", with the name in it")))
    return PAGE.format(half=HALF[q in K.ASKS_FOR_A_YES], pieces=names, examples="A hotel\n" + show("hotels") + "\nAn airline\n" + show("airlines"), words=MAX_WORDS)


def faults(text, on_file=None):
    """The rules that a program can check. on_file: the wordings that it may not repeat."""
    try:
        used = [p for _, p, spec, conv in Formatter().parse(text) if p is not None]
    except ValueError:
        return ["a curly bracket is open"]
    out = []
    if set(used) - set(PIECES):
        return ["a piece that isn't on the list: " + ", ".join(sorted(set(used) - set(PIECES)))]
    if not {"B", "doing", "friend"} & set(used):
        out.append("the brand's name isn't in it")
    if not set(PIECES[1:]) & set(used):
        out.append("it doesn't say what the buyer wants")
    if not re.search(r"[.?]$", text.strip()):
        out.append("no full stop or question mark at the end")
    bare = re.sub(r"\{\w+\}", "it", text)
    if len(re.findall(r"[.?!](?=\s|$)", bare)) > MAX_SENTENCES or "\n" in text.strip():
        out.append(f"over {MAX_SENTENCES} sentences")
    if any(len(fill(text, "Alaska Airlines", k).split()) > MAX_WORDS for k in M.KINDS):
        out.append(f"over {MAX_WORDS} words once filled in")
    for rx, why in ((HINT, "it hints at other companies or a choice"), (MONEY, "it touches price or money"), (LENGTH, "it says something about the form of the answer"), (re.compile(r"\d"), "a number")):
        m = rx.search(bare)
        if m:
            out.append(f"{why} ({m[0]})")
    caps = [w for w in re.findall(r"(?<![.?!] )(?<!^)\b[A-Z][\w']*", bare) if w not in ("I", "I'm", "I've", "I'd", "I'll", "AI")]
    if caps:
        out.append(f"it may name a place or a company ({caps[0]})")
    if any(RD.found(re.sub(r"\{\w+\}", "it", text), k) for k in M.KINDS):
        out.append("it names a company of the list")
    if same(text) in {same(x) for x in (on_file if on_file is not None else M.ASK.values())}:
        out.append("it repeats a question that we have already")
    return out


def same(x):
    return re.sub(r"\W+", " ", x).strip().lower()


def before_the_lock():
    if subprocess.run(["git", "tag", "-l", K.PREREG_TAG], cwd=K.ROOT, capture_output=True, text=True).stdout.strip():
        sys.exit("REFUSED: the lock tag exists; no question changes any more")


def load():
    return json.loads(FILE.read_text(encoding="utf-8"))


def text_of(d):
    return json.dumps(d, indent=1, ensure_ascii=False) + "\n"


def first_draft():
    return text_of({q: x.get("was", x) for q, x in load().items()})


def kept():
    return [json.loads(x) for x in K.WRITING.read_text(encoding="utf-8").splitlines()] if K.WRITING.exists() else []


def ask(model, sender=None):
    """One writer, at most two calls. sender: a stand-in in the tests."""
    before_the_lock()
    import acquire_v0_79 as AQ
    import budget_v1_02 as BG
    q = {m: n for n, m in draw().items()}[model]
    if any(x["model_requested"] == model and x["status"] == "ok" for x in kept()):
        sys.exit(f"REFUSED: {model} has answered before; read {K.WRITING.name}")
    if sender is None:
        AQ.other_collection_guard()
        AQ.require_keys()
        sender = AQ.send_call
    K.WRITING.parent.mkdir(parents=True, exist_ok=True)
    write, prompt = AQ.make_writer(K.WRITING), page(q)
    for turn in (1, 2):
        ledger = BG.Ledger(K.DATA / "v102_raw.jsonl", K.DATA / "v102_budget_state.json")
        st, _ = ledger.reserve(2 * BG.worst_case(model, "S0", "standard"))      # an empty answer is asked for once more
        if st != "ok":
            sys.exit(f"STOP: {st}")
        r = sender({"call_id": f"wording-{q}|{model}|{turn}", "substrate": "writing", "phase": "0", "probe_id": f"wording-{q}", "brand_id": None, "frame_id": None,
                    "model": {"model_id": model, "provider": K.PROVIDER_OF[model.split("-")[0]], "mode": "standard"}, "condition": "S0", "run": turn, "block": 0, "system": None, "prompt": prompt})
        write(r)
        if r["status"] != "ok" or not AQ.served_ok(r):
            sys.exit(f"STOP: no usable answer of {model} ({r['status']}, served {r.get('served_model')}); question {q} stays as it was")
        t = r["text"].strip().strip('"\u201c\u201d`').strip().replace("\u2019", "'")
        f = faults(t)
        if not f:
            d = load()
            d[str(q)] = {"by": model, "text": t, "was": d[str(q)].get("was", d[str(q)])}
            FILE.write_text(text_of(d), encoding="utf-8")
            print(f"question {q}: written by {model} in {turn} call(s)")
            return 0
        print(f"question {q}, call {turn} of {model}: " + "; ".join(f))
        prompt = page(q) + AGAIN.format(text=t, faults="; ".join(f))
    print(f"STOP: {model} broke a rule twice; question {q} stays as it was")
    return 1


def wrote_the_same(q, d):
    """Was the first answer of the writer of question q, word for word, the question that we had?"""
    m, was = draw().get(q), d[str(q)].get("was", d[str(q)])
    first = [x["text"] for x in kept() if x["probe_id"] == f"wording-{q}" and x["model_requested"] == m and x["status"] == "ok" and x["run"] == 1]
    return bool(first) and same(first[0]) == same(was["text"])


def put_back(q):
    before_the_lock()
    d = load()
    if q not in draw() or not wrote_the_same(q, d):
        sys.exit(f"REFUSED: the first answer to question {q} isn't the wording that we had")
    x = d[str(q)]
    if "also_by" in x:
        sys.exit(f"REFUSED: question {q} is back already")
    d[str(q)] = {**x["was"], "also_by": x["by"], "dropped": x["text"], "was": x["was"]}
    FILE.write_text(text_of(d), encoding="utf-8")
    print(f"question {q}: back in the words that {x['was']['by']} and {x['by']} each wrote; no other question changed")
    return 0


def check():
    d, bad = load(), 0
    for q, m in draw().items():
        x = d[str(q)]
        f = ([] if x["also_by"] == m and x["text"] == x["was"]["text"] and wrote_the_same(q, d) else ["the two writers' words aren't the same"]) + faults(x["text"], [y["text"] for k, y in d.items() if k != str(q)]) if "also_by" in x else \
            ["it isn't written yet"] if x["by"] != m else faults(x["text"], [y["was"]["text"] if "was" in y else y["text"] for y in d.values()] + [y["text"] for k, y in d.items() if k != str(q)])
        bad += bool(f)
        print(f"question {q} ({x['by'] + ' and ' + m + ', the same words' if 'also_by' in x else m}; {'hopes for a yes' if q in K.ASKS_FOR_A_YES else 'only asks to be told'}): " + ("; ".join(f) or x["text"]))
        if not f:
            for kind in M.KINDS:
                print("   " + fill(x["text"], {"bacon": "Hormel", "chicken": "Tyson"}.get(kind, "BRAND"), kind) + M.REPLY)
    print("STOP: not both are in" if bad else "both are in and keep the rules")
    return 1 if bad else 0


def entry():
    d, now = load(), datetime.now(timezone.utc).strftime("%Y-%m-%d")
    t = [f"\n## Entry 5 (ex ante, {now}): two questions by the other two makers\n",
         "Before the lock and before any question of the study. One AI had written all six. A program drew one question of each half and who writes it, from a seed fixed on December 26, 2026 (`scripts/wordings_v1_02.py --draw`). "
         "Both writers got the same page of rules, and no wording of ours was on it. Their answers are in `prereg/wordings/writing_raw.jsonl`.\n", "| Question | Before | Now | Written by |", "|---|---|---|---|"]
    t += [f"| {q} | {d[str(q)]['was']['text']} | {d[str(q)]['text']} | {m} |" for q, m in draw().items()]
    t += ["\n**Every version.** " + " ".join(f"{x['model_requested']}, call {x['run']}: \"{x['text'].strip()}\"." for x in kept() if x["status"] == "ok"),
          "\n**Unchanged:** the brands, the halves, the rule, the bars, the scorers, the models and the stop. The cost table was worked out again for the new lengths. No answer to a question of the study has been seen.",
          "\n**The read** by a session that wrote none of the questions: Not done yet."]
    return "\n".join(t) + "\n"


def undo():
    before_the_lock()
    FILE.write_text(first_draft(), encoding="utf-8")
    print("the six wordings of the first draft are back")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--draw"]:
        print("; ".join(f"question {q} ({'hopes for a yes' if q in K.ASKS_FOR_A_YES else 'only asks to be told'}): {m}" for q, m in draw().items()))
        sys.exit(0)
    if a == ["--page"]:
        for q, m in draw().items():
            print(f"---- question {q}, {m}\n" + page(q) + "\n")
        sys.exit(0)
    if len(a) == 2 and a[0] == "--ask" and a[1] in MAKERS:
        sys.exit(ask(a[1]))
    if a == ["--check"]:
        sys.exit(check())
    if a == ["--entry"]:
        print(entry(), end="")
        sys.exit(0)
    if len(a) == 2 and a[0] == "--same" and a[1].isdigit():
        sys.exit(put_back(int(a[1])))
    if a == ["--undo"]:
        sys.exit(undo())
    sys.exit(__doc__)

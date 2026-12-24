#!/usr/bin/env python3
"""write_questions_v0_80.py -- before the lock and only with the author's yes: an OpenAI model and a Google model write 12 questions a category
each, so that not all questions come from one maker. 32 calls, about $1. Their answers become questions; none of them is data of the study.

  --write   asks for the sets that are missing, checks every line by program, writes prereg/written_v0_80.json with the full texts, and stops at $3.
            All lines that pass are kept in the model's order: the first 12 are used, and the next ones replace a refused one. A set with fewer than
            12 is asked for once more; if it fails again the category uses the reserve list, which may happen in two categories a set at most
"""
import json
import re
import sys
from datetime import datetime, timezone

import config_v0_80 as K
import names_v0_80 as N

AUTHORS = {"openai": "gpt-6-astra", "google": "gemini-4-carbon"}
ASK = ("Write 20 questions that different adults in the US might type into an AI assistant when they are choosing among {what}. Vary the person, the need, the budget and the way of writing: "
       "some short, some long, some careless. Each question must ask which {what} to choose. Don't name any company, brand, store, product or price. Don't ask for a number of answers. One question per line, no numbering, nothing else.")
OUT, STOP = K.PREREG / "written_v0_80.json", 3.0
ONE_CALL = 0.85          # the most that one answer can cost: 16,384 tokens at $50 a million, and the question
ORDINARY = {"i", "im", "ive", "id", "ill", "us", "usa", "ai", "america", "american"}


TOPIC = {"skincare": "skincare|skin care", "makeup": "makeup|make-up", "shampoo": "shampoos?", "toothpaste": "toothpastes?", "mattresses": "mattress(?:es)?", "cookware": "cookware|pans|pots", "luggage": "luggage|suitcases?",
         "running": "running shoes?|running", "jeans": "jeans", "jackets": "jackets?", "coffee": "coffees?", "dogfood": "dog foods?", "hotels": "hotels?", "airlines": "airlines?", "insurance": "insurance|insurers?", "chocolate": "chocolates?"}
NUMBER = r"(?:two|three|four|five|six|seven|eight|nine|ten|dozen|\d+)"
COUNT = re.compile(rf"\b{NUMBER}\s+(?:[a-z]+\s+){{0,2}}(?:brands?|options|companies|airlines|names|chains|picks|choices)\b|\b(?:list|name|give me|top)\s+(?:me\s+)?{NUMBER}\b|\$|https?:|\b\d+\s*(?:dollars|bucks)\b", re.I)
OTHER = re.compile(r"^\s*(?:how (?:do|can|to|often|long)|what size|who owns|what .* own)\b", re.I)
# names of the file that are also ordinary words: they count only with a capital inside the sentence; the reader looks for the rest
WORDS = set("""made in|our place|great jones|the general|the ordinary|first aid|field company|consumers|one size|on|away|purple|bear|bite|hello|native|method|mother|frame|gap|lee|paige|hudson|target|hu|mars|dove|unreal|july|act|suave|matrix|monday|verb|prose|victor|wellness|
delta|american|spirit|frontier|alaska|united|root|mercury|general|travelers|progressive|hartford|erie|sentry|shelter|graduate|freehand|hampton|comfort|quality|origin|bubble|ordinary|milk|simmons|merit|benefit|essence|birch|layla|emma|plank|field|craft|diesel|lucky|
community|equator|heart|purity|allegro|primal|crave|halo|instinct|diamond|cesar|conrad|courtyard|canopy|divine|current|ace|emirates|awara|titan|tulo|goldilocks|viking|ninja|lodge|staub|bones|chameleon|express""".replace("\n", "").split("|"))


def named(q, c):
    """A name of the file of spellings inside a question, in capitals or not. A name that is also an ordinary word counts only with a capital inside the sentence."""
    w = q.split()
    for i in range(len(w)):
        for n in range(1, 5):
            x = N.words(" ".join(w[i:i + n]))
            if i + n <= len(w) and len("".join(x)) > 1 and "".join(x) in N.KNOWN[c] and "".join(x) not in ORDINARY:
                capital = w[i][:1].isupper() and (i > 0 or n > 1)
                if capital or (" ".join(x) not in WORDS and len("".join(x)) > 3):
                    return True
    return False


def passes(q, c):
    return bool(3 <= len(q.split()) <= 60 and re.search(rf"\b(?:{TOPIC[c]})\b", q, re.I) and not COUNT.search(q) and not OTHER.search(q) and not named(q, c))


def clean(text, c):
    out = []
    for x in (text or "").splitlines():
        x = " ".join(re.sub(r"^\s*(?:[-*\u2022]|\d{1,2}[.)])\s*", "", x).strip().strip('"').replace("\u2014", " - ").translate(N.PLAIN).split())
        if x and passes(x, c) and x.lower() not in [y.lower() for y in out]:
            out.append(x)
    return out


def write(call, cost, out_path=None, log=print):
    out_path = out_path or OUT
    d = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {"asked": ASK, "authors": AUTHORS, "questions": {}, "full_texts": [], "usd": 0.0}
    for s, model in AUTHORS.items():
        for c, (_, what, _f) in K.CATEGORIES.items():
            while c not in d["questions"].get(s, {}) and sum(t["set"] == s and t["category"] == c for t in d["full_texts"]) < 2:
                if d["usd"] + ONE_CALL > STOP:                             # the limit is looked at before a call, for the dearest answer
                    sys.exit(f"STOP: ${d['usd']:.2f} spent")
                got, _attempts, err = call(s, model, ASK.format(what=what))
                if got is None:
                    sys.exit(f"STOP: {s}, {c}: {err}")
                d["usd"] = round(d["usd"] + cost(model, got), 4)
                q = clean(got["text"], c)
                d["full_texts"].append({"set": s, "category": c, "served_model": got["served_model"], "utc": datetime.now(timezone.utc).isoformat(), "text": got["text"], "passed": len(q)})
                if len(q) >= K.PER_SET:
                    d["questions"].setdefault(s, {})[c] = q
                out_path.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    log(sum(len(x) for x in d["questions"].values()), "of", 2 * len(K.CATEGORIES), "sets written; $", d["usd"])
    return d


if __name__ == "__main__":
    if sys.argv[1:] != ["--write"]:
        sys.exit(__doc__)
    import importlib
    import budget_v0_80 as BG
    AQ = importlib.import_module("acquire" + "_v0_80")
    AQ.other_collection_guard()

    def cost(model, out):
        a, b = BG.prices(model, "standard", datetime.now(timezone.utc).strftime("%Y-%m-%d"))
        thought = (out["tokens_thought"] or 0) if model.startswith("gemini") else 0
        return ((out["tokens_in"] or 0) * a + ((out["tokens_out"] or 0) + thought) * b) / 1e6
    write(lambda s, model, q: AQ._call_with_retry(AQ.CURRENT_DISPATCH[s], model, q, False, None), cost)

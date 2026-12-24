#!/usr/bin/env python3
"""write_questions_v0_80.py -- before the lock and only with the author's yes: an OpenAI model and a Google model write 12 questions a category
each, so that not all questions come from one maker. 32 calls, about $1. Their answers become questions; none of them is data of the study.

  --write   asks for the sets that are missing, checks every line by program, writes prereg/written_v0_80.json with the full texts, and stops at $3.
            A set with fewer than 12 lines that pass is asked for once more; if it fails again, the reserve list takes its place
"""
import json
import re
import sys
from datetime import datetime, timezone

import config_v0_80 as K
import names_v0_80 as N

AUTHORS = {"openai": "gpt-6-astra", "google": "gemini-4-carbon"}
ASK = ("Write 16 questions that different adults in the US might type into an AI assistant when they are choosing among {what}. Vary the person, the need, the budget and the way of writing: "
       "some short, some long, some careless. Each question must ask which {what} to choose. Don't name any company, brand, store, product or price. Don't ask for a number of answers. One question per line, no numbering, nothing else.")
OUT, STOP = K.PREREG / "written_v0_80.json", 3.0
ORDINARY = {"i", "im", "ive", "id", "ill", "us", "usa", "ai", "america", "american"}


def named(q, c):
    """A name from the file of spellings inside a question. Ordinary words ("Bear", "On") count only with a capital inside the sentence."""
    w = q.split()
    return any("".join(N.words(" ".join(w[i:i + n]))) in N.KNOWN[c] for i in range(len(w)) for n in range(1, 5)
               if i + n <= len(w) and w[i][:1].isupper() and (i > 0 or n > 1) and "".join(N.words(w[i])) not in ORDINARY)


def passes(q, c):
    return 3 <= len(q.split()) <= 60 and not named(q, c) and not re.search(r"\d+\s*(?:brands|options|companies|banks|airlines|names|chains)|\btop\s+\d|\$\s*\d|https?:", q, re.I)


def clean(text, c):
    out = []
    for x in (text or "").splitlines():
        x = " ".join(re.sub(r"^\s*(?:[-*\u2022]|\d{1,2}[.)])\s*", "", x).strip().strip('"').translate(N.PLAIN).split())
        if x and passes(x, c) and x.lower() not in [y.lower() for y in out]:
            out.append(x)
    return out[:K.PER_SET]


def write(call, cost, out_path=None, log=print):
    out_path = out_path or OUT
    d = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {"asked": ASK, "authors": AUTHORS, "questions": {}, "full_texts": [], "usd": 0.0}
    for s, model in AUTHORS.items():
        for c, (_, what, _f) in K.CATEGORIES.items():
            while c not in d["questions"].get(s, {}) and sum(t["set"] == s and t["category"] == c for t in d["full_texts"]) < 2:
                if d["usd"] >= STOP:
                    sys.exit(f"STOP: ${d['usd']:.2f} spent")
                got, _attempts, err = call(s, model, ASK.format(what=what))
                if got is None:
                    sys.exit(f"STOP: {s}, {c}: {err}")
                d["usd"] = round(d["usd"] + cost(model, got), 4)
                q = clean(got["text"], c)
                d["full_texts"].append({"set": s, "category": c, "served_model": got["served_model"], "utc": datetime.now(timezone.utc).isoformat(), "text": got["text"], "passed": len(q)})
                if len(q) == K.PER_SET:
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

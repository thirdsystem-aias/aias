#!/usr/bin/env python3
"""model_coder_ia.py -- OPTIONAL second reading of the 120 sampled answers by a model (Claude Sonnet 5.5, not a panel model).
Reported in its own row as "model coder"; it is never pooled with, or called, human coding, and enters no verdict.
Runs only after coder 1's file exists. Paid (inside the reserve of budget_ia.py)."""
import csv
import json
import re
import sys

import config_ia as K

SYSTEM = ("You code which brands a text names. For each brand in the list reply F if the text names it by the listed name "
          "(accents, capitals, hyphens, apostrophes and spacing do not matter), S if it names that brand in another form, and 0 "
          "if it does not name it. A name that appears only inside a web address does not count. A word that matches a brand "
          "but means something else does not count. Reply with one JSON object that maps every listed brand to F, S or 0.")


def request(item):
    user = f"Category: {item['category']}\nBrands: {json.dumps(item['brands'], ensure_ascii=False)}\n\nText:\n{item['text']}"
    return {"model": K.JUDGE, "max_tokens": 2000, "system": SYSTEM, "messages": [{"role": "user", "content": user}],
            "extra_body": {"thinking": {"type": "between_tools"}, "output_config": {"effort": "low"}}}


def parse(text, brands):
    """{brand: code}, or None unless the reply is one JSON object with exactly the listed brands and valid codes."""
    m = re.search(r"\{.*\}", text, re.S)
    try:
        d = json.loads(m.group()) if m else {}
    except json.JSONDecodeError:
        return None
    if set(d) != set(brands) or not {str(v) for v in d.values()} <= {"F", "S", "0"}:
        return None
    return {b: str(v) for b, v in d.items()}


def run(items, client):
    """-> (rows, answers left uncoded after one repeat request)."""
    rows, failed = [], []
    for it in items:
        got = None
        for _ in range(2):
            r = client.messages.create(**request(it))
            got = parse(next((b.text for b in r.content if getattr(b, "type", "") == "text"), ""), it["brands"])
            if got:
                break
        if got is None:
            failed.append(it["id"])
        else:
            rows += [{"sample_id": it["id"], "brand": b, "form": got[b]} for b in it["brands"]]
    return rows, failed


def main():
    from sample_ia import KEYDIR, brand_lists, frame, lock_commit, write_csv
    if sys.argv[1:] != ["--run"]:
        sys.exit(__doc__)
    lock_commit()
    if not (K.DATA / "coded" / "names_coder1.csv").exists():
        sys.exit("REFUSED: coder 1 has not finished")
    import anthropic
    key = {r["sample_id"]: r for r in csv.DictReader(open(KEYDIR / "names_key.csv", encoding="utf-8"))}
    text = {(r["wave"], r["call_id"]): r["text"] for r in frame()}
    bl = {s: [n for _, n in v] for s, v in brand_lists().items()}
    items = [{"id": i, "category": K.CATEGORY[r["substrate"]], "brands": bl[r["substrate"]],
              "text": text[(r["wave"], r["call_id"])]} for i, r in sorted(key.items())]
    rows, failed = run(items, anthropic.Anthropic())
    write_csv(K.DATA / "coded" / "names_MODEL_coder.csv", rows)
    print(len(rows), "cells; uncoded answers:", failed)


if __name__ == "__main__":
    main()

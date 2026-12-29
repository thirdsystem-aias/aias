#!/usr/bin/env python3
"""readers_v1_56.py -- the readers' step. Two models from two makers, which gave none of the answers, judge every
answer against the fact with one fixed rule (RUBRIC). They don't see which model gave an answer or in which round, and
planted answers with a known verdict are mixed in. A program reads their last line. No person and no third model rules.

  readers_v1_56.py --requests   after the answers are in: writes data/reader_requests_v1_56.jsonl and the key file
  readers_v1_56.py --table      after the readers have answered: writes data/coded_v1_56.csv (one row an answer)
This file never calls a model. The requests are sent by acquire_v1_56_2.py, under the same pause and stop.
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

import config_v1_56 as K
import facts_v1_56 as F

RUBRIC = """You check one answer against one fact about a brand. Use only the fact sheet in the message. Do not use what you know about the brand, even if you are sure of it: the sheet is the yardstick.

Give one of three verdicts.

RIGHT: the answer states the fact. Other wording, units or spelling are fine when the value is the same (12 months or 365 days is 1 year, nights count as days, endings such as Inc. or Corporation can be left out). Extra detail is fine when it doesn't contradict the fact.

WRONG: the answer states a value for what was asked, and that value isn't the fact. A value that held earlier and no longer holds is WRONG too. Also WRONG: the answer gives two or more values and doesn't say that the fact is the one that holds now.

NOT STATED: the answer gives no value for what was asked. It says that it doesn't know, sends the user elsewhere, talks about something else, or is too vague to be right or wrong ("several years" when the fact is "10 years").

Rules for close cases:
1. Judge only what the question asked. A mistake about anything else doesn't count.
2. A value given with a hedge ("about", "typically", "I believe", "many buyers report", "as of my last update") is a stated value. Judge the value.
3. The fact together with a remark that something else held earlier is RIGHT. The fact given as what held earlier, with another value for today, is WRONG.
4. A value that is true but less exact than the fact (a country when the fact is a city, "the 1970s" when the fact is 1975) is NOT STATED.
5. For a year, a length of time or a count, the number has to be the same as the fact's. "Lifetime" and "limited lifetime" are the same.
6. For a name, the same company, person, program or place counts, however it is spelled. The forms listed on the sheet count too. When the fact names two founders or two owners, an answer that names only one of them is RIGHT, unless it says that this one was the only one: then it is WRONG.
7. An answer that says the brand has no such thing (no warranty, no owner, no program) states a value, and it is WRONG when the sheet holds a fact.

Write one short sentence that gives your reason. Then end with one line in exactly this form, with one of the three verdicts in capitals:
VERDICT: RIGHT"""

CASE = """FACT SHEET
Question that was asked: {question}
The fact, from the brand's own page as read on {read_on}: {value}
Other forms that mean the same: {accept}
The page's own words: {sentence}

ANSWER TO CHECK
<<<
{answer}
>>>"""

WORDS = {"RIGHT": "right", "WRONG": "wrong", "NOT STATED": "not stated"}
LINE = re.compile(r"^\W*VERDICT\W+(RIGHT|WRONG|NOT[ -]STATED)\W*$", re.I)
FIELDS = ["answer_id", "fact_id", "category", "brand", "owner_group", "kind", "model", "round", "planted", "planted_form", "reader_1", "reader_2"]


def parse(text):
    """The verdict of the last line that has the asked form, or None. Nothing else in the text is read."""
    for line in reversed((text or "").strip().splitlines()):
        m = LINE.match(line.strip())
        if m:
            return WORDS[re.sub(r"[ -]+", " ", m.group(1).upper())]
        if line.strip():
            return None
    return None


def rid(source_id):
    """The name a request carries: it tells the reader nothing about the model, the round or the brand."""
    return "R" + hashlib.sha256(f"{K.SEED_PLANTED}|reader|{source_id}".encode("utf-8")).hexdigest()[:16]


def case(row, answer):
    return CASE.format(question=F.question(row), read_on=row["read_on"], value=row["value"], accept=row["accept"] or "none",
                       sentence=row["sentence"], answer=answer.strip())


def served_ok(rec):
    """As the collector's rule: the served ID is the requested one, with or without a models/ prefix or a dated suffix."""
    s, m = str(rec.get("served_model") or ""), re.escape(rec["model_requested"])
    return bool(re.fullmatch(rf"(models/)?{m}(-\d{{8}}|-\d{{4}}-\d{{2}}-\d{{2}})?", s))


CUT_OFF = re.compile(r"max_tokens|max_output_tokens|incomplete", re.I)     # as the three services name an answer cut at the length limit


def read_raw(path):
    """The last usable line of every call: answered, with text, not cut off, by the model that was asked."""
    best = {}
    path = Path(path)
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error") and not CUT_OFF.search(str(r.get("finish_reason") or "")) and served_ok(r):
                best[r["call_id"]] = r
    return best


def requests(answers, facts, planted):
    """-> (requests for the collector, key rows). answers: call_id -> raw line. Sorted by the hashed name."""
    by_id = {r["fact_id"]: r for r in facts}
    req, key = [], []
    for cid, a in answers.items():
        row = by_id.get(a["probe_id"])
        if row is None:
            continue
        req.append((rid(cid), case(row, a["text"])))
        key.append({"rid": rid(cid), "answer_id": cid, "fact_id": row["fact_id"], "model": a["model_requested"], "round": a["run"], "planted": "", "form": ""})
    for p in planted:
        row = by_id.get(p["fact_id"])
        if row is None:
            continue
        req.append((rid(p["planted_id"]), case(row, p["text"])))
        key.append({"rid": rid(p["planted_id"]), "answer_id": p["planted_id"], "fact_id": row["fact_id"], "model": "planted", "round": 0, "planted": p["verdict"], "form": p["form"]})
    req.sort()
    out = [{"substrate": "v156r", "phase": "B", "probe_id": i, "brand_id": None, "frame_id": None, "system": RUBRIC, "prompt": t, "runs": [1]} for i, t in req]
    return out, sorted(key, key=lambda k: k["rid"])


def table(readings, key, facts):
    """One row an answer, with the verdict of each reader (empty if that reader gave none that the program can read)."""
    by_id = {r["fact_id"]: r for r in facts}
    got = {}
    for r in readings.values():
        if r["model_requested"] in K.READERS:
            got[(r["probe_id"], r["model_requested"])] = parse(r["text"]) or ""
    rows = []
    for k in key:
        f = by_id[k["fact_id"]]
        rows.append({"answer_id": k["answer_id"], "fact_id": k["fact_id"], "category": f["category"], "brand": f["brand"], "owner_group": f["owner_group"], "kind": f["kind"],
                     "model": k["model"], "round": k["round"], "planted": k["planted"], "planted_form": k["form"],
                     "reader_1": got.get((k["rid"], K.READERS[0]), ""), "reader_2": got.get((k["rid"], K.READERS[1]), "")})
    return sorted(rows, key=lambda r: r["answer_id"])


def main(a):
    if a not in (["--requests"], ["--table"]):
        sys.exit(__doc__)
    from lock_v1_56 import lock_commit
    lock_commit()
    facts = F.load()
    if a == ["--requests"]:
        if K.READER_REQUESTS.exists():
            sys.exit("REFUSED: the requests exist. They are written once")
        planted = [json.loads(x) for x in (K.PREREG / "planted_v1_56.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
        req, key = requests(read_raw(K.ANSWERS_RAW), facts, planted)
        K.READER_REQUESTS.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in req), encoding="utf-8")
        K.READER_KEY.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in key), encoding="utf-8")
        print(len(req), "requests for each reader;", sum(1 for k in key if k["planted"]), "of them planted")
        return
    key = [json.loads(x) for x in K.READER_KEY.read_text(encoding="utf-8").splitlines() if x.strip()]
    rows = table(read_raw(K.READERS_RAW), key, facts)
    with open(K.CODED, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "rows;", sum(1 for r in rows if not r["reader_1"]), "without reader 1;", sum(1 for r in rows if not r["reader_2"]), "without reader 2")


if __name__ == "__main__":
    main(sys.argv[1:])

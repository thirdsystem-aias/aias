#!/usr/bin/env python3
"""made_up_cases_v1_56.py -- made-up coded files on which the two scoring programs have to give the same labels and
figures. It uses no program of scripts/, so the writer of the second program may read it. No model is called.

  made_up_cases_v1_56.py OUT    writes OUT/NAME.csv for every case and OUT/cases.json (name -> number of facts, whether
                                the program has to refuse the file with the word STOP)
"""
import csv
import json
import random
import sys
from pathlib import Path

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
VERDICTS = ["right", "wrong", "not stated"]
FIELDS = ["answer_id", "fact_id", "category", "brand", "owner_group", "kind", "model", "round", "planted", "planted_form", "reader_1", "reader_2"]


def case(seed, brands=56, right=0.80, slip=0.02, facts=(2, 3), slip_2=None):
    """A study of made-up answers: each reader gives the true verdict except for a share of slips (slip_2: of reader 2, if
    it is another one). Two pairs of brands share an owner."""
    rnd = random.Random(seed)
    rows, n = [], 0

    def read(v, s=slip):
        return rnd.choice([x for x in VERDICTS if x != v]) if rnd.random() < s else v

    def two(v):
        return {"reader_1": read(v), "reader_2": read(v, slip if slip_2 is None else slip_2)}
    for b in range(brands):
        owner = f"Owner {b // 2}" if b < 4 else f"Brand {b}"
        for f in range(rnd.choice(facts)):
            n += 1
            base = {"fact_id": f"c{b % 7}:Brand {b}:k{f}", "category": f"c{b % 7}", "brand": f"Brand {b}", "owner_group": owner, "kind": f"k{f}"}
            for m in MODELS:
                usual = rnd.choices(VERDICTS, [right, (1 - right) * 0.65, (1 - right) * 0.35])[0]
                for k in (1, 2):
                    v = usual if rnd.random() < 0.9 else rnd.choice(VERDICTS)
                    rows.append({"answer_id": f"a{n}|{m}|{k}", **base, "model": m, "round": k, "planted": "", "planted_form": "", **two(v)})
            for v in ("wrong", "right"):
                rows.append({"answer_id": f"P|{v}|{n}", **base, "model": "planted", "round": 0, "planted": v, "planted_form": str(rnd.randrange(0, 9 if v == "wrong" else 6)), **two(v)})
            if n <= 40:
                rows.append({"answer_id": f"P|none|{n}", **base, "model": "planted", "round": 0, "planted": "not stated", "planted_form": "0", **two("not stated")})
    return rows, n


def cases():
    out = {}
    out["readers agree well"] = case(1)
    out["readers agree fairly"] = case(2, slip=0.05)
    out["readers agree badly"] = case(3, slip=0.15)
    out["one good and one middling reader"] = case(9, slip_2=0.18)
    out["wrong answers are rare"] = case(4, right=0.97)
    rows, n = case(5, slip=0.0)
    out["readers never differ"] = rows, n
    out["readers never agree"] = [dict(r, reader_2=VERDICTS[(VERDICTS.index(r["reader_1"]) + 1) % 3]) for r in rows], n
    out["every verdict is right"] = [dict(r, reader_1="right", reader_2="right") if not r["planted"] else r for r in rows], n
    out["reader 2 never says not stated"] = [dict(r, reader_2="right" if r["reader_2"] == "not stated" else r["reader_2"]) for r in rows], n
    out["both readers flag everything"] = [dict(r, reader_1="wrong", reader_2="wrong") for r in rows], n
    rows, n = case(6)
    lost = random.Random(60)
    out["some readings are missing"] = [dict(r, **({lost.choice(["reader_1", "reader_2"]): ""} if lost.random() < 0.04 else {})) for r in rows], n
    out["one model is missing"] = [r for r in rows if r["model"] != MODELS[2]], n
    out["one reader is missing"] = [dict(r, reader_2="") for r in rows], n
    out["a company in one round only"] = [r for r in rows if not (r["owner_group"] == "Owner 1" and str(r["round"]) == "2")], n
    out["no flag in round 1"] = [dict(r, reader_1="right") if r["round"] == 1 and r["reader_1"] == "wrong" else r for r in rows], n
    out["too few companies"] = case(7, brands=41)[0], case(7, brands=41)[1]
    out["rows in another order"] = random.Random(8).sample(rows, len(rows)), n
    out["an answer twice"] = rows + [dict(rows[0], answer_id="again")], n
    out["a planted answer twice"] = rows + [dict(next(r for r in rows if r["planted"] == "wrong"), answer_id="again")], n
    out["an unknown planted verdict"] = rows + [dict(next(r for r in rows if r["planted"] == "wrong"), answer_id="other", planted="perhaps")], n
    some = rows[0]["fact_id"]                    # a fact of an ordinary study, for the files that have to be refused
    of = lambda r, v: r["fact_id"] == some and r["planted"] == v
    out["a planted wrong answer is missing"] = [r for r in rows if not of(r, "wrong")], n
    out["a planted right answer is missing"] = [r for r in rows if not of(r, "right")], n
    out["no planted right answers"] = [r for r in rows if r["planted"] != "right"], n
    out["a fact without any row"] = [r for r in rows if r["fact_id"] != some], n
    out["a model outside the list"] = [dict(r, model="gpt-4o") if i == 3 and not r["planted"] else r for i, r in enumerate(rows)], n
    out["a third round"] = [dict(r, round=3) if i == 3 and not r["planted"] else r for i, r in enumerate(rows)], n
    out["a company that is empty"] = [dict(r, owner_group="") if i == 3 else r for i, r in enumerate(rows)], n
    out["a company of spaces, in a planted row"] = [dict(r, owner_group="  ") if of(r, "wrong") else r for r in rows], n
    out["more facts than were asked"] = rows, n - 1
    out["no rows, and facts were asked"] = [], 150
    out["no rows"] = [], 0
    return out


STOPS = ("an answer twice", "a planted answer twice", "an unknown planted verdict", "a planted wrong answer is missing", "a planted right answer is missing", "no planted right answers",
         "a fact without any row", "a model outside the list", "a third round", "a company that is empty", "a company of spaces, in a planted row", "more facts than were asked", "no rows, and facts were asked")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    d = Path(sys.argv[1])
    d.mkdir(parents=True, exist_ok=True)
    made = cases()
    for name, (rows, n) in made.items():
        with open(d / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    (d / "cases.json").write_text(json.dumps({k: {"facts": n, "stop": k in STOPS} for k, (_, n) in made.items()}, indent=1) + "\n", encoding="utf-8")
    print(len(made), "cases written")

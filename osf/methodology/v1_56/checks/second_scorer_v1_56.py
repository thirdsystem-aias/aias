#!/usr/bin/env python3
"""Second scoring program of "Accuracy" (v1.56).

Written from the registration (sections 2.3, 3 and 4) and from
checks/SECOND_SCORER_BRIEF.md alone. The first program was never opened.
Every place where the text can be read in two ways is in SECOND_SCORER_NOTES.md.

    second_scorer_v1_56.py CODED FACTS OUT
"""
import csv
import json
import math
import sys

from scipy.stats import beta, t as student_t

VERDICTS = ("right", "wrong", "not stated")
MODELS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
ROUNDS = ("1", "2")
READERS = ("reader_1", "reader_2")
DIFFER = "readers differ"
COLUMNS = ("answer_id", "fact_id", "category", "brand", "kind", "owner_group", "model",
           "round", "planted", "planted_form", "reader_1", "reader_2")
CAUGHT_ABOVE = 0.80
FALSE_FLAGS_BELOW = 0.05
MIN_COMPANIES = 40


class Stop(Exception):
    pass


# ---------------------------------------------------------------- reading

def refuse(real, planted, facts):
    """Section 3, "When nothing is scored", points 4 to 8. Points 1 to 3 are in read_coded."""
    rows = real + planted
    for row in real:
        if row["model"] not in MODELS:
            raise Stop("4: a real answer of the model %r" % row["model"])
        if row["round"] not in ROUNDS:
            raise Stop("5: a real answer in round %r" % row["round"])
    for row in rows:
        if not row["owner_group"].strip():
            raise Stop("6: no company in the row %r" % row["answer_id"])
    on_file = {row["fact_id"] for row in rows}
    if len(on_file) > facts:
        raise Stop("7: %d facts on file, %d asked" % (len(on_file), facts))
    for known in ("wrong", "right"):
        lacking = on_file - {row["fact_id"] for row in planted if row["planted"] == known}
        if lacking:
            raise Stop("8: no planted %s answer for %r" % (known, min(lacking)))
    if len(on_file) < facts:
        raise Stop("8: %d facts on file, %d asked" % (len(on_file), facts))


def read_coded(path):
    with open(path, encoding="utf-8-sig", newline="") as handle:
        table = csv.DictReader(handle)
        missing = [c for c in COLUMNS if c not in (table.fieldnames or [])]
        if missing:
            raise Stop("columns missing: " + ", ".join(missing))
        rows = [{c: (row[c] or "") for c in COLUMNS} for row in table]
    real, planted, seen = [], [], set()
    for row in rows:
        if row["planted"] == "":
            key = ("real", row["fact_id"], row["model"], row["round"])
            real.append(row)
        elif row["planted"] in VERDICTS:
            key = ("planted", row["fact_id"], row["planted"])
            planted.append(row)
        else:
            raise Stop("3: unknown word in the column planted: %r" % row["planted"])
        if key in seen:
            raise Stop(("1" if key[0] == "real" else "2") + ": two answers for " + " | ".join(key))
        seen.add(key)
    return real, planted


def judged(row):
    return all(row[r] in VERDICTS for r in READERS)


def flagged(row):
    return all(row[r] == "wrong" for r in READERS)


def outcome(row):
    """The verdict that a judged answer counts under."""
    return row["reader_1"] if row["reader_1"] == row["reader_2"] else DIFFER


# ---------------------------------------------------------------- ranges

def companies(rows):
    return sorted({row["owner_group"] for row in rows})


def leave_one_out(rows, figure):
    """The range from leaving out one company at a time, uncut, or None."""
    names = companies(rows)
    g = len(names)
    if g < 2:
        return None
    left = [figure([row for row in rows if row["owner_group"] != name]) for name in names]
    if any(v is None for v in left):
        return None
    mean = math.fsum(left) / g
    spread = math.sqrt((g - 1) / g * math.fsum((v - mean) ** 2 for v in left))
    half = float(student_t.ppf(0.975, g - 1)) * spread
    centre = figure(rows)
    return centre - half, centre + half


def exact_binomial(x, n):
    lo = 0.0 if x == 0 else float(beta.ppf(0.025, x, n - x + 1))
    hi = 1.0 if x == n else float(beta.ppf(0.975, x + 1, n - x))
    return lo, hi


def share(rows, hit):
    def part(some):
        return sum(1 for row in some if hit(row)) / len(some) if some else None

    n = len(rows)
    hits = sum(1 for row in rows if hit(row))
    out = {"value": part(rows), "lo": None, "hi": None,
           "groups": len(companies(rows)), "hits": hits, "n": n}
    jack = leave_one_out(rows, part)
    if jack is not None:
        lo, hi = exact_binomial(hits, n)
        out["lo"] = min(1.0, max(0.0, min(lo, jack[0])))
        out["hi"] = min(1.0, max(0.0, max(hi, jack[1])))
    return out


# ---------------------------------------------------------------- agreement

def verdict_counts(rows):
    return [sum(1 for row in rows for r in READERS if row[r] == v) for v in VERDICTS]


def alpha(rows):
    n = len(rows)
    counts = verdict_counts(rows)
    if n < 2 or sum(1 for c in counts if c) < 2:
        return None
    d = sum(1 for row in rows if row["reader_1"] != row["reader_2"])
    return 1 - (2 * n - 1) * 2 * d / sum(c * (2 * n - c) for c in counts)


def ac1(rows):
    n = len(rows)
    if n < 2:
        return None
    a = sum(1 for row in rows if row["reader_1"] == row["reader_2"]) / n
    p = [c / (2 * n) for c in verdict_counts(rows)]
    e = math.fsum(q * (1 - q) for q in p) / 2
    return (a - e) / (1 - e)


def ranged(rows, figure):
    out = {"value": figure(rows), "lo": None, "hi": None, "groups": len(companies(rows))}
    if out["value"] is not None:
        jack = leave_one_out(rows, figure)
        if jack is not None:
            out["lo"], out["hi"] = jack
    return out


# ---------------------------------------------------------------- the test

def label_of(floor, caught, false_flags):
    ends = (caught["lo"], caught["hi"], false_flags["lo"], false_flags["hi"])
    if not floor or None in ends:
        return "UNDETERMINED"
    if caught["lo"] > CAUGHT_ABOVE and false_flags["hi"] < FALSE_FLAGS_BELOW:
        return "CONFIRMED"
    if caught["hi"] < CAUGHT_ABOVE or false_flags["lo"] > FALSE_FLAGS_BELOW:
        return "FALSIFIED"
    return "UNDETERMINED"


def at_least_of_100(p, f):
    if p is None or f is None:
        return None
    if not p > f:
        return 0
    return math.floor(100 * (p - f) / (p * (1 - f)))


def plain_shares(rows):
    n = len(rows)
    out = {"n": n}
    for name in VERDICTS + (DIFFER,):
        out[name] = sum(1 for row in rows if outcome(row) == name) / n
    return out


def table_by(rows, column):
    return {value: plain_shares([row for row in rows if row[column] == value])
            for value in sorted({row[column] for row in rows})}


def descriptions(good, false_flags):
    everything = {name: share(good, lambda row, name=name: outcome(row) == name)
                  for name in VERDICTS + (DIFFER,)}
    said = {}
    for model in MODELS:
        mine = [row for row in good if row["model"] == model]
        said[model] = {r: (sum(1 for row in mine if row[r] == "wrong") / len(mine)
                           if mine else None) for r in READERS}
    second = {(row["fact_id"], row["model"]): row for row in good if row["round"] == "2"}
    first = [row for row in good if row["round"] == "1" and flagged(row)
             and (row["fact_id"], row["model"]) in second]
    return {
        "n": len(good),
        "all": everything,
        "wrong_by_at_least_one_reader":
            share(good, lambda row: any(row[r] == "wrong" for r in READERS)),
        "by_model": table_by(good, "model"),
        "by_kind": table_by(good, "kind"),
        "by_category": table_by(good, "category"),
        "by_round": table_by(good, "round"),
        "said_wrong_by_reader_and_model": said,
        "flags_right_at_least_of_100":
            at_least_of_100(everything["wrong"]["lo"], false_flags["hi"]),
        "flags_come_back":
            share(first, lambda row: flagged(second[(row["fact_id"], row["model"])])),
    }


def score(real, planted, facts):
    good = [row for row in real if judged(row)]
    kind = {v: [row for row in planted if row["planted"] == v] for v in VERDICTS}

    def of_facts(count):
        return count / facts if facts else 0.0

    by_round = {"%s|%s" % (m, r): of_facts(sum(1 for row in good
                                               if row["model"] == m and row["round"] == r))
                for m in MODELS for r in ROUNDS}
    of_planted = {v: of_facts(sum(1 for row in kind[v] if judged(row)))
                  for v in ("wrong", "right")}
    owners = len(companies(good))
    floor = (all(v >= 0.9 for v in by_round.values())
             and all(v >= 0.9 for v in of_planted.values())
             and owners >= MIN_COMPANIES)

    caught = share(kind["wrong"], flagged)
    false_flags = share([row for row in kind["right"] if judged(row)], flagged)
    label = label_of(floor, caught, false_flags)
    word = "NOT ENOUGH ANSWERS" if not floor else {
        "CONFIRMED": "READY", "FALSIFIED": "NOT READY",
        "UNDETERMINED": "NOT SHOWN READY"}[label]

    by_reader = {r: {v: {"n": len(kind[v]),
                         "as_planted": sum(1 for row in kind[v] if row[r] == v)}
                     for v in VERDICTS} for r in READERS}
    by_form = {}
    for v in ("wrong", "right"):
        by_form[v] = {}
        for form in sorted({row["planted_form"] for row in kind[v]}):
            some = [row for row in kind[v] if row["planted_form"] == form]
            by_form[v][form] = {"n": len(some), "flagged": sum(1 for row in some if flagged(row))}

    return {
        "bars": {"caught_above": CAUGHT_ABOVE, "false_flags_below": FALSE_FLAGS_BELOW},
        "n_facts": facts,
        "answers_expected": facts * len(MODELS) * len(ROUNDS),
        "answers_on_file": len(real),
        "answers_judged_by_both": len(good),
        "judged_share_by_model_and_round": by_round,
        "judged_share_of_planted": of_planted,
        "owner_groups": owners,
        "floor_met": floor,
        "H1_flags_hold": {"label": label, "caught": caught, "false_flags": false_flags},
        "planted": {"by_reader": by_reader, "flagged_by_form": by_form},
        "agreement": {"n": len(good),
                      "same_verdict": share(good, lambda row: row["reader_1"] == row["reader_2"]),
                      "alpha": ranged(good, alpha),
                      "ac1": ranged(good, ac1)},
        "fact_check": word,
        "shares": descriptions(good, false_flags) if word == "READY" else None,
    }


def main(argv):
    if len(argv) != 4:
        print("use: second_scorer_v1_56.py CODED FACTS OUT", file=sys.stderr)
        return 2
    try:
        if not (argv[2].isascii() and argv[2].isdigit()):
            raise Stop("FACTS has to be a whole number")
        real, planted = read_coded(argv[1])
        refuse(real, planted, int(argv[2]))
        result = score(real, planted, int(argv[2]))
    except Stop as stop:
        print("STOP: %s" % stop, file=sys.stderr)
        return 1
    with open(argv[3], "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False)
        handle.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

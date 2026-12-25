"""score_v1_47.py -- reads v0.80's public answers once v0.80 has its own result, and applies the registered rules. No random draw.
Writes data/v147_verdicts.json and data/v147_brands.csv, once. It never prints which brand is named most."""
import csv
import io
import json
import subprocess
import sys

import numpy as np

import config_v1_47 as K
import model_v1_47 as M


def show(path, ref):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else None


def read(text):
    return list(csv.DictReader(io.StringIO(text)))


def source():
    """The coded answers of v0.80, its joins of spellings, and the commit they come from."""
    ref = subprocess.run(["git", "rev-parse", K.SOURCE], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout.strip()
    if show(f"{K.SOURCE_DIR}/v80_verdicts.json", ref) is None:
        sys.exit("REFUSED: v0.80 has no result of its own yet")
    joins = show(f"{K.SOURCE_DIR}/joins_v0_80.csv", ref)
    return ref, read(show(f"{K.SOURCE_DIR}/v80_coded.csv", ref)), read(joins) if joins else []


def joined(rows, joins):
    """v0.80's joins of spellings, as its own scorer applies them. A brand counts once an answer."""
    j = {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in joins}
    return [{**r, "names": [b for b in dict.fromkeys(j.get((r["category"], x), x) for x in r["brands"].split("|") if x) if b]} for r in rows]


def traits():
    return read((K.PREREG / "traits_v1_47.csv").read_text(encoding="utf-8"))


def cubes(rows, T, models=K.MODELS):
    """{category: (names, x, y, z, t)}. A question counts if every model has a usable answer to it."""
    got = {(r["question"], r["model"]): set(r["names"]) for r in rows}
    out = {}
    for c in dict.fromkeys(r["category"] for r in T):
        q = [r for r in T if r["category"] == c and all((r["question"], m) in got for m in models)]
        names = sorted({b for r in q for m in models for b in got[(r["question"], m)]})
        s = {k: [r for r in q if r["set"] in k] for k in (K.OURS, K.OTHERS)}
        if len(s[K.OURS]) < K.MIN_OURS or not names:
            continue
        x, z = [np.array([[float(r[t]) for t in K.TRAITS] for r in v]).reshape(-1, len(K.TRAITS)) for v in s.values()]
        y, t = [np.array([[np.mean([b in got[(r["question"], m)] for m in models]) for b in names] for r in v]).reshape(-1, len(names)) for v in s.values()]
        if len(z):
            out[c] = (names, x, y, z, t)
    return out


def run(rows, T, models=K.MODELS):
    C = cubes(rows, T, models)
    R = {c: M.category(x, y, z, t) for c, (_, x, y, z, t) in C.items()}
    return C, R, M.verdicts(R)


def everything(rows, T):
    C, R, v = run(rows, T)
    side = {"all 24 questions of the others as they are": M.verdicts(R, ("all",)), "questions with no word on price": M.verdicts(R, ("neither",)), "low price alone": M.verdicts(R, ("low_price",)), "pay more alone": M.verdicts(R, ("pay_more",))}
    for m in K.MODELS:
        side[f"without {m}"] = run(rows, T, [k for k in K.MODELS if k != m])[2]
    for s in K.OTHERS:
        side[f"only the questions of set {s}"] = run(rows, [r for r in T if r["set"] in K.OURS + (s,)], K.MODELS)[2]
    side["only the grid to fit on"] = None
    keep, K.MIN_OURS = K.MIN_OURS, 10
    side["only the grid to fit on"] = run(rows, [r for r in T if r["set"] != "claude"])[2]
    K.MIN_OURS = keep
    v["by_category"] = {c: {w: round(100 * M.miss(r, w, ("low_price", "pay_more")), 1) for w in ("model", "average", "category", "same_kind")} for c, r in R.items() if M.miss(r, "model", ("low_price", "pay_more")) is not None}
    v["beside"] = side
    table = [{"category": c, "group": r["group"], "questions": r["questions"], "brand": C[c][0][r["brand"]].lstrip("~"), **{n: round(100 * float(r[k]), 1) for k, n in (("seen", "seen"), ("model", "model"), ("average", "brand_average"), ("category", "category_average"), ("same_kind", "same_kind"), ("half", "margin"))}} for c, rs in R.items() for r in rs]
    return v, table


WORDS = {"CONFIRMED": "Knowing what a question asks for makes a brand's share on other people's questions clearly easier to predict than its average does.",
         "FALSIFIED": "Knowing what a question asks for takes away less than a tenth of the miss, or doesn't beat the category's average. The idea is dropped.",
         "UNDETERMINED": "The study can't say whether knowing what a question asks for takes away a tenth of the miss or more."}


def main():
    from lock_v1_47 import guard
    guard()
    out = K.DATA / "v147_verdicts.json"
    if out.exists():
        sys.exit("REFUSED: the result exists. It is scored once")
    ref, rows, joins = source()
    v, table = everything(joined(rows, joins), traits())
    out.write_text(json.dumps({"source_commit": ref, **v}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    with (K.DATA / "v147_brands.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(table)
    print("H_Traits_Help", v["H_Traits_Help"], "|", WORDS[v["H_Traits_Help"]])
    print("H_Beats_Same_Kind", v["H_Beats_Same_Kind"], "| H_Margin", v["H_Margin"], "| offer", v.get("offer"))


if __name__ == "__main__":
    main()

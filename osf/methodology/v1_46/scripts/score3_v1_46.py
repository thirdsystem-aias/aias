"""score3_v1_46.py -- the third scorer: the review's scorer with one reading corrected.

review/score_blind_v1_46.py was written from the registration text alone and committed before its author opened the other scripts. It took "the set" of step 6
to be both sets together. The text now says that it is the question's own set, and this file follows it. Nothing else in the figures changed.
It reads the answers with its own reader and shares no function with the other two scorers. Prints SAME or DIFFERENT.
"""
import csv
import hashlib
import io
import json
import math
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

SERVICES = ("GRO", "QSR", "APR", "PHA", "CVF", "FAS")
T975 = {1: 12.706204736432095, 2: 4.302652729696142, 3: 3.182446305284263, 4: 2.7764451051977987,
        5: 2.5705818366147395, 6: 2.4469118487916806, 7: 2.3646242510102993}


def mean(x):
    x = list(x)
    return math.fsum(x) / len(x)


def sd(x):
    x = list(x)
    m = mean(x)
    return math.sqrt(math.fsum((a - m) ** 2 for a in x) / (len(x) - 1))


# ---- reading ----------------------------------------------------------------------------------------------
def norm(t):
    t = unicodedata.normalize("NFC", t)
    for c in "\u2018\u2019\u02bc":
        t = t.replace(c, "'")
    for c in "\u2010\u2011\u2012":
        t = t.replace(c, "-")
    for c in "\u00a0\u202f":
        t = t.replace(c, " ")
    return t


def strip_urls(t):
    t = re.sub(r"\]\(\s*https?://[^)]*\)", "]", t)
    return re.sub(r"(?:https?://|www\.)\S+", " ", t)


def names_in(text, registry):
    """registry: rows with brand, aliases (|), match_rule (ci or cs). Set of brands named as whole words."""
    t = norm(strip_urls(text or ""))
    out = set()
    for r in registry:
        for a in r["aliases"].split("|"):
            a = norm(a.strip())
            if a and re.search(r"(?<![^\W_])" + re.escape(a) + r"(?![^\W_])", t,
                               re.I if r["match_rule"] == "ci" else 0):
                out.add(r["brand"])
                break
    return out


def cells_services(v44_rows, v128_rows, registries):
    """registries: {code: rows}. Gives cells (category, set, question, ai, run, brand, 0 or 1)."""
    out = []
    for rows, which in ((v44_rows, "1"), (v128_rows, "2")):
        for r in rows:
            c = r["substrate"]
            if c not in registries or r["status"] != "ok":
                continue
            if which == "1" and r["phase"] != "B":
                continue
            if which == "2" and r["role"] != "CEP":
                continue
            hit = names_in(r["text"], registries[c])
            for b in registries[c]:
                out.append((c, which, r["probe_id"], r["model_requested"], str(r["run"]), b["brand"], int(b["brand"] in hit)))
    return out


def cells_products(rows):
    out = []
    for r in rows:
        if r["substrate"] not in ("v0.19", "v0.22") or r["probe_id"].startswith("C0-"):
            continue
        out.append((r["substrate"], "1" if r["probe_id"].startswith("P0-") else "2", r["probe_id"], r["model"],
                    str(r["run"]), r["brand"], int(r["mentioned"])))
    return out


# ---- figures ----------------------------------------------------------------------------------------------
def shares(cells):
    """{category: {set: {question: {brand: plain share}}}}: runs first, then AIs."""
    box = {}
    for c, s, q, ai, run, b, x in cells:
        box.setdefault(c, {}).setdefault(s, {}).setdefault(q, {}).setdefault(b, {}).setdefault(ai, []).append(x)
    return {c: {s: {q: {b: mean(mean(v) for v in ais.values()) for b, ais in bs.items()} for q, bs in qs.items()}
                for s, qs in ss.items()} for c, ss in box.items()}


def move(a, b, keep):
    d = math.sqrt(mean((a[k] - b[k]) ** 2 for k in keep) / 2)
    s = sd([(a[k] + b[k]) / 2 for k in keep])
    return d / s if s > 0 else None


def apart(series, keep):
    """series: {brand: values, one a question, same order}. Part of pairs beyond 1.96 standard errors."""
    keep = sorted(keep)
    yes = n = 0
    for i, a in enumerate(keep):
        for b in keep[i + 1:]:
            d = [x - y for x, y in zip(series[a], series[b])]
            m, se = mean(d), sd(d) / math.sqrt(len(d))
            n += 1
            yes += (abs(m) > 1e-12) if se < 1e-12 else (abs(m / se) > 1.96)
    return yes / n


def category(sets, floor=0.05):
    if set(sets) != {"1", "2"}:
        return None
    brands = sorted(next(iter(sets["1"].values())))
    plain = {s: {b: mean(q[b] for q in sets[s].values()) for b in brands} for s in sets}
    if any(math.fsum(plain[s].values()) == 0 for s in plain):
        return None
    ment = {s: {b: plain[s][b] / math.fsum(plain[s].values()) for b in brands} for s in plain}
    keep = [b for b in brands if (plain["1"][b] + plain["2"][b]) / 2 >= floor - 1e-12]
    if len(keep) < 5:
        return None
    mp, mm = move(plain["1"], plain["2"], keep), move(ment["1"], ment["2"], keep)
    if not mp or not mm:
        return None
    where = [(s, q) for s in ("1", "2") for q in sorted(sets[s])]
    qs = [sets[s][q] for s, q in where]
    M = {s: mean(math.fsum(q.values()) for q in sets[s].values()) for s in sets}
    lin = {b: [ment[s][b] + (sets[s][q][b] - ment[s][b] * math.fsum(sets[s][q].values())) / M[s] for s, q in where] for b in brands}
    return {"brands_in": len(keep), "move_plain": mp, "move_mentions": mm, "log_ratio": math.log(mm / mp),
            "apart_plain": apart({b: [q[b] for q in qs] for b in brands}, keep), "apart_mentions": apart(lin, keep)}


def score(cells):
    sh = shares(cells)
    cats = {c: category(sh[c]) for c in sorted(sh)}
    cats = {c: r for c, r in cats.items() if r}
    k = len(cats)
    out = {"categories": cats, "n_categories": k, "word": "UNDETERMINED"}
    if k < 2:
        return out
    L = [r["log_ratio"] for r in cats.values()]
    m, h = mean(L), T975[k - 1] * sd(L) / math.sqrt(k)
    ap, am = mean(r["apart_plain"] for r in cats.values()), mean(r["apart_mentions"] for r in cats.values())
    out.update(figure=math.exp(m), low=math.exp(m - h), high=math.exp(m + h), apart_plain=ap, apart_mentions=am)
    if k >= 6:
        if out["figure"] <= 0.90 and out["high"] < 1 and ap - am <= 0.03 + 1e-12:
            out["word"] = "CONFIRMED"
        elif out["low"] > 0.90:
            out["word"] = "FALSIFIED"
    return out


def published(study):
    """The files of the test at the commits of input_pins_v1_46.json, each checked against its SHA-256."""
    pins, root, got = json.loads((study / "prereg/input_pins_v1_46.json").read_text()), study.parents[2], {}
    for k, want in pins.items():
        b = subprocess.run(["git", "-C", str(root), "show", k], capture_output=True, check=True).stdout
        if hashlib.sha256(b).hexdigest() != want:
            sys.exit("REFUSED: " + k + " differs from its pin")
        got[k.split(":")[1].split("/")[-1]] = b.decode("utf-8-sig")
    rows = {n: [json.loads(x) for x in t.splitlines() if x.strip()] if n.endswith("jsonl") else list(csv.DictReader(io.StringIO(t))) for n, t in got.items()}
    reg = {c: next(r for n, r in rows.items() if n.startswith(c.lower() + "_")) for c in SERVICES}
    return cells_services(rows["v44_raw.jsonl"], rows["v128_raw.jsonl"], reg) + cells_products(rows["v112_mentions.csv"])


def same(first, third):
    near = [(first["ratio"], third["figure"]), (first["low"], third["low"]), (first["high"], third["high"]),
            (first["separates"]["share"], third["apart_plain"]), (first["separates"]["mentions"], third["apart_mentions"])]
    return first["word"] == third["word"] and first["categories"] == third["n_categories"] and all(abs(a - b) < 1e-9 for a, b in near)


if __name__ == "__main__":
    from lock_v1_46 import guard
    guard()
    here = Path(__file__).resolve().parents[1]
    one, three = json.loads((here / "data/v146_verdict.json").read_text())["main"], score(published(here))
    ok = same(one, three)
    print("SAME" if ok else f"DIFFERENT {one} { {k: v for k, v in three.items() if k != 'categories'} }")
    sys.exit(not ok)

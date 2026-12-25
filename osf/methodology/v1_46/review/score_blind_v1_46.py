"""v1.46: a third scorer, written from the registration text alone (sections 3 and 4).

Its author had not opened any other script, power file or tuning file of v1.46 when it was committed.
It imports nothing from them. Plain Python.

READINGS where the text left a choice (each is a constant or a comment here):
 R1  An answer that is missing or failed is left out of its AI's average; an AI without answers is left out.
 R2  A category's pairs and the spread (standard deviation) use the brands that are in (step 3), not the whole list.
 R3  The sum of shares that divides (step 2, and m in step 6) runs over ALL listed brands, in or not.
 R4  Step 6: "the set" is all questions of both sets together.
 R5  A pair whose standard error is 0 is told apart if its mean difference is not 0.
 R6  A category where a move or a spread is 0 has no log and leaves.
"""
import csv, io, json, math, re, sys, unicodedata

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
    qs = [sets[s][q] for s in ("1", "2") for q in sorted(sets[s])]
    tot = [math.fsum(q.values()) for q in qs]
    M = mean(tot)
    share = {b: mean(q[b] for q in qs) for b in brands}
    v = {b: share[b] / M for b in brands}
    lin = {b: [v[b] + (q[b] - v[b] * m) / M for q, m in zip(qs, tot)] for b in brands}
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

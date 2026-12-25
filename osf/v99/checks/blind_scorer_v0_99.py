#!/usr/bin/env python3
"""Blind scorer of v0.99, written from sections 2.2 to 6 of the registration alone,
before any script of the study was opened. Standard library only.

core(answers, v80, brands, spellings, top3): plain rows in, labels and figures out.
  answers    rows (category, set, place, model, text or None); sets people, twins, ours, bare, more
             place of 'ours' is any key that v80 shares
  v80        rows (category, set, key, model, text or None); ours_keys says which are asked again
  brands     {category: [24 names]}; spellings {category: [(spelling, brand)]}
"""
import math
import re
import unicodedata

T975 = {1: 12.706204736, 2: 4.302652730, 3: 3.182446305, 4: 2.776445105, 5: 2.570581836,
        6: 2.446911851, 7: 2.364624252, 8: 2.306004135}
STOP = set("are because depends has have here if is should sorry there they was were which will would you".split())
MARK = "\x01"          # stands for the 's of a possessive


# ---------- section 3 ----------
def plain(t):
    t = re.sub("[\u2122\u00ae\u00a9\u2120]", "", t)
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub("[\u2018\u2019\u02bc\u0060\u00b4\u2032]", "'", t)


def words(t):
    """[(word, word without its 's or None)]"""
    t = plain(t).replace("&", " and ")
    t = re.sub(r"'s(?![a-z0-9])", MARK, t)
    t = t.replace("'", "")
    out = []
    for w in re.findall(r"[a-z0-9\x01]+", t):
        base = w.replace(MARK, "")
        full = w.replace(MARK, "s")
        out.append((full, base if w.endswith(MARK) and base else None))
    return out


def key(ws):
    ws = list(ws)
    if len(ws) > 1 and ws[0] == "the":
        ws = ws[1:]
    return "".join(ws)


def table(pairs):
    return {key([w for w, _ in words(s)]): b for s, b in pairs}


def lines_of(text):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    t = re.sub(r"(?:https?://|www\.)\S+", " ", t)
    t = re.sub(r"\*+|__+|`", "", t)
    ls = [x.strip() for x in t.splitlines() if x.strip()]
    if 1 <= len(ls) <= 2:
        i = max(range(len(ls)), key=lambda j: len(ls[j]))
        long = ls[i]
        num = r"(?:(?<=\s)|^)\(?\d{1,2}[.)]\s+"
        if len(re.findall(num, long)) >= 2:
            parts = re.split(num, long)
        else:
            comma = r",(?!\d{3}(?!\d))"
            parts = [long]
            if len(re.findall(comma, long)) >= 2:
                long = long.rsplit(":", 1)[-1]
                parts = re.split(comma, long)
                parts = parts[:-1] + re.split(r"\s+and\s+|^\s*and\s+", parts[-1], maxsplit=1)
        ls = ls[:i] + [p.strip() for p in parts if p.strip()] + ls[i + 1:]
    return ls


def brand_of(line, tab):
    line = re.sub(r"^\s*(?:[-\u2022\u2013\u2014\u00b7*+#>\u25cf\u25aa]+\s*)*(?:\(?\d{1,2}[.)]\s*)?", "", line).strip()
    if line.endswith(":"):
        return None
    line = re.split(r"[:(\[{|\u2192\u21d2]|->|=>|\s[-\u2010-\u2015]+\s", line, maxsplit=1)[0]
    ws = words(line)
    if not ws or len(ws) > 8:
        return None
    for k in range(len(ws), 0, -1):
        head = [w for w, _ in ws[:k]]
        hit = tab.get(key(head))
        if hit is None and ws[k - 1][1]:
            hit = tab.get(key(head[:-1] + [ws[k - 1][1]]))
        if hit is not None:
            return None if any(w in STOP for w, _ in ws[k:]) else hit
    return None


def read(text, tab):
    return {b for b in (brand_of(x, tab) for x in lines_of(text)) if b}


# ---------- section 4 ----------
def mean(x):
    return sum(x) / len(x)


def ranks(v):
    v = [round(x, 9) for x in v]
    return [sum(1 for y in v if y < x) + (sum(1 for y in v if y == x) + 1) / 2 for x in v]


def order(a, b):
    if len({round(x, 9) for x in a}) == 1 or len({round(x, 9) for x in b}) == 1:
        return 0.0
    r, s = ranks(a), ranks(b)
    mr, ms = mean(r), mean(s)
    return sum((x - mr) * (y - ms) for x, y in zip(r, s)) / math.sqrt(
        sum((x - mr) ** 2 for x in r) * sum((y - ms) ** 2 for y in s))


def move(a, b):
    d = sorted(abs(x - y) for x, y in zip(a, b) if round((x + y) / 2, 9) >= 0.10)
    if not d:
        return 0.0
    n = len(d)
    return (d[(n - 1) // 2] + d[n // 2]) / 2


def var(x):
    m = mean(x)
    return sum((y - m) ** 2 for y in x) / (len(x) - 1)


def cols(m):
    return list(zip(*m))


def gap(A, B, paired=False):
    """A, B: one row a question, one column a brand."""
    top = bot = 0.0
    for x, y in zip(cols(A), cols(B)):
        a, b = mean(x), mean(y)
        if paired:
            noise = var([p - q for p, q in zip(x, y)]) / len(x)
        else:
            noise = var(x) / len(x) + var(y) / len(y)
        top += (a - b) ** 2 - noise
        m = (a + b) / 2
        bot += m * (1 - m)
    return top / (2 * bot) if bot > 1e-15 else 0.0


def interval(x):
    m, n = mean(x), len(x)
    h = T975[n - 1] * math.sqrt(var(x) / n)
    return [m, m - h, m + h]


def main_label(o, t):
    r = lambda z: round(z, 9)
    if r(o[0]) >= 0.70 and r(o[1]) > 0.50 and r(t[0]) <= 0.15:
        return "YES"
    if r(o[2]) < 0.70 or r(t[1]) > 0.15:
        return "NO"
    return "CAN'T TELL"


def core(answers, v80, brands, spellings, top3=None, ours_keys=None, main_count=(48, 24, 24), v80_models=None):
    cats = sorted(brands)
    tabs = {c: table(spellings[c]) for c in cats}
    models = sorted({r[3] for r in answers})
    got = {(c, s, p, m): read(t, tabs[c]) for c, s, p, m, t in answers if t is not None and t.strip() and c in tabs}
    old = {(c, s, p, m): read(t, tabs[c]) for c, s, p, m, t in v80 if t is not None and t.strip() and c in tabs}
    asked = {}
    for c, s, p, m, t in answers:
        asked.setdefault((c, s), set()).add(p)
    asked80 = {}
    for c, s, p, m, t in v80:
        asked80.setdefault((c, s), set()).add(p)

    def rows(src, c, s, places, bs, ms):
        out = {}
        for p in sorted(places):
            if all((c, s, p, m) in src for m in ms):
                out[p] = [sum(b in src[c, s, p, m] for m in ms) / len(ms) for b in bs]
        return out

    good = []
    for c in cats:
        n = sum(main_count)
        if all(sum((c, s, p, m) in got for s in ("people", "twins", "ours") for p in asked.get((c, s), ())) >= 0.9 * n
               for m in models) and len(models) == 3:
            good.append(c)
    need = 6 if len(cats) == 8 else 5
    out = {"categories": good}
    if len(good) < need:
        return dict(out, main="CAN'T TELL", kind="CAN'T TELL", nearest="CAN'T TELL")

    def headline(ms, drop=None):
        O, M = [], []
        for c in good:
            bs = [b for b in brands[c] if b not in (drop or {}).get(c, ())]
            P = [mean(x) for x in cols(rows(got, c, "people", asked[c, "people"], bs, ms).values())]
            U = [mean(x) for x in cols(rows(got, c, "ours", asked[c, "ours"], bs, ms).values())]
            O.append(order(P, U))
            M.append(move(P, U))
        o, t = interval(O), interval(M)
        return {"order": o, "move": t, "label": main_label(o, t), "orders": O, "moves": M}

    h = headline(models)
    out.update(main=h["label"], order=h["order"], move=h["move"], orders=h["orders"], moves=h["moves"])
    out["without_model"] = {m: headline([x for x in models if x != m])["label"] for m in models}
    if top3:
        out["without_top3"] = headline(models, top3)["label"]

    kw, w, k = [], [], []
    for c in good:
        bs = brands[c]
        P = rows(got, c, "people", asked[c, "people"], bs, models)
        T = rows(got, c, "twins", asked[c, "twins"], bs, models)
        U = rows(got, c, "ours", asked[c, "ours"], bs, models)
        both = [p for p in T if p in P]
        w.append(gap([P[p] for p in both], [T[p] for p in both], True))
        k.append(gap(list(T.values()), list(U.values())))
        kw.append(k[-1] - w[-1])
    d = interval(kw)
    out.update(gap_people_twins=interval(w), gap_twins_ours=interval(k), kind_less_writer=d,
               kind="KIND" if round(d[1], 9) > 0 else "WRITER" if round(d[2], 9) < 0 else "CAN'T TELL")

    if v80 and ours_keys:
        mv, G = [], {}
        ms80 = v80_models or models
        for c in good:
            bs = brands[c]
            U = rows(got, c, "ours", asked[c, "ours"], bs, models)
            V = {}
            for s in ("grid", "claude", "openai", "google"):
                V[s] = rows(old, c, s, asked80[c, s], bs, ms80)
            again = [r for s in V for p, r in V[s].items() if p in ours_keys[c]]
            mv.append(move([mean(x) for x in cols(U.values())], [mean(x) for x in cols(again)]))
            P = list(rows(got, c, "people", asked[c, "people"], bs, models).values())
            for s in V:
                G.setdefault(s, []).append(gap(P, list(V[s].values())))
        out["day_move"] = mean(mv)
        if round(mean(mv), 9) > 0.05:
            out["nearest"] = "NOT COMPARED"
        else:
            o = sorted(G, key=lambda s: (round(mean(G[s]), 9), s))
            lead = interval([y - x for x, y in zip(G[o[0]], G[o[1]])])
            out.update(nearest=o[0] if round(lead[1], 9) > 0 else "CAN'T TELL", lead=lead,
                       set_gaps={s: mean(G[s]) for s in G})

    inside, shuffled = [], []
    f = 0.559 * (1 / 48 + 1 / 24) + 2 * 0.149
    ok = lambda a, b: abs(a - b) <= 1.96 * math.sqrt(max(0, (a + b) / 2 * (1 - (a + b) / 2)) * f) + 1e-12
    for c in good:
        P = [mean(x) for x in cols(rows(got, c, "people", asked[c, "people"], brands[c], models).values())]
        U = [mean(x) for x in cols(rows(got, c, "ours", asked[c, "ours"], brands[c], models).values())]
        inside.append(mean([ok(a, b) for a, b in zip(P, U)]))
        shuffled.append(mean([ok(a, b) for a in P for b in U]))
    out["inside_margin"], out["inside_margin_shuffled_expected"] = mean(inside), mean(shuffled)
    return out


if __name__ == "__main__":
    print("the reader of the study's files is added after this version is frozen")

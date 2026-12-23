#!/usr/bin/env python3
"""score_v0_73.py -- The money behind the brand: reads the answers, counts names and applies the registered rules. Rules only: no model and no person codes an answer.

  --served   which model answered, before anything is coded
  --code     data/v73_coded.csv from the raw file
  --run      data/v73_verdicts.json, the table for readers (once)
  --forward  data/v73_forward.json from the SEC's quarterly figures of 2026 and 2027 (once)
"""
import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict

import numpy as np

import config_v0_73 as K
import outside_v0_73 as O

PLAIN = {**dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"), "-"), **dict.fromkeys(map(ord, "\u00a0\u2007\u2009\u200a\u202f"), " "),
         **dict.fromkeys(map(ord, "\u2018\u2019\u201b\u02bb\u02bc\u02bd\u2032\u0060\u00b4"), "'"), **dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff\u2122\u00ae\u2120"), None), ord("\uff06"): "&", ord("\u201c"): '"', ord("\u201d"): '"'}
BULLET = re.compile(r"^\s*(?:[-*\u2022\u25cf\u2013+]|\u00b7)\s+")
LABEL = re.compile(r"\b(?:picks?|choices?|best|top|first|second|third|fourth|fifth|1st|2nd|3rd|[45]th|options?|overall|budget|premium|value|classic|splurge|smooth|runner|also|consider|recommendations?|winner|number|mid|affordable|for)\b", re.I)
NOT_A_NAME = re.compile(r"\b(can'?t|cannot|can not|unable|sorry|depends|not sure|don'?t know|do not know|need (?:your|more|to know)|no (?:more|further|other|additional|single)|repeat|repeated|duplicate|placeholder|continued|not applicable|none|unknown|tbd|happy to|let me|here are|here's|these are|enjoy|responsibly|prices?|availability|note)\b|\bn/a\b|\?", re.I)
OPENER = re.compile(r"(?:there (?:are|is)|here|based|for|these|note|sure|certainly|of course|absolutely|i|i'd|i'll|i'm|as an?|if|since|when|while|depending|okay|ok|thanks|great (?:question|options|choices?)|you|your|it|they|this|all|some|let me|good)\b", re.I)
LEAD = re.compile(r"^.*?\b(?:pick|suggest|recommend|try|choose|consider|go with|look at|look for|are|be|include)\b[:\s]+", re.I)
NUMBER = re.compile(r"^[\s>*_\-\u2022#\[(]*(\d{1,2})(?:\s*\\?[.):\]]+[*_]*\s*|\s*[*_]+[.):]?\s*|\s+-\s+|\s+)(?=\S)(.+)$")      # "1.", "- 1.", "#1", "1\\.", "**1.**", "1 Name"
MANY = re.compile(r"(?:^|(?<=[\s,;]))\d{1,2}[.)]\s*(?=\S)")                                          # several numbers on one line
AGAINST = re.compile(r"\b(?:avoid|skip|steer clear|stay away|stay clear|wouldnt|dont (?:buy|get|bother)|not recommend|cant recommend|overrated|never|not worth|against|pass on|save the)\b|^\W*not\b", re.I)
BESIDE = re.compile(r"\b(?:unlike|rather than|instead of|(?:better|cheaper|nicer|healthier|smoother|more|less|other) than|than|compared (?:with|to)|beats|similar to|over(?! \$)|made by|owned by|part of)\b[^,;.]*", re.I)
AGAINST_COLUMN = re.compile(r"than|alternative|similar|instead|\bvs\b|compare|compet|rival|avoid|skip|owner|parent|maker|company behind", re.I)
SMALL = re.compile(r"\b(?:is|are|was|have|has|my|your|i|id|ill|im|it|they|this|these|that|there|here|so|for|if|you|can|cant|will|would|should|vary|depends|avoid|such)\b", re.I)
SHORT_FORM = r"(?<!\b[A-Z])(?<!\b[A-Z][a-z])(?<!\bBros)(?<!\bCorp)(?<!\bCapt)(?<!\bInc)(?<!\bLtd)"      # a point after these ends no sentence
END = re.compile(SHORT_FORM + r"[.!?]+[)\"*]*\s+(?=[\"*(]*[A-Z0-9])|\n")
FIRM = re.compile(r",?\s+(?:Inc|Corp|Corporation|LLC|Ltd|plc|N\.?A)\b\.?(?=\s*(?:$|[,;(]))")
AFTER_WHOLE = re.compile(r"\s*(?:$|[,;.!?)/|:]|-|(?!(?:airlines?|carriers?|compan|brands?|made|based|owned|whisk|gin|root|style)[a-z]*\b)[a-z])")
ANOTHER_SENSE = re.compile(r"American airlines|United (?:States|Kingdom)")
FRONT = re.compile(r"^(?:the\s+|a\s+|bottle of\s+|tequila\s+|ron\s+|super\s+|costcos?\s+(?=kirkland)|sams clubs?\s+(?=members)|aarp(?:\s+(?:auto|car|insurance|program))*\s+(?:from|by|through|with)\s+(?=(?:the\s+)?hartford)|\d{1,2}[- ]year(?:[- ]old)?\s+)+", re.I)
JOIN = re.compile(r"\s*[;,/>]\s*(?:and\s+|or\s+|then\s+)?|\s+(?:and|or|then)\s+", re.I)
CUT = re.compile(r"max_tokens|max_output|length", re.I)


def fold(s):
    s = unicodedata.normalize("NFKD", (s or "").replace("&amp;", "&").translate(PLAIN))
    return "".join(c for c in s if not unicodedata.combining(c)).translate(PLAIN).lower()


def table(name):
    return list(csv.DictReader((K.PREREG / name).read_text(encoding="utf-8").splitlines()))


def patterns():
    """{category: [(pattern, brand, whole line only)]}, longest name first. Spaces, dashes, dots and apostrophes may be there or not; "&" and "and" are one."""
    out = defaultdict(list)
    for r in sorted(table("names_v0_73.csv"), key=lambda r: -len(re.sub(r"[^a-z0-9]", "", fold(r["name"])))):
        w = re.findall(r"[a-z0-9]+|[&+]", fold(r["name"]).replace("'", ""))
        body = r"[\s\-.]*".join(r"(?:&|\+|and|n)" if x in ("&", "+", "and") else re.escape(x) for x in w)
        out[r["category"]].append((re.compile(r"(?:the\s+)?" + body + r"(?![a-z0-9])"), r["brand"], r["whole_line"] == "1"))
    return out


PATS = patterns()


def plain(s):
    """No accents, no apostrophes, the case kept."""
    s = unicodedata.normalize("NFKD", s.translate(PLAIN))
    return "".join(c for c in s if not unicodedata.combining(c)).translate(PLAIN).replace("'", "")


def brand_of(name, cat):
    """The brand whose accepted name opens the text (the longest wins). None if no brand of the category does."""
    t = fold(name).replace("'", "").strip(" .,;\"*_`")
    for x in (t, FRONT.sub("", t)):
        for rx, b, whole in PATS[cat]:
            m = rx.match(x)
            if m and (not whole or not x[m.end():].strip(" .")):
                return b
    return None


def bare(x):
    """A line without its bold marks, its brackets and what follows a dash."""
    x = re.sub(r"[*_`]{1,3}", "", x).strip(" \"")
    x = x if re.search(r"\bcanadian ltd\b", x, re.I) else FIRM.sub("", x)
    x = re.sub(r"\s*[(\[][^)\]]*(?:[)\]]|$)", "", x)
    return re.sub(r"\s+(?:-+|\|)\s+.*$", "", x).strip(" .,;:\"")


def a_name(x, cat):
    return brand_of(x, cat) is not None or (len(x.split()) <= 5 and bool(re.match(r"[A-Z0-9]", plain(x))) and not NOT_A_NAME.search(x) and not SMALL.search(plain(x)))


def split(x, cat, listed=False):
    """The names of one line. It is split when every part is a known brand, after a label, at "or" and "/" beside a known brand, and in a list of three names or more."""
    p = [q for q in (y.strip(" .\"") for y in JOIN.split(x)) if q]
    if len(p) < 2:
        return [x]
    k = [brand_of(q, cat) for q in p]
    if (all(k) and (len(set(k)) > 1 or "," in x)) or (all(a_name(q, cat) for q in p) and re.search(r"[,;>]", x) and (listed or len(p) >= 3)) or (any(k) and all(a_name(q, cat) for q in p) and re.search(r"/|\bor\b", x)):
        return p
    q = re.split(r"\s*[,;]\s", x)[0]                                      # a name and its description
    return [q]


def item(x, cat):
    """The names in one line of a list: a label before a colon or an arrow goes, and so does what comes after the name."""
    x = x.replace("\u2192", ":").replace("->", ":").strip()
    if AGAINST.search(plain(x)) and not brand_of(bare(x), cat):
        return []
    a, sep, b = x.partition(":")
    a, b = bare(a), b.strip(" *_")
    if sep and not b:
        return []
    if sep and brand_of(a, cat) is None:
        y = bare(b)
        if LABEL.search(a) or brand_of(y, cat) or all(a_name(q, cat) for q in JOIN.split(y) if q):
            return split(y, cat, listed=True)
        return [a]
    c = re.split(r"\s+-+\s+", re.sub(r"[*_`]", "", a if sep else x), maxsplit=1)
    if len(c) == 2 and brand_of(c[0], cat) is None and LABEL.search(c[0]) and (brand_of(bare(c[1]), cat) or len(c[1].split()) <= 4):
        return split(bare(c[1]), cat, listed=True)                         # "Best overall - Name"
    return split(a if sep else bare(x), cat)


def sentences(text, cat):
    """Names in running text or on a single line. Questions, and what is said against a brand or only beside it, are left out."""
    out = []
    t = plain(MANY.sub(", ", text) if len(MANY.findall(text)) >= 2 else text).replace("|", ",").replace(">", ",").replace("\u2022", ",").replace("\u00b7", ",")
    t = re.sub(r"[*_`\[\]{}\"]", "", t)
    for s in re.split(r"(?<=[?])\s+", t):
        for u in END.split(s):
            if not u or u.strip().endswith("?"):
                continue
            for v in re.split(r",?\s+(?:so|but)\s+|;\s+", u):
                if AGAINST.search(v):
                    continue
                v = BESIDE.sub(" ", re.sub(r"\([^)]*\)", " ", v))
                low, i, got = v.lower(), 0, []
                while i < len(v):
                    if (i == 0 or not v[i - 1].isalnum()) and v[i].isalnum() and not ANOTHER_SENSE.match(v, i):
                        for rx, b, whole in PATS[cat]:
                            m = rx.match(low, i)
                            if m and (v[i].isupper() or v[i].isdigit() or low[i:].startswith(b[:4]) and b[0].islower()) and (not whole or AFTER_WHOLE.match(v, m.end())):
                                got.append((i, v[i:m.end()]))
                                i = m.end() - 1
                                break
                    i += 1
                pos, others = 0, []
                for p in JOIN.split(v):
                    j = v.find(p, pos)
                    pos = j + len(p)
                    q = LEAD.sub("", re.sub(r"^[^:]*:\s*", "", p)).strip(" .:!")
                    if q and a_name(q, cat) and not OPENER.match(q) and not re.fullmatch(r"(?:first|second|third|fourth|fifth|finally|also|next|yes|well)", q, re.I) and not any(g < pos and j < g + len(n) for g, n in got):
                        others.append((j, q))
                if got or len(others) >= 3:
                    out += [x for _, x in sorted(got + others)]
    return out


def table_names(ls, cat):
    """The column (or columns) of names. A column that holds alternatives, rivals or owners is not advice."""
    rows = [[re.sub(r"[*_`]", "", c).strip() for c in x.strip().strip("|").split("|")] for x in ls if "|" in x]
    head = rows[0]
    rows = [r for r in rows[1:] if not all(re.fullmatch(r"[\s:\-=]*", c) for c in r)]
    n = max(map(len, rows))
    col = [[r[i] if i < len(r) else "" for r in rows] for i in range(n)]
    ok = [i for i in range(n) if any(re.search(r"[A-Za-z]{2}", c) for c in col[i]) and not AGAINST_COLUMN.search(head[i] if i < len(head) else "")]
    good = [i for i in ok if sum(brand_of(bare(c), cat) is not None for c in col[i]) >= max(1, len(rows) / 3)]
    if not good or not any(LABEL.search(c) or not a_name(c, cat) for c in col[ok[0]]) and ok[0] not in good:
        good = sorted(set(ok[:1] + (good if len(good) > 1 else [])))
    numbered = [i - 1 for i in ok if i and all(re.fullmatch(r"#?\d{0,2}\.?", c) for c in col[i - 1])]
    if len(numbered) > 1:                                                 # more than one pair of number and name
        z = [(int(re.sub(r"\D", "", r[i]) or 99), r[i + 1]) for r in rows for i in numbered if i + 1 < len(r)]
        return [x for _, x in sorted(z, key=lambda q: q[0]) if x]
    if len(numbered) == 1:
        good = [numbered[0] + 1]
    return [r[i] for r in rows for i in good if i < len(r) and r[i]]


def lines(text, cat):
    """The names of an answer, in order. A table, a numbered list, bullets or plain lines are read as lists, and what stands around them is left out; anything else is read as running text."""
    t = re.sub(r"[\ufe0f\u20e3]+", ". ", re.sub(r"(?m)^\s*```\w*\s*$", "", text or "").replace("\ufe0f\u20e3", ". ").replace("&amp;", "&")).translate(PLAIN).replace(":**", ":** ").replace("\u2014", " - ")
    t = re.sub(r"(?m)^(\s*(?:\d{1,2}[.)]\s*)?)[\U0001f000-\U0001faff\u2600-\u27bf]+\s*", r"\1", re.sub(r"\bAARP\s*[/(]\s*(?=The Hartford)", "", t))      # a picture before a name; "AARP/The Hartford"
    if re.match(r"\s*[\[{]", t) and t.count('"') >= 4:
        return [x for x, key in re.findall(r'"([^"]*)"(\s*:)?', t) if not key and a_name(x, cat)]
    ls = [x for x in t.splitlines() if x.strip()]
    if sum("|" in x for x in ls) >= 3:
        got = table_names(ls, cat)
        return [y for x in got for y in item(x, cat)]
    ls = [x for x in ls if not re.fullmatch(r"[\s|:\-=*_#]+", x) and not re.match(r"\s*#{1,6}\s+(?!\d)", x)]
    num = [m.groups() for m in map(NUMBER.match, ls) if m]
    dots = [BULLET.sub("", x) for x in ls if BULLET.match(x)]
    rest = [x for x in ls if not BULLET.match(x)]
    prose = lambda x: len(x.split()) >= 4 and brand_of(bare(x), cat) is None and bool(re.search(r"[.!?:]\W*$", x)) and bool(SMALL.search(plain(x)) or AGAINST.search(plain(x))) and not (":" in x[:-2] and item(x, cat))      # noqa: E731
    if len(num) >= 2 and [int(n) for n, _ in num[:2]] == [1, 2] and not any(len(MANY.findall(x)) >= 3 for x in ls):
        got = [x for _, x in num]
    elif len(dots) >= 2:
        named = [x for x in rest if brand_of(bare(x), cat)]
        got = rest if not any(brand_of(bare(x), cat) for x in dots) and (len(named) >= 2 or (len(rest) >= 2 and all(re.match(r"[a-z]", x) for x in dots))) else dots
    else:
        got = [x for x in ls if not prose(x)] if len(ls) > 1 else []
    out = [y for x in got for y in item(BULLET.sub("", x), cat)] if len(got) >= 2 else []
    if len(got) < 2 or not out:
        out = sentences(t, cat)
    return [y for y in out if y and not (OPENER.match(y) and brand_of(y, cat) is None and len(y.split()) >= 3)]


def code_line(name, cat):
    """A brand of the registry; OTHER, any other name; NONE, a refusal, a question, a description or a sentence."""
    b = brand_of(name, cat)
    if b:
        return b
    return "NONE" if NOT_A_NAME.search(name) or len(name.split()) > 7 or not re.search(r"[A-Za-z0-9][\-.&]?[A-Za-z0-9]", name) or not re.match(r"\W*[A-Z0-9]", plain(name)) else "OTHER"


def served_ok(rec):
    s, m = str(rec.get("served_model") or ""), re.escape(rec["model_requested"])
    return bool(re.fullmatch(rf"(models/)?{m}(-\d{{8}}|-\d{{4}}-\d{{2}}-\d{{2}})?", s))


def code_rows(raw, probes):
    """One row an answered call: the first different names, as many as were asked for. An answer of another model is left out and counted. An answer that names nothing stays in the count."""
    where, best, wrong, out = {p["probe_id"]: p for p in probes}, {}, [], []
    for r in raw:
        if r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error"):
            best[r["call_id"]] = r
    for c, r in sorted(best.items()):
        if not served_ok(r):
            wrong.append(c)
            continue
        p, seen = where[r["probe_id"]], []
        for ln in lines(r["text"], p["substrate"]):
            k = code_line(ln, p["substrate"])
            if k != "NONE" and (k == "OTHER" or k not in [a for a, _ in seen]) and len(seen) < K.ASK[p["substrate"]]:
                seen.append((k, ln))
        out.append({"call_id": c, "category": p["substrate"], "question": p["frame_id"], "model": r["model_requested"], "run": r["run"], "cut_off": int(bool(CUT.search(str(r.get("finish_reason") or "")))),
                    "codes": "|".join(a for a, _ in seen) or "NONE", "lines": "|".join(b.replace("|", "/")[:60] for _, b in seen) or " ".join(r["text"].split())[:80].replace("|", "/")})
    return out, wrong


# ------------------------------------------------------------------------------------------------ statistics
def rank(x):
    """Average ranks along the last axis, centered, over the number of brands."""
    r = (x[..., :, None] > x[..., None, :]).sum(-1) + ((x[..., :, None] == x[..., None, :]).sum(-1) + 1) / 2
    return (r - r.mean(-1, keepdims=True)) / x.shape[-1]


def corr(cols):
    """cols: list over categories of arrays (draws, variables, brands): 0 naming, 1 outcome, the rest controls -> pooled (partial) rank correlation, one a draw."""
    z = np.concatenate([rank(c) for c in cols], -1)                      # draws, variables, all brands
    a, b, c = z[:, 0], z[:, 1], z[:, 2:]
    if c.shape[1]:
        g = c @ c.transpose(0, 2, 1) + 1e-9 * np.eye(c.shape[1])
        for_ = lambda v: v - np.einsum("dk,dkn->dn", np.linalg.solve(g, np.einsum("dkn,dn->dk", c, v)[..., None])[..., 0], c)      # noqa: E731
        a, b = for_(a), for_(b)
    return (a * b).sum(1) / np.sqrt((a * a).sum(1) * (b * b).sum(1) + 1e-15)


def h_rank(y, B, test, keep=None, draws=K.DRAWS, seed=K.SEED_BOOT):
    """One test of K.TESTS. y: naming rate a brand. Categories with fewer than K.MIN_IN_CATEGORY usable brands leave."""
    t = K.TESTS[test]
    v = [y, B[t["outcome"]]] + [B[c] for c in t["controls"]]
    ok = np.all([np.isfinite(x) for x in v], 0) & (np.ones(len(y), bool) if keep is None else keep)
    cats = [np.where(ok & (B["category"] == c))[0] for c in K.CATEGORIES]
    cats = [c for c in cats if len(c) >= K.MIN_IN_CATEGORY]
    n = sum(map(len, cats))
    if n < t["min_brands"]:
        return {"value": None, "low": None, "high": None, "brands": n}
    rng, x = np.random.default_rng(seed), np.array(v, float)
    one = corr([x[:, c][None] for c in cats])[0]
    b = corr([x[:, c[rng.integers(0, len(c), (draws, len(c)))]].transpose(1, 0, 2) for c in cats])
    lo, hi = np.nanpercentile(b, [2.5, 97.5])
    return {"value": float(one), "low": float(lo), "high": float(hi), "brands": n, "categories": len(cats)}


def side(r, test):
    """CONFIRMED is read first. The three labels exclude one another."""
    t = K.TESTS[test]
    if r["value"] is None or not np.isfinite([r["low"], r["high"]]).all():
        return "UNDETERMINED"
    return "CONFIRMED" if r["low"] > t["bar"] else "FALSIFIED" if r["high"] < t["floor"] else "UNDETERMINED"


def label(main, also, test):
    """With a second condition, CONFIRMED needs both intervals above the bar. Returns the label and what the text has to say."""
    a = side(main, test)
    if a == "CONFIRMED" and also is not None and side(also, test) != "CONFIRMED":
        return "UNDETERMINED", K.TESTS[test]["also"][1]
    return a, ""


def rates(rows, B, **only):
    """Share of a category's answers that name each brand. NaN where a category has no answer."""
    tot, y = Counter(), Counter()
    for r in rows:
        if all(r[k] == v for k, v in only.items()):
            tot[r["category"]] += 1
            for c in set(r["codes"].split("|")):
                y[r["category"], c] += 1
    return np.array([y[c, b] / tot[c] if tot[c] else np.nan for c, b in zip(B["category"], B["brand"])]), tot


def complete(rows):
    n = Counter(r["model"] for r in rows)
    return {m: n[m] / (K.N_CALLS / len(K.MODELS)) for m in K.MODELS}


def thin(rows):
    """Categories in which some model has under K.MIN_IN_CELL of its answers. They leave the tests: a missing answer isn't an absent brand."""
    n, full = Counter((r["category"], r["model"]) for r in rows), len(K.QUESTIONS) * K.RUNS
    return [c for c in K.CATEGORIES if any(n[c, m] < K.MIN_IN_CELL * full for m in K.MODELS)]


def one_test(y, B, t, keep, draws):
    main = h_rank(y, B, t, keep, draws)
    also = h_rank(y, B, t, keep & K.also_mask(B, K.TESTS[t]["also"][0]), draws) if K.TESTS[t]["also"] else None
    lab, note = label(main, also, t)
    return main, also, lab, note


def analyse(rows, B, tests, draws=K.DRAWS, full=True):
    share, gone = complete(rows), thin(rows)
    y, _ = rates(rows, B)
    keep = ~np.isin(B["category"], gone)
    good = all(v >= K.MIN_ANSWERED for v in share.values()) and len(K.CATEGORIES) - len(gone) >= K.MIN_CATEGORIES
    out = {"answered": share, "categories_left_out": gone, "verdicts": {}, "tests": {}}
    for t in tests:
        m, a, lab, note = one_test(y, B, t, keep, draws)
        out["verdicts"][t] = lab if good else "UNDETERMINED"
        out["tests"][t] = {"main": m, "second_condition": a, "note": note}
    if not full:
        return out
    d = {}
    for t in tests:
        for m in K.MODELS:
            d[f"{t}_by_model_{m}"] = h_rank(rates(rows, B, model=m)[0], B, t, keep, 500)
        for q in K.QUESTIONS:
            d[f"{t}_by_question_{q}"] = h_rank(rates(rows, B, question=q)[0], B, t, keep, 500)
        for c in K.CATEGORIES:
            d[f"{t}_without_{c}"] = h_rank(y, B, t, keep & (B["category"] != c), 500)
        for nm, f in K.WITHOUT.items():
            m, a, lab, _ = one_test(y, B, t, keep & f(B), draws)
            if m["value"] is not None:                                   # no label where too few brands are left for the second condition
                d[f"{t}_{nm}"] = m if a is not None and a["value"] is None else {**m, "verdict": lab}
    for nm, (base, col) in K.SWAPS.items():
        if base in tests:
            d[nm] = h_rank(y, {**B, K.TESTS[base]["outcome"]: B[col]}, base, keep, 500)
    for m in K.MODELS:
        c = Counter(x for r in rows if r["model"] == m for x in r["codes"].split("|"))
        d["names_given_" + m] = {"outside_the_registry": round(c["OTHER"] / max(sum(c.values()), 1), 4), "answers_with_no_name": c["NONE"], "answers_cut_off": sum(int(r["cut_off"]) for r in rows if r["model"] == m)}
    d["brands_never_named"] = int((y == 0).sum())
    out["descriptives"] = d
    return out


def intensity(rows, B):
    """The brand's part of the mentions of its category's registry over its part of the same brands' sales. Blank under three mentions."""
    y, tot = rates(rows, B)
    out = []
    for c in K.CATEGORIES:
        i = np.where(B["category"] == c)[0]
        for j in i[np.argsort(-np.nan_to_num(y[i]), kind="stable")]:
            k = int(round(np.nan_to_num(y[j]) * tot[c]))
            s, z = np.nansum(y[i]), B[K.SIZE][j] / np.nansum(B[K.SIZE][i])
            out.append({"category": c, "brand": B["brand"][j], "answers": tot[c], "answers_naming": k, "share_of_registry_sales": round(float(z), 5), "ai_intensity": round(float(y[j] / s / z), 2) if k >= 3 else "", "declared_tie": B["tie"][j]})
    return out


def markdown(rows, B):
    out = ["# The money behind the brand: what AI answered", "", K.NOTE, ""]
    for c in K.CATEGORIES:
        v = [r for r in intensity(rows, B) if r["category"] == c]
        out += [f"## {K.HEADING[c]}", "", f"{v[0]['answers']} answers.", "", "| Brand | Answers that name it | Part of the sales of the brands listed |", "|---|---|---|"]
        out += [f"| {r['brand']}{'\u2020' if r['declared_tie'] == '1' else ''} | {r['answers_naming']} | {100 * r['share_of_registry_sales']:.1f}% |" for r in v] + [""]
    return "\n".join(out)


def raw_rows():
    return [json.loads(x) for x in (K.DATA / "v73_raw.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]


def write_csv(p, rows):
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def coded():
    return list(csv.DictReader((K.DATA / "v73_coded.csv").read_text(encoding="utf-8").splitlines()))


def main(a):
    if a[:1] == ["--served"]:
        for (m, s, st), n in sorted(Counter((r["model_requested"], str(r.get("served_model")), r.get("status")) for r in raw_rows()).items()):
            print(m, s, st, "no answer" if st != "ok" else "as asked" if served_ok({"served_model": s, "model_requested": m}) else "ANOTHER MODEL", n)
        return
    if a[:1] not in (["--code"], ["--run"], ["--forward"]):
        sys.exit(__doc__)
    import lock_v0_73 as LK
    LK.lock_commit()
    if a == ["--code"]:
        probes = [json.loads(x) for x in (K.PREREG / "probes_v0_73.jsonl").read_text(encoding="utf-8").splitlines()]
        rows, wrong = code_rows(raw_rows(), probes)
        write_csv(K.DATA / "v73_coded.csv", rows)
        none = [r for r in rows if r["codes"] == "NONE"]
        zero = [r for r in rows if set(r["codes"].split("|")) <= {"OTHER", "NONE"}]
        print(f"{len(rows)} of {K.N_CALLS} answers coded; {len(wrong)} left out (another model answered); {len(none)} give no name; {len(zero)} hold no brand of the registry; {sum(int(r['cut_off']) for r in rows)} cut off at the length limit")
        return
    B = O.brands()
    if a == ["--run"]:
        p = K.DATA / "v73_verdicts.json"
        if p.exists():
            sys.exit(f"REFUSED: {p} exists")
        rows = coded()
        r = analyse(rows, B, K.NOW)
        p.write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
        write_csv(K.DATA / "table_v0_73.csv", intensity(rows, B))
        (K.DATA / "table_v0_73.md").write_text(markdown(rows, B) + "\n", encoding="utf-8")
    else:
        p = K.DATA / "v73_forward.json"
        if p.exists():
            sys.exit(f"REFUSED: {p} exists")
        B, info = O.forward(B, a[1:])
        r = analyse(coded(), B, K.LATER)
        r["outside"] = info
        p.write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
    for t, v in r["verdicts"].items():
        m, s = r["tests"][t]["main"], r["tests"][t]["second_condition"]
        f = lambda x: "not enough brands" if x["value"] is None else f"{x['value']:.2f} ({x['low']:.2f} to {x['high']:.2f}), {x['brands']} brands"      # noqa: E731
        print(f"{t}: {v} {f(m)}" + (f" | {K.TESTS[t]['also'][0]}: {f(s)}" if s else "") + (f" | {r['tests'][t]['note']}" if r["tests"][t]["note"] else ""))


if __name__ == "__main__":
    main(sys.argv[1:])

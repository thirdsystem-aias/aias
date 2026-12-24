#!/usr/bin/env python3
"""reader_v0_79.py -- reads the names in an answer. Rules only: no model and no person codes an answer. It is v0.73's reader (tag
v0.73-prereg-r1, score_v0_73.py) with this study's names and the changes listed in DEVIATIONS.md, Entry 0, Part D."""
import csv
import re
import unicodedata
from collections import defaultdict

import config_v0_79 as K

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
DOTS = re.compile(r"(?<=\w)[\u00b7\u2022\u2219\u22c5](?=\w)")
CUT = re.compile(r"max_tokens|max_output|length", re.I)


def fold(s):
    s = DOTS.sub(".", (s or "").replace("&amp;", "&"))                    # "M\u00b7A\u00b7C" is "M.A.C"
    s = unicodedata.normalize("NFKD", s.translate(PLAIN))
    return "".join(c for c in s if not unicodedata.combining(c)).translate(PLAIN).lower()


def table(name):
    return list(csv.DictReader((K.PREREG / name).read_text(encoding="utf-8").splitlines()))


def patterns():
    """{category: [(pattern, brand, whole line only)]}, longest name first. Spaces, dashes, dots and apostrophes may be there or not; "&" and "and" are one."""
    out = defaultdict(list)
    for r in sorted(table("names_v0_79.csv"), key=lambda r: -len(re.sub(r"[^a-z0-9]", "", fold(r["name"])))):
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
    text = DOTS.sub(".", text)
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
                            k = i + 4 if low.startswith("the ", i) else i         # "The principal choice" names nobody
                            if m and (v[k:k + 1].isupper() or v[k:k + 1].isdigit() or low[i:].startswith(b[:4]) and b[0].islower()) and (not whole or AFTER_WHOLE.match(v, m.end())):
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
    text = re.sub(r"\b5\s?/\s?3(?:rd)?\b", "Fifth Third", text or "")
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

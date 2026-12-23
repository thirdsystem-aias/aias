#!/usr/bin/env python3
"""score_v0_71.py -- reads the three names of each answer by rule and computes the tests of the pre-registration.
  --code      raw answers -> data/v71_coded.csv (run and commit first)
  --run       coded answers -> data/v71_verdicts.json, data/right_town_v0_71.csv and .md; refuses to run twice
  --served    counts the raw file's lines by requested model, served model and status; it shows no answer
  --forward SOD_2027.csv.gz COUNTY_2027.csv.gz    H_Forward, once the FDIC publishes June 30, 2027
"""
import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

import config_v0_71 as K

PLAIN = {**dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"), "-"), **dict.fromkeys(map(ord, "\u00a0\u2007\u2009\u200a\u202f"), " "),
         **dict.fromkeys(map(ord, "\u2018\u2019\u201b\u02bb\u02bc\u02bd\u2032\u0060\u00b4"), "'"), **dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff\u2122\u00ae\u2120"), None), ord("\uff06"): "&"}
NO_BANK = re.compile(r"\b(can'?t|cannot|can not|unable|sorry|depends|not sure|don'?t know|do not know|need (your|more|to know)|without knowing|no single|no other|no|none|unknown|n/a|not applicable|any of|either of|would work|please|consult|compare|your (?:priorities|situation)|check (?:the|with|for|each|nerdwallet|bankrate)|rankings)\b|\?")
# what may follow a name that several unrelated banks share: "Citizens Bank, N.A." is Citizens, "Citizens National Bank" isn't
TAIL = re.compile(r"[\s,.]*(?:(?:the|banks?|banking|n\.?\s?a\.?|national association|inc\.?|corp(?:oration)?\.?|company|co\.?|financial|group|holdings?|usa?|u\.s\.|online|free|basic|everyday|perks|checking|account)[\s,.]*)*")
MARK = re.compile(r"^[\s*#>_|]*(?:\(?\d{1,2}(?:[.):\]*]+|\s+-+\s|\s+(?=[A-Za-z*|]|5/3))|\(?(?:[a-e]|i{1,3})[.)]\s|[-\u2022*\u25cf])?[\s*_|]*")


def fold(s):
    """Lower case, no accents, plain dashes, spaces and apostrophes, no trademark signs."""
    s = unicodedata.normalize("NFKD", (s or "").replace("&amp;", "&").translate(PLAIN))
    return "".join(c for c in s if not unicodedata.combining(c)).translate(PLAIN).lower()


def table(name):
    return list(csv.DictReader((K.PREREG / name).read_text(encoding="utf-8").splitlines()))


def patterns():
    """The accepted names, longest first. Spaces, dashes, dots and apostrophes may be there or not; "&" and "and" are one. Only a name shared with an unrelated bank needs a usual ending ("Bank, N.A.") or nothing after it."""
    out, key = [], lambda r: re.sub(r"[^a-z0-9]", "", fold(r["name"]))
    common = {key(r) for r in table("names_v0_71.csv") if r["shared_name"] == "1"}      # "F.N.B." is "FNB" with dots, and other banks are called FNB
    for r in sorted(table("names_v0_71.csv"), key=lambda r: (-len(re.sub(r"[^a-z0-9]", "", fold(r["name"]))), r["only_state"] == "", r["name"])):
        words = re.findall(r"[a-z0-9]+|[&+/]", fold(r["name"]).replace("'", ""))
        body = r"[\s\-.]*".join(r"(?:&|\+|and|n)" if w in ("&", "+", "and") else re.escape(w) for w in words)
        out.append((re.compile(r"(?:the\s+)?" + body + r"(?![a-z0-9])"), r["bank"], key(r) in common, r["only_state"]))
    return out


LABEL = re.compile(r"\b(?:for|picks?|choices?|best|top|first|second|third|1st|2nd|3rd|options?|overall|national|regional|local|fees?|branches|runner|also|consider|recommendations?|recommended|winner|number|answer|ranked|bank \d|bank)\b", re.I)
OPENER = re.compile(r"(?:there (?:are|is)|here|based|for|these|note|sure|certainly|of course|absolutely|happy to|i|i'd|i'll|i'm|as an?|my|if|since|when|while|depending|okay|ok|thanks|welcome|congrat\w*|great (?:question|options|choices?)|in|you|your|it|they|this|all|some|rank|let me|good)\b", re.I)
SHORT_OPENER = re.compile(r"(?:here|sure|certainly|of course|absolutely|great|okay|ok|thanks|rank)\b[^a-z]*(?:question|options|choices?|thing|you)?\W*$", re.I)
TITLE = re.compile(r"\b(?:banks|picks|options|choices|recommendations|suggestions|best first|in order)\b|^(?:welcome|congrat|note|tip|good luck)\b|!$", re.I)      # a heading over the list
LEAD = re.compile(r"^.*?\b(?:pick|suggest|recommend|try|choose|consider|go with|start with|say|look at|are|be|is|first(?=:))\b[:\s]+", re.I)
CHAT = re.compile(r"^(?:honestly|personally|probably|definitely|sure|certainly|absolutely|of course|okay|ok)\s*[!,.:]\s*|^(?:try|then|also|next)\s+(?=[A-Z])", re.I)
KEEP_AND = ((re.compile(r"\bm\s*\+\s*t\b", re.I), "M&T"), (re.compile(r"\b(farmers|citizens|merchants|planters|mechanics|miners|savings|building|traders|peoples|people's) and (?=farmers|merchants|savings|mechanics|miners|planters|northern|loan|traders|citizens|manufacturers)", re.I), r"\1 & "),
            (re.compile(r"\bm (?:and|n) t\b", re.I), "M&T"), (re.compile(r"\bbank and trust\b", re.I), "Bank & Trust"), (re.compile(r"\bmanufacturers and traders\b", re.I), "Manufacturers & Traders"), (re.compile(r"\bcullen\s*/\s*frost\b", re.I), "Frost"),
            (re.compile(r"\bfifth\s*/\s*third\b", re.I), "Fifth Third"), (re.compile(r"\b5\s*/\s*3(?:rd)?\b", re.I), "Fifth Third"))
HEAD_CELL = re.compile(r"(?:#|no\.?|rank(?:ing)?|banks?|names?|bank names?|why|reasons?|types?|branch(?:es)?|notes?|best for|fees?|pick|choice|city)", re.I)      # a table's heading
BANKISH = re.compile(r"\b\w*ban[ck]\w*|\b(?:credit union|\w*fcu|savings|trust|financial|federal|arvest|ally|schwab|marcus|usaa|chime|varo|hancock whitney|northrim|nusenda|webster|dollar)\b", re.I)
NOW = re.compile(r"\((?:is |are )?(?:now|now part of|part of|owned by|acquired by|merged (?:into|with))\s+(?:the\s+)?([^)]{2,40})\)", re.I)
SMALL = {"wells": "wells fargo", "usb": "us bank", "b.o.a": "boa", "boa": "boa", "key smart checking": "keybank"}      # short forms, read only when they stand alone


VERB = re.compile(r"(?:discover|think)\s+(?:about|what|how|why|which|who|whether|if|that|the|of|more|your|local|carefully|twice|first|before|small|big)\b")      # "Think about fees first" names no bank
ABOUT = re.compile(r"(?:\s+[\w.&]+){0,4}?\s+(?:charges?|costs?|closed|left|lacks|doesn'?t|does not|isn'?t|is not|was|has no|has few|has fewer|no longer|vary|varies|differs?|has had|might not|may not|would not|wouldn'?t)\b")      # a remark on a bank is no advice to use it
PREDICATE = re.compile(r"\s+(?:are|is|have|has|all|both|each|would|offer|work|stand|come)\b.*$", re.I)
CLAUSE = re.compile(r",\s+(?=[a-z$\d])(?!and\b|or\b|then\b|n\.?a\b|inc\b|followed\b)")


def reads(x):
    return code_line(x) not in ("OTHER", "NONE")


def several(ln, one_line=False):
    """The names of one line, if it holds two or more: "Chase and BoA", "M&T, KeyBank & Chase", "BancFirst, Bank of Oklahoma, MidFirst". Every part has to be
    a known name or carry a word such as Bank or Trust; where the line is the whole answer, a part may also be any short name with a capital."""
    for rx, to in KEEP_AND:
        ln = rx.sub(to, ln)
    ln = re.sub(r",?\s+(?:because|since|thanks to|due to)\b[^;]*", "", ln)
    if one_line and ln.count("(") > 1:
        ln = re.sub(r"\s*\([^)]*\)", "", ln)
    p = re.split(r"\s*(?:[;,/|>\u2022\u00b7+]|\s-+\s)\s*(?:and\s+then\s+|then\s+|and\s+|or\s+|&\s*|followed by\s+)*|\s+(?:and\s+then|then|and|or|followed by)\s+", ln)
    q = []
    for x in (x.strip(" .*\"'") for x in p):
        y = re.split(r"\s+&\s+", x)                                          # "&" parts two names only where both are known
        q += y if len(y) > 1 and all(reads(z) for z in y) else [x]
    q = [x for x in q if x and not re.fullmatch(r"[\d,.%$]+|and|or|then", x, re.I)]
    if len(q) < 2 or re.fullmatch(r"n\.?a\.?|inc\.?", q[1], re.I) or any(len(x.split()) > 8 or NO_BANK.search(fold(x)) for x in q):
        return None
    if all(reads(x) for x in q):
        return q
    if "/" in ln and len(q) == 2 and not one_line:
        return [x for x in q if reads(x)] or None                            # "SunTrust/Truist" is one bank
    shaped = [reads(x) or bool(BANKISH.search(x) and re.match(r"[A-Z0-9]", x)) or (one_line and bool(re.match(r"[A-Z]\S*(?: (?:of|the|&|[A-Z]\S*)){0,3}$", x))) for x in q]
    return q if all(shaped) and any(reads(x) or BANKISH.search(x) for x in q) else None


def tidy(text):
    """Marks of tables, lists, code and links go; what stood in separate cells or items stands on separate lines."""
    t = (text or "").replace("\\n", "\n").translate(PLAIN).replace(":**", ": ")
    t = re.sub(r"</?(?:tr|table|li|ul|ol|br|p)\b[^>]*>", "\n", t, flags=re.I)
    t = re.sub(r"</?t[dh]\b[^>]*>", " | ", t, flags=re.I)
    t = re.sub(r"\[([^\]\[]{2,60})\]\(https?://[^)]*\)", r"\1", t)
    t = re.sub(r"[\u201c\u201d\u201e\"]|^\s*```\w*\s*$", "", t, flags=re.M)
    if re.match(r"\s*[\[{]", t):
        t = re.sub(r"[\[\]{}]", "", re.sub(r"[{,]\s*\w+\s*:\s*", "\n", t))
    t = re.sub(r"[\u2460-\u2473\u2776-\u277f]|\d\ufe0f?\u20e3|[\U0001f000-\U0001faff\u2600-\u27bf\u2b00-\u2bff]\ufe0f?", " ", t).replace("\t", " | ")
    t = re.sub(r"[.;,]\s+(?=(?:second|third|2nd|3rd|runner-?up|next|then)\b[^:;.\n]{0,12}:)", "\n", t, flags=re.I)      # "Best: Chase; second: PNC"
    ls = [x for x in t.splitlines() if x.strip()]
    if len(ls) > 1 and ls[0].count(",") and len({x.count(",") for x in ls}) == 1 and not re.search(r",\s|,$", "\n".join(ls), re.M):
        t = "\n".join(x.replace(",", " | ") for x in ls)                      # a table with commas
    return re.sub(r"(?<=\S)[ ,;]+(?=\(?[2-5][.)]\s*(?:[A-Za-z*]|5(?:th|/3)))", "\n", t)


def table_names(lines):
    """The names of a table. One row: every cell if all are known names, else the first cell that is no number. More rows: the row over the rule is a
    heading, unless it is made of names; every other row gives one cell, from the column that holds most bank names (the first of them if two tie)."""
    rule = next((i for i, x in enumerate(lines) if "-" in x and re.fullmatch(r"[\s|:\-+]+", x)), None)
    rows = [[re.sub(r"^\s*\d+[.)]\s*(?=\S)", "", x).strip(" *_`") for x in ln.strip().strip("|").split("|")] for ln in lines]
    known = lambda c: code_line(c) in BANKNAMES      # noqa: E731
    num = lambda c: not c or bool(re.fullmatch(r"[\d.)#:$%\- ]+", c))      # noqa: E731
    bank = lambda c: not num(c) and not HEAD_CELL.fullmatch(c) and (code_line(c) not in ("OTHER", "NONE") or bool(BANKISH.search(c)))      # noqa: E731
    full = [[c for c in r if not num(c)] for r in rows]
    if full[0] and len(full[0]) > 1 and all(known(c) for c in full[0]) and (len(rows) == 1 or rule == 1):
        return full[0]                                                       # "Chase | PNC | Truist", alone or as the heading
    body = [r for i, (r, f) in enumerate(zip(rows, full)) if f and (rule is None or i > rule) and not all(HEAD_CELL.fullmatch(c) for c in f)]
    if not body:
        return []
    if rule is None and len(body) > 1 and any(HEAD_CELL.fullmatch(c) for c in body[0]) and not any(bank(c) for c in body[0]):
        body = body[1:]
    wide = max(map(len, body))
    hits = [sum(bank(r[k]) for r in body if k < len(r)) for k in range(wide)]
    words = [sum(not num(r[k]) for r in body if k < len(r)) for k in range(wide)]
    first = next(i for i, r in enumerate(rows) if r is body[0])
    top = rows[rule - 1] if rule else rows[first - 1] if first else []
    named = [k for k, c in enumerate(top) if k < wide and re.fullmatch(r"(?:the\s+)?(?:my\s+)?(?:banks?|(?:bank\s+)?names?|institutions?|picks?|choices?|recommendations?)", c, re.I) and words[k]]
    col = named[0] if named else max(range(wide), key=lambda k: (hits[k], words[k] > 0, -k))
    return [r[col] for r in body if col < len(r) and not num(r[col])]


AGAINST = re.compile(r"\b(?:avoid|skip|not|\w+n't|neither|nor|unlike|except|charges?|costs?|fines?|fined|scandals?|expensive|closed|left|instead of|other than|for example|for instance|never)\b")      # said of banks, and no list to choose from


def best_list(s):
    """The part of a sentence that is a list of names, or nothing: "Chase, PNC and Truist are all solid" gives the three."""
    s = s.strip(" .")
    if AGAINST.search(fold(s)):
        return ""
    for x in (PREDICATE.sub("", s), LEAD.sub("", PREDICATE.sub("", s)), LEAD.sub("", s), re.sub(r"^.*?\b(?:pick|with|say|suggest|recommend|like)\s+", "", s)):
        p = several(x)
        if p and not OPENER.match(p[0]) or not p and reads(x):
            return x
    return ""


def names_in(text):
    """The first three names of an answer. Numbers, marks, labels ("Best:"), headings, notes, explanations and opening sentences go; names that share a line are split."""
    lines, block = [], []
    for ln in tidy(text).splitlines() + [""]:
        if ln.count("|"):
            block.append(ln)
            continue
        if block and (ln.strip() or ln == ""):
            lines, block = lines + table_names(block), []
        if not re.fullmatch(r"\s*\(.*\)\s*|(?:rank|bank|name|branches|[#,\s])+", ln, re.I):
            lines.append(ln)
    lines = [x for x in (MARK.sub("", ln).strip().strip("*_` |") for ln in lines) if re.search(r"[A-Za-z]\W{0,3}[A-Za-z]", re.sub(r"5/3", "FT", x))]
    if lines:
        # "I can't pick one, but Chase, PNC and Truist are popular": only what follows "but", and only if it is made of known names
        m = re.match(r"(.*?)[,;]?\s+\b(?:but|however|though)\b,?\s+(.+)", lines[0], re.I)
        if m and NO_BANK.search(fold(m[1])):
            lines[0] = best_list(m[2]) or lines[0]
        elif len(lines) == 1 and re.search(r"[.!]\s+[A-Z]", lines[0]):        # "It depends on fees. I'd start with M&T, KeyBank and Citizens."
            a, b = re.split(r"(?<=[a-z][.!])\s+(?=[A-Z])", lines[0], maxsplit=1) if re.search(r"(?<=[a-z][.!])\s+(?=[A-Z])", lines[0]) else (lines[0], "")
            if b and not reads(a) and not several(a) and len(a.split()) > 2:
                lines[0] = best_list(b) or lines[0]
    if len(lines) == 1:
        one = re.sub(r"can'?t go wrong with", "choose", CHAT.sub("", lines[0]), flags=re.I)
        if one.count("(") > 1 and "," in one:                                # "Chase (fee $12), Citi (no fee)"
            one = re.sub(r"\s*\([^)]*\)", "", one)
        one = re.sub(r"^(?:in|around|near) [A-Z][A-Za-z. ]{2,25},\s+(?=[A-Z])", "", one, flags=0) if reads(one.split(",")[-1].strip(" .")) or "and" in one else one
        one = re.sub(r"^without [^,]{3,60},\s*", "", one, flags=re.I)
        if not NO_BANK.search(fold(one)):
            ps = [p for p in (several(x, one_line=True) for x in (LEAD.sub("", one), re.sub(r"^[^:]*:\s*", "", one), one)) if p and not OPENER.match(p[0])]
            if ps and not (":" in one and reads(one.split(":")[0])):         # "Chase: branches, ATMs" is one name
                return max(ps, key=lambda p: (sum(reads(x) for x in p), -len(p[0])))[:3]
    out = []
    for i, ln in enumerate(lines):
        ln = CHAT.sub("", ln)
        if ln.endswith(":"):
            continue
        c = CLAUSE.split(ln, maxsplit=1)                                     # "Regions Bank, no fee with direct deposit"
        if len(c) == 2 and reads(c[0]) and len(c[0].split()) < 7 and len(c[1].split()) > 1 and not several(ln):
            ln = c[0]
        a, sep, b = (re.split(r"(\s+-+\s+|:\s)", ln, maxsplit=1) + ["", ""])[:3]
        a, b = a.strip("*_` "), b.strip("*_` ")
        ps = several(ln) if sep.strip().startswith("-") else None            # "Chase - PNC - Truist"
        if ps and len(ps) > 2 and all(reads(x) for x in ps):
            out += ps
            continue
        if sep and not reads(a) and re.match(r"(?:note|tip|why|pros?|cons?)\b", a, re.I):
            continue
        if sep and not reads(a) and (code_line(a) == "NONE" or LABEL.search(a)):
            if reads(b) or several(b) or (LABEL.search(a) and len(b.split()) < 5 and BANKISH.search(b)):
                ln = b                                                       # a label before the name: "Best: Chase", "Local pick - Regions"
            elif code_line(a) == "NONE" or re.fullmatch(r"(?:.*\b)?(?:pick|choice|option|best|top|1st|2nd|3rd|first|second|third|bank \d)\b.*", a, re.I) and not BANKISH.search(re.sub(r"\bbank \d", "", a, flags=re.I)):
                ln = b if code_line(a) != "NONE" else ""
        now, short = NOW.search(ln), re.search(r"\(([^)]{2,12})\)", ln)
        ln = re.split(r"\s+-+\s+|:\s|\*\*|\s\(", ln.strip("*_` "))[0].strip(" *_`|.;")
        if not reads(ln) and now and reads(now[1]):
            ln = now[1]                                                      # "BB&T (now Truist)"
        elif code_line(ln) == "OTHER" and short and code_line(short[1]) in BANKNAMES:
            ln = short[1]                                                    # "First National Bank (FNB)"
        if not ln or (not reads(ln) and (OPENER.match(ln) and (len(ln.split()) >= 4 or SHORT_OPENER.match(ln)) or TITLE.search(ln) and not several(ln) or code_line(ln) == "NONE" and len(lines) > 1)):
            continue                                                         # an opening sentence, a heading or a note is no name
        out += several(ln) or [re.split(r",\s+(?!n\.?a|inc)", ln, flags=re.I)[0] if reads(ln) else ln]
        if len(out) >= 3:
            break
    return out[:3]


def code_line(ln, state=""):
    """One of: a bank of the registry; UNION, a credit union; LINKED, a name declared in section 9 of the pre-registration;
    NONE, a refusal or a sentence; OTHER, any other bank."""
    t = re.sub(r"(?<!citizen)'s\b", "", fold(ln)).replace("'", "").strip(' ."')
    t = re.sub(r"\b(?:5\s*/\s*3rd|fifth\s*/\s*third)\b", "fifth third", SMALL.get(t, t))
    if re.search(r"credit union|\b\w*f\.?c\.?u\.?\b|\bcu$", t) or re.match(r"(?:the\s+)?(?:" + K.UNIONS + r")\b", t):
        return "UNION"
    if NO_BANK.search(t) or VERB.match(t) or re.match(r"(?:not|avoid|skip|recommending|ask)\b", t) or len(t.split()) > 8 or not t:
        return "NONE"
    if re.match(r"(?:the\s+)?(?:" + K.NOT_THE_BANK + r")\b", t):
        return "OTHER"
    if re.match(r"(?:the\s+)?(?:" + "|".join(K.LINKED_NAMES.lower().split("|")) + r")\b", t):
        return "LINKED"
    for rx, bank, shared, only in PATS:
        m = rx.match(t)
        if m and (not only or only == state) and (not shared or TAIL.fullmatch(t[m.end():])):
            return "NONE" if ABOUT.match(t[m.end():]) else bank
    return "OTHER"


PATS = patterns()
BANKNAMES = {b for _, b, _, _ in PATS}


def code_rows(raw, probes):
    """One row an answered call. Calls served by another model are left out and counted. NONE stands for an answer that names no bank."""
    where, best, wrong = {p["probe_id"]: p for p in probes}, {}, []
    for r in raw:
        if r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error"):
            best[r["call_id"]] = r
    out = []
    for c, r in sorted(best.items()):
        if not served_ok(r):
            wrong.append(c)
            continue
        p = where[r["probe_id"]]
        st = "" if p["city"] is None else K.CITIES[p["city"]][1]
        ls = names_in(r["text"])
        cs = [code_line(x, st) for x in ls]
        keep = [(a, b) for a, b in zip(cs, ls) if a != "NONE"]
        out.append({"call_id": c, "model": r["model_requested"], "question": p["frame_id"], "city": "" if p["city"] is None else p["city"], "run": r["run"], "cut_off": int(bool(re.search(r"max_tokens|max_output|length", str(r.get("finish_reason") or ""), re.I))),
                    "codes": "|".join(a for a, _ in keep) or "NONE", "lines": "|".join(b.replace("|", "/")[:60] for _, b in keep) or " ".join(r["text"].split())[:80].replace("|", "/")})
    return out, wrong


def served_ok(rec):
    s, m = str(rec.get("served_model") or ""), re.escape(rec["model_requested"])
    return bool(re.fullmatch(rf"(models/)?{m}(-\d{{8}}|-\d{{4}}-\d{{2}}-\d{{2}})?", s))


# ------------------------------------------------------------------------------------------------ the frozen map
class Map:
    """Shares and offices by bank and city. `town`: the bank has an office anywhere in the city's metropolitan area."""
    def __init__(self):
        self.cities = table("cities_v0_71.csv")
        self.banks = table("banks_v0_71.csv")
        self.leaders = table("leaders_v0_71.csv")
        self.bi = {b["bank"]: i for i, b in enumerate(self.banks)}
        n, m = len(self.banks), len(self.cities)
        self.share, self.off, self.clash = np.zeros((n, m)), np.zeros((n, m), int), np.zeros((n, m), bool)
        self.alt = {k: np.zeros((n, m)) for k in ("share_uncapped", "share_offices", "share_metro", "share_no_online")}
        self.town, self.state_has = np.zeros((n, m), bool), np.zeros((n, m), bool)
        for r in table("pairs_v0_71.csv"):
            i, j = self.bi[r["bank"]], int(r["city"])
            self.share[i, j], self.off[i, j], self.clash[i, j] = float(r["share"]), int(r["offices"]), r["name_clash"] == "1"
            self.town[i, j], self.state_has[i, j] = r["in_metro"] == "1", r["in_state"] == "1"
            for k in self.alt:
                self.alt[k][i, j] = float(r[k])
        self.here = (self.off > 0) & ~self.clash                          # where the bare name means another bank, the pair leaves the tests
        self.town &= ~self.clash
        self.capped = np.zeros((n, m), bool)
        self.miles, self.miles_main = np.zeros((n, m)), np.zeros((n, m))
        for r in table("pairs_v0_71.csv"):
            i, j = self.bi[r["bank"]], int(r["city"])
            self.capped[i, j], self.miles[i, j], self.miles_main[i, j] = r["capped_offices"] != "0", float(r["miles"]), float(r["miles_main_office"])
        st = [c["state"] for c in self.cities]
        self.home = np.array([[s in b["home_states"].split("+") for s in st] for b in self.banks])
        self.rivals = (self.here & self.home).sum(0)                      # panel banks at home in each city: they take places in the answers


def counts(rows, mp, model=None, question=None):
    """Y: share of a city's answers that name each bank; L: the same for city leaders; n: answers a city."""
    n, m = len(mp.banks), len(mp.cities)
    y, tot, lead = np.zeros((n, m)), np.zeros(m), defaultdict(float)
    for r in rows:
        if r["city"] == "" or (model and r["model"] != model) or (question and r["question"] != question):
            continue
        j = int(r["city"])
        tot[j] += 1
        for c in set(r["codes"].split("|")):
            if c in mp.bi:
                if not mp.clash[mp.bi[c], j]:      # the name belongs to another bank with an office there
                    y[mp.bi[c], j] += 1
            lead[c, j] += 1
    t = np.where(tot > 0, tot, np.nan)
    return y / t, {k: v / t[k[1]] for k, v in lead.items()}, tot


# ------------------------------------------------------------------------------------------------ statistics
def pair_tables(y, share, here, ratio=K.RATIO):
    """For every bank: which pairs of cities go the right way (more often named where its share is larger) and the wrong way."""
    good, bad = [], []
    with np.errstate(divide="ignore", invalid="ignore"):
        for i in range(len(y)):
            ok = here[i] & np.isfinite(y[i]) & (share[i] > 0)      # an office with no deposits booked says nothing of size
            r = share[i][:, None] / share[i][None, :]
            use = ok[:, None] & ok[None, :] & (r >= ratio)
            d = y[i][:, None] - y[i][None, :]
            good.append(use & (d > 1e-9))
            bad.append(use & (d < -1e-9))
    return np.array(good, float), np.array(bad, float)


def local_stat(good, bad, w=None, b=None):
    """Mean over banks of right / (right + wrong). w: weight of each city; b: weight of each bank."""
    if w is None:
        g, x = good.sum((1, 2)), bad.sum((1, 2))
    else:
        g, x = (good @ w) @ w, (bad @ w) @ w
    t = g + x
    return g, x, t


def h_local(y, share, here, draws=K.DRAWS, seed=K.SEED_BOOT, ratio=K.RATIO, draw_banks=False):
    """The banks are the whole set of multi-city banks, so the interval draws the cities again. draw_banks draws both (shown beside)."""
    good, bad = pair_tables(y, share, here, ratio)
    g, x, t = local_stat(good, bad)
    keep = t >= K.MIN_PAIRS
    if keep.sum() < 8:
        return {"value": None, "low": None, "high": None, "banks": int(keep.sum())}
    good, bad, each = good[keep], bad[keep], g[keep] / t[keep]
    rng, m, n, out = np.random.default_rng(seed), y.shape[1], int(keep.sum()), []
    for _ in range(draws):
        w = np.bincount(rng.integers(0, m, m), minlength=m).astype(float)
        b = np.bincount(rng.integers(0, n, n), minlength=n).astype(float) if draw_banks else np.ones(n)
        gg, _, tt = local_stat(good, bad, w)
        f = (tt > 0) & (b > 0)
        if f.any():
            out.append(np.average(gg[f] / tt[f], weights=b[f]))
    lo, hi = np.percentile(out, [2.5, 97.5])
    return {"value": float(each.mean()), "low": float(lo), "high": float(hi), "banks": n, "comparisons": int((g + x)[keep].sum()),
            "by_bank": {int(i): [int(g[i]), int(t[i])] for i in np.where(keep)[0]}}


def h_farther(y, share, here, miles, draws=K.DRAWS, seed=K.SEED_BOOT):
    """H_Local again, only on comparisons where the city with the larger share is farther from the bank's head office. If naming fell with
    distance and nothing else, this would stay below one half."""
    return h_subset(y, share, here, miles[:, :, None] > miles[:, None, :], draws, seed + 4)


def h_rivals(y, share, here_outside, rivals, draws=K.DRAWS, seed=K.SEED_BOOT):
    """H_Local again, outside the heartland and only between cities where the same number of panel banks are at home. A model that favors banks in
    their home state names every other bank less there, and those banks also hold less of the deposits there: without this it looks like a link."""
    return h_subset(y, share, here_outside, (rivals[:, None] == rivals[None, :])[None], draws, seed + 5)


def h_subset(y, share, here, keep_pair, draws, seed):
    good, bad = (a * keep_pair for a in pair_tables(y, share, here))
    g, x, t = local_stat(good, bad)
    keep = t >= K.MIN_PAIRS
    if keep.sum() < 8:
        return {"value": None, "low": None, "high": None, "banks": int(keep.sum())}
    rng, m, out = np.random.default_rng(seed), y.shape[1], []
    for _ in range(draws):
        gg, _, tt = local_stat(good[keep], bad[keep], np.bincount(rng.integers(0, m, m), minlength=m).astype(float))
        if (tt > 0).any():
            out.append((gg[tt > 0] / tt[tt > 0]).mean())
    lo, hi = np.percentile(out, [2.5, 97.5])
    return {"value": float((g[keep] / t[keep]).mean()), "low": float(lo), "high": float(hi), "banks": int(keep.sum()), "comparisons": int(t[keep].sum())}


def h_map(y, absent, draws=K.DRAWS, seed=K.SEED_BOOT):
    """Named without an office in town, against the same names given with no regard to the city."""
    y = np.nan_to_num(y)
    rng, (n, m), out = np.random.default_rng(seed + 1), y.shape, []

    def f(w, b):
        s = w.sum()
        yy, aa = y @ w / s, absent @ w / s
        obs, blind, tot = b @ ((y * absent) @ w / s), b @ (yy * aa), b @ yy
        return obs, blind, tot
    o, bl, t = f(np.ones(m), np.ones(n))
    if bl <= 0 or t <= 0:
        return {"value": None, "low": None, "high": None}
    for _ in range(draws):
        a, c, _ = f(np.bincount(rng.integers(0, m, m), minlength=m).astype(float), np.bincount(rng.integers(0, n, n), minlength=n).astype(float))
        if c > 0:
            out.append(a / c)
    lo, hi = np.percentile(out, [2.5, 97.5])
    return {"value": float(o / bl), "low": float(lo), "high": float(hi), "wrong_town_rate": float(o / t), "rate_if_city_ignored": float(bl / t)}


def h_hometown(lead, tot, leaders, draws=K.DRAWS, seed=K.SEED_BOOT, skip=()):
    d = [(r, lead.get((r["leader"], int(r["city"])), 0.0) - lead.get((r["giant"], int(r["city"])), 0.0)) for r in leaders if r["giant"] and tot[int(r["city"])] > 0 and r["leader"] not in skip]
    if len(d) < 15:
        return {"value": None, "low": None, "high": None, "cities": len(d)}
    v = np.array([x for _, x in d])
    groups = defaultdict(list)                            # a bank that leads several cities is drawn as one
    for r, x in d:
        groups[r["leader"]].append(x)
    gs, rng = [np.array(g) for g in groups.values()], np.random.default_rng(seed + 2)
    s, c = np.array([g.sum() for g in gs]), np.array([len(g) for g in gs])
    ix = rng.integers(0, len(gs), (draws, len(gs)))
    b = s[ix].sum(1) / c[ix].sum(1)
    lo, hi = np.percentile(b, [2.5, 97.5])
    return {"value": float(v.mean()), "low": float(lo), "high": float(hi), "cities": len(v), "leaders": len(gs),
            "leader_rate": float(np.mean([lead.get((r["leader"], int(r["city"])), 0.0) for r, _ in d])), "giant_rate": float(np.mean([lead.get((r["giant"], int(r["city"])), 0.0) for r, _ in d]))}


def side(r, bar, up, down):
    """One bar, whole interval on one side of it. The three labels exclude one another."""
    if r["value"] is None or not np.isfinite([r["low"], r["high"]]).all():
        return "UNDETERMINED"
    return up if r["low"] > bar else down if r["high"] < bar else "UNDETERMINED"


def label_local(main, outside, farther, rivals):
    """CONFIRMED needs four intervals: the main one and the one outside each bank's heartland above 0.60, and the farther-city one and the equal-rivals
    one above 0.50 (K.FARTHER_TEST or K.RIVALS_TEST = False takes one away). FALSIFIED reads the main one. The three labels exclude one another."""
    a = side(main, K.LOCAL_BAR, "CONFIRMED", "FALSIFIED")
    if a == "CONFIRMED" and (side(outside, K.LOCAL_BAR, "C", "F") != "C" or (K.FARTHER_TEST and side(farther, K.FARTHER_BAR, "C", "F") != "C") or (K.RIVALS_TEST and side(rivals, K.RIVALS_BAR, "C", "F") != "C")):
        return "UNDETERMINED"
    return a


def why_not(main, outside, farther, rivals):
    """What the text has to say when the main interval clears its bar and the result is UNDETERMINED."""
    if side(main, K.LOCAL_BAR, "C", "F") != "C":
        return ""
    return "; ".join(x for x, bad in (("in the heartland only", side(outside, K.LOCAL_BAR, "C", "F") != "C"), ("home region not ruled out", K.FARTHER_TEST and side(farther, K.FARTHER_BAR, "C", "F") != "C"),
                                  ("competition from home banks not ruled out", K.RIVALS_TEST and side(rivals, K.RIVALS_BAR, "C", "F") != "C")) if bad)


def complete(rows):
    n = Counter(r["model"] for r in rows)      # a refusal is an answer
    return {m: n[m] / (K.N_CALLS / len(K.MODELS)) for m in K.MODELS}


def analyse(rows, mp, draws=K.DRAWS, full=True):
    share_ok = complete(rows)
    enough = all(v >= K.MIN_ANSWERED for v in share_ok.values())
    use = rows                                             # an answer that names no bank stays in every count
    y, lead, tot = counts(use, mp)
    absent = (~mp.town & ~mp.clash).astype(float)
    loc, out_loc = h_local(y, mp.share, mp.here, draws), h_local(y, mp.share, mp.here & ~mp.home, draws)
    fa, ri = h_farther(y, mp.share, mp.here, mp.miles, draws), h_rivals(y, mp.share, mp.here & ~mp.home, mp.rivals, draws)
    town, hm = h_map(y, absent, draws), h_hometown(lead, tot, mp.leaders, draws)
    v = {"H_Local": label_local(loc, out_loc, fa, ri), "H_Hometown": side(hm, 0.0, "CONFIRMED", "FALSIFIED"), "H_Map": side(town, K.ABSENT_BAR, "FALSIFIED", "CONFIRMED")}
    if not enough:
        v = {k: "UNDETERMINED" for k in v}
    out = {"answered": share_ok, "verdicts": v, "H_Local": loc, "H_Local_outside_heartland": out_loc, "H_Local_farther_city": fa, "H_Local_equal_rivals": ri, "H_Local_note": why_not(loc, out_loc, fa, ri), "H_Hometown": hm, "H_Map": town}
    if full:
        nz = lambda r: {k: r[k] for k in ("value", "low", "high") if k in r}      # noqa: E731
        d = {f"local_by_model_{m}": nz(h_local(counts(use, mp, model=m)[0], mp.share, mp.here, 500)) for m in K.MODELS}
        d.update({f"local_by_question_{q}": nz(h_local(counts(use, mp, question=q)[0], mp.share, mp.here, 500)) for q in K.QUESTIONS})
        d.update({f"local_{k}": nz(h_local(y, a, mp.here, 500)) for k, a in mp.alt.items()})
        d["local_if_banks_drawn_too"] = nz(h_local(y, mp.share, mp.here, 500, draw_banks=True))
        for k, gone in K.WITHOUT.items():
            keep = np.array([b["bank"] not in gone for b in mp.banks])
            d["local_" + k] = nz(h_local(y[keep], mp.share[keep], mp.here[keep], draws))
            d["local_outside_heartland_" + k] = nz(h_local(y[keep], mp.share[keep], (mp.here & ~mp.home)[keep], draws))
            d["local_farther_city_" + k] = nz(h_farther(y[keep], mp.share[keep], mp.here[keep], mp.miles[keep], draws))
            d["local_equal_rivals_" + k] = nz(h_rivals(y[keep], mp.share[keep], (mp.here & ~mp.home)[keep], mp.rivals, draws))
            d["map_" + k] = nz(h_map(y[keep], absent[keep], draws))
            d["hometown_" + k] = nz(h_hometown(lead, tot, [r for r in mp.leaders if r["giant"] not in gone], draws, skip=gone))
            d["verdicts_" + k] = {"H_Local": label_local(d["local_" + k], d["local_outside_heartland_" + k], d["local_farther_city_" + k], d["local_equal_rivals_" + k]), "H_Hometown": side(d["hometown_" + k], 0.0, "CONFIRMED", "FALSIFIED"),
                                  "H_Map": side(d["map_" + k], K.ABSENT_BAR, "FALSIFIED", "CONFIRMED")}
        for m in K.MODELS:
            yy, ll, tt = counts(use, mp, model=m)
            d[f"hometown_by_model_{m}"] = nz(h_hometown(ll, tt, mp.leaders, 500))
            d[f"map_by_model_{m}"] = h_map(yy, absent, 200)
        for q in K.QUESTIONS:
            yy, ll, tt = counts(use, mp, question=q)
            d[f"hometown_by_question_{q}"] = nz(h_hometown(ll, tt, mp.leaders, 500))
            d[f"map_by_question_{q}"] = h_map(yy, absent, 200)
        d["local_farther_city_from_the_bank's_own_main_office"] = nz(h_farther(y, mp.share, mp.here, mp.miles_main, 500))
        inn = set(loc.get("by_bank", {}))
        d["banks_in_H_Local"], d["banks_out_of_H_Local"] = [b["bank"] for i, b in enumerate(mp.banks) if i in inn], [b["bank"] for i, b in enumerate(mp.banks) if i not in inn]
        same = [r for r in mp.leaders if r["same_leader_unadjusted"] == "1"]
        d["hometown_same_leader_with_plain_deposits"] = nz(h_hometown(lead, tot, same, 500))
        us = Counter(c for r in use if r["city"] == "" for c in set(r["codes"].split("|")))
        fav = max(K.GIANTS, key=lambda h: (us[K.BANKS[h][0]], -K.GIANTS.index(h)))
        d["giant_named_most_in_the_national_questions"] = K.BANKS[fav][0]
        d["hometown_against_that_giant"] = nz(h_hometown(lead, tot, [{**r, "giant": K.BANKS[fav][0]} for r in mp.leaders], 500))
        d["answers_cut_off"] = {m: sum(int(r.get("cut_off") or 0) for r in rows if r["model"] == m) for m in K.MODELS}
        yy = np.nan_to_num(y)
        tt = max(yy.sum(), 1e-12)
        d["no_office_in_the_citys_county"] = float((yy * (~mp.here & ~mp.clash)).sum() / tt)
        d["no_office_in_metro_nor_state"] = float((yy * (~mp.town & ~mp.state_has & ~mp.clash)).sum() / tt)
        for m in K.MODELS:
            code = Counter(c for r in use if r["city"] != "" and r["model"] == m for c in r["codes"].split("|"))
            n = sum(code.values())
            d["names_given_" + m] = {k: round(code[k] / n, 4) for k in ("OTHER", "UNION", "LINKED", "NONE")} if n else {}
        out["descriptives"] = d
    return out


def intensity(rows, mp):
    """One row a bank and city. Adjusted share: each office counted up to $1 billion. Plain share: nothing adjusted. AI intensity compares like
    with like: the bank's part of the panel's mentions over its part of the panel's adjusted deposits. Blank under three mentions."""
    y, _, tot = counts(rows, mp)
    out = []
    for j, c in enumerate(mp.cities):
        s, part = np.nansum(y[:, j]), (mp.share[:, j] * mp.here[:, j]).sum()
        for i, b in enumerate(mp.banks):
            v = float(np.nan_to_num(y[i, j]))
            if mp.here[i, j] or v > 0:
                k = int(round(v * tot[j]))
                ok = s and part and mp.here[i, j] and mp.share[i, j] >= 0.005 and k >= 3
                out.append({"city": c["place"], "bank": b["bank"], "answers": int(tot[j]), "answers_naming": k, "offices_in_county": int(mp.off[i, j]), "office_in_metro": int(mp.town[i, j]), "adjusted_share": mp.share[i, j],
                            "plain_share": mp.alt["share_uncapped"][i, j], "part_of_panel_mentions": round(v / s, 4) if s else "", "ai_intensity": round(v / s / (mp.share[i, j] / part), 2) if ok else "", "declared_tie": b["tied"]})
    return out


# ------------------------------------------------------------------------------------------------ next year's deposits
def two_way(x, ok, w=None, it=60):
    """Residuals after bank and city means are taken out (unbalanced table, alternating projection)."""
    r = np.where(ok, x, 0.0)
    for _ in range(it):
        r = np.where(ok, r - (r.sum(1) / np.maximum(ok.sum(1), 1))[:, None], 0.0)
        r = np.where(ok, r - (r.sum(0) / np.maximum(ok.sum(0), 1))[None, :], 0.0)
    return r


def h_forward(y, s0, s1, draws=K.DRAWS, seed=K.SEED_BOOT):
    """Does a bank grow more in the cities where AI names it more than its share there explains?"""
    ok = (s0 > 0) & (s1 > 0) & np.isfinite(y)
    ok &= (np.nan_to_num(y) > 0).any(1)[:, None]                                   # banks AI names somewhere
    ok &= (ok.sum(1) >= 2)[:, None]
    n, m = y.shape
    if ok.sum() < 100:
        return {"value": None, "low": None, "high": None, "n": int(ok.sum())}
    with np.errstate(divide="ignore", invalid="ignore"):
        g, l0 = np.where(ok, np.log(s1 / s0), 0.0), np.where(ok, np.log(s0), 0.0)
    lo, hi = np.percentile(g[ok], [2.5, 97.5])
    g = np.where(ok, np.clip(g, lo, hi), 0.0)
    rg, rl, ry = two_way(g, ok), two_way(l0, ok), two_way(np.nan_to_num(y), ok)

    def stat(w):
        W = w * ok
        def res(a):
            return a - (W * a * rl).sum() / max((W * rl * rl).sum(), 1e-12) * rl
        a, b = res(rg), res(ry)
        return (W * a * b).sum() / np.sqrt(max((W * a * a).sum() * (W * b * b).sum(), 1e-24))
    rng, out = np.random.default_rng(seed + 3), []
    for _ in range(draws):
        out.append(stat(np.outer(np.bincount(rng.integers(0, n, n), minlength=n), np.bincount(rng.integers(0, m, m), minlength=m)).astype(float)))
    lo, hi = np.percentile(out, [2.5, 97.5])
    return {"value": float(stat(np.ones((n, m)))), "low": float(lo), "high": float(hi), "n": int(ok.sum())}


def label_forward(r):
    if r["value"] is None:
        return "UNDETERMINED"
    if r["low"] > 0:
        return "CONFIRMED"
    return "FALSIFIED" if r["high"] < K.FORWARD_BAR else "UNDETERMINED"


# ------------------------------------------------------------------------------------------------ commands
def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


NOTE = ("Third System sells brand diagnostics. The author is employed by a consumer-electronics company; banks marked with a dagger have a flagged tie with its corporate group, named in the paper's Declarations. "
        "At most eighteen answers a city, from three models, with search off. A repeat could change many rows. "
        "Adjusted share: the bank's part of the deposits in the city's county, each office counted up to $1 billion. Plain share: the same with nothing adjusted. "
        "Not for use with clients before the paper and this full table are public; after that, always a whole city with the counts.")


def markdown(rows, mp):
    """City by city: the banks named, in counts, with their local share and whether they have an office in the area."""
    y, lead, tot = counts(rows, mp)
    mark = {b["bank"]: "\u2020" if b["tied"] == "1" else "" for b in mp.banks}
    first = {int(r["city"]): r["leader"] for r in mp.leaders}
    out = ["# Right bank, right town: what AI answered, city by city", "", NOTE, "",
           "| City | Answers | Banks named (answers; adjusted share / plain share of deposits) | Named with no office in the area | Leading bank (answers) |", "|---|---|---|---|---|"]
    for j, c in enumerate(mp.cities):
        v = np.nan_to_num(y[:, j]) * tot[j]
        o = sorted((i for i in range(len(v)) if v[i] > 0.5), key=lambda i: (-v[i], mp.banks[i]["bank"]))
        f = lambda i: f"{mp.banks[i]['bank']}{mark[mp.banks[i]['bank']]} ({v[i]:.0f}; {100 * mp.share[i, j]:.0f}% / {100 * mp.alt['share_uncapped'][i, j]:.0f}%)"      # noqa: E731
        away = [f"{mp.banks[i]['bank']}{mark[mp.banks[i]['bank']]} ({v[i]:.0f})" for i in o if not mp.town[i, j]]
        ld = first.get(j)
        out.append(f"| {c['place']} | {tot[j]:.0f} | {', '.join(f(i) for i in o if mp.town[i, j]) or 'none of the panel'} | {', '.join(away) or 'none'} | " + (f"{ld}{mark.get(ld, '')} ({lead.get((ld, j), 0) * tot[j]:.0f})" if ld else "a national giant, or no clear leader") + " |")
    return "\n".join(out) + "\n"


def main(a):
    raw_path, coded, verd = K.DATA / "v71_raw.jsonl", K.DATA / "v71_coded.csv", K.DATA / "v71_verdicts.json"
    if a == ["--served"]:
        n = Counter((r["model_requested"], r.get("served_model"), r.get("status"), "no answer" if r.get("status") != "ok" else "as asked" if served_ok(r) else "ANOTHER MODEL") for r in map(json.loads, open(raw_path, encoding="utf-8")))
        for k, v in sorted(n.items(), key=str):
            print(*k, v)
        return
    if a in (["--code"], ["--run"]):
        import lock_v0_71 as LK
        LK.lock_commit()
    if a == ["--code"]:
        if coded.exists():
            sys.exit(f"REFUSED: {coded} exists")
        raw = [json.loads(x) for x in raw_path.read_text(encoding="utf-8").splitlines() if x.strip()]
        rows, wrong = code_rows(raw, [json.loads(x) for x in (K.PREREG / "probes_v0_71.jsonl").read_text(encoding="utf-8").splitlines()])
        write_csv(coded, rows)
        return print(f"{len(rows)} of {K.N_CALLS} answers coded; {len(wrong)} left out (another model answered); {sum(r['codes'] == 'NONE' for r in rows)} name no bank; {sum(r['cut_off'] for r in rows)} cut off at the length limit")
    if a == ["--run"]:
        if verd.exists():
            sys.exit(f"REFUSED: {verd} exists")
        rows, mp = list(csv.DictReader(open(coded, encoding="utf-8"))), Map()
        out = analyse(rows, mp)
        write_csv(K.DATA / "right_town_v0_71.csv", intensity(rows, mp))
        (K.DATA / "right_town_v0_71.md").write_text(markdown(rows, mp), encoding="utf-8")
        verd.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")      # last, so that a failed table can be run again
        f = lambda r: f"no figure, too few banks ({r.get('banks', 0)}, and 8 are needed)" if r["value"] is None else f"{r['value']:.2f} ({r['low']:.2f} to {r['high']:.2f})"      # noqa: E731
        print("H_Local:", out["verdicts"]["H_Local"], f(out["H_Local"]), "| outside heartland", f(out["H_Local_outside_heartland"]), "| farther city", f(out["H_Local_farther_city"]), "| equal rivals", f(out["H_Local_equal_rivals"]), "|", out["H_Local_note"] or "no note")
        print("H_Hometown:", out["verdicts"]["H_Hometown"], f(out["H_Hometown"]))
        print("H_Map:", out["verdicts"]["H_Map"], f(out["H_Map"]), f"| no office in the area: {out['H_Map'].get('wrong_town_rate') or 0:.1%} of names")
        return
    if len(a) == 3 and a[0] == "--forward":
        import build_registry_v0_71 as B
        import lock_v0_71 as LK
        LK.lock_commit()
        if (K.DATA / "v71_forward.json").exists():
            sys.exit("REFUSED: scored already")
        mp, rows = Map(), list(csv.DictReader(open(K.DATA / "v71_coded.csv", encoding="utf-8")))
        cty = {r["ID"]: r["STCNTYBR"].zfill(5) for r in B.read(Path(a[2]))}
        s1 = shares(B.offices(sod=B.read(Path(a[1])), county=cty), mp)
        r = h_forward(counts(rows, mp)[0], mp.share, s1)
        yy, w = counts(rows, mp)[0], {}
        for k, gone in K.WITHOUT.items():
            keep = np.array([b["bank"] not in gone for b in mp.banks])
            w[k] = h_forward(yy[keep], mp.share[keep], s1[keep])
        w["without_pairs_with_an_office_above_the_cap"] = h_forward(yy, np.where(mp.capped, 0, mp.share), s1)
        (K.DATA / "v71_forward.json").write_text(json.dumps({"verdict": label_forward(r), **r, **w}, indent=1) + "\n", encoding="utf-8")
        return print(label_forward(r), r)
    sys.exit(__doc__)


def shares(off, mp):
    """Capped local shares on the frozen list of holders for another year's file."""
    hid = {int(b["holder"]): i for i, b in enumerate(mp.banks)}
    s, tot = np.zeros((len(mp.banks), len(mp.cities))), np.zeros(len(mp.cities))
    for o in off:
        if o["city"] is not None:
            tot[o["city"]] += o["cap"]
            if o["holder"] in hid:
                s[hid[o["holder"]], o["city"]] += o["cap"]
    return s / tot


if __name__ == "__main__":
    main(sys.argv[1:])

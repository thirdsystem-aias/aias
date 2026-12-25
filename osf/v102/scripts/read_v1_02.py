#!/usr/bin/env python3
"""read_v1_02.py -- section 3: which listed companies does an answer bring up? By rule; no model and no person codes an answer."""
import csv
import re
import unicodedata
from functools import lru_cache

import config_v1_02 as K

GONE = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff\u2122\u00ae\u2120\ufe0f"), None)
QUOTES = dict.fromkeys(map(ord, "\u2018\u2019\u201b\u02bb\u02bc\u02bd\u2032\u0060\u00b4"), "'")
DASHES = dict.fromkeys(map(ord, "\u2010\u2011\u2212"), "-")
MAY_FOLLOW = {"and", "or", "is", "has", "offers", "also", "would", "may", "might", "can", "will", "does", "usually", "often", "pays", "gives", "lets", "flies"}
STOP_AFTER = {"states", "kingdom", "express", "travelers", "carriers", "cities", "consumers", "customers", "market", "date", "audience"}
PLACE = {"in", "to", "from", "of", "across", "within", "around", "throughout", "near"}
DEAL = re.compile(r"(?i)\b(?:merg(?:e|es|ed|er|ers|ing)|acqui(?:re|res|red|ring|sition|sitions)|buyout|take(?:s|n)?[ -]?over|took over|taking over|owned by(?! (?:its|their))|subsidiary|formerly|used to be|spun off|(?:bought|sold) (?:by|to|out|off)|(?:tried|tries|agreed|agrees) to (?:buy|sell)|purchase of|(?:bought|sold)\b.*\bin (?:19|20)\d\d)\b")
WARNING = re.compile(r"(?i)\b(?:avoid|rather than|instead of|(?:don't|do not|never|wouldn't|would not|shouldn't|should not|no need to|no reason to) (?:just )?(?:buy|choose|pick|use|open|switch|move|go|leave|book|fly|bother|recommend|get|try|shop|eat|take|consider|look))\b[^,:]*$")
DONT_KNOW = re.compile(r"(?i)\b(?:not familiar|(?:don't|do not) (?:have|know)|no (?:reliable |specific )?information|can(?:'t|not) (?:verify|confirm)|not aware|unfamiliar)\b")
AREA = re.compile(r"(?i)\b(?:region(?:al|ally)?|branch(?:es)?|near you|your area|locations?|footprint|Southeast|Northeast|Midwest|West Coast|East Coast|nationwide|where you live)\b")
UNNAMED = re.compile(r"(?i)\b(?:other|another|different|local|online|larger|bigger|national|competing|rival|alternative)s? (?:\w+ )?(?:banks?|credit unions?|firms?|brokers?|brokerages?|stores?|supermarkets?|grocers?|chains?|hotels?|airlines?|carriers?|brands?|options?|companies|places)\b|\balternatives\b|\bcompetitors?\b")


def clean(text):
    t = re.sub(r"!?\[([^\]\n]*)\]\([^)\n]*\)", r"\1", str(text or "").translate(GONE).translate(QUOTES).translate(DASHES))
    t = re.sub(r"https?://\S+", " ", t)
    t = "".join(c for c in unicodedata.normalize("NFKD", re.sub("[\u00b7\u2022](?=[A-Za-z])", ".", t)) if not unicodedata.combining(c))
    return re.sub(r"[*_\"\u201c\u201d#>]", "", t)


def pattern(spelling):
    """A spelling as written or all in capitals. A point or an apostrophe may be missing, a space may be a hyphen, "&" may be "and"."""
    def one(s):
        out = ""
        for c in s:
            out += "[ -]?" if c in " -" else re.escape(c) + "?" if c in ".'" else "(?:&|and|AND)" if c == "&" else re.escape(c)
        return out
    s = clean(spelling)
    return one(s) if s == s.upper() else f"(?:{one(s)}|{one(s.upper())})"


@lru_cache(None)
def finder(kind, extra=()):
    """The spellings of a kind in one expression, the longest first."""
    rows = [(r["spelling"], r["family"], r["company"], r["everyday_word"] == "1") for r in csv.DictReader((K.PREREG / "inputs" / "rivals_v1_02.csv").open(encoding="utf-8")) if r["kind"] == kind]
    rows += [(s, f, s, False) for k, s, f in extra if k == kind]
    rows.sort(key=lambda r: (-len(clean(r[0])), r[0], r[1]))
    return re.compile("|".join(f"(?P<n{i}>(?<![A-Za-z0-9]){pattern(r[0])}(?:'s|s'|s|')?(?![A-Za-z0-9]))" for i, r in enumerate(rows))), rows


def everyday(t, m):
    """Does an everyday word stand for the company here?"""
    before, after = re.search(r"([A-Za-z]+) $", t[:m.start()]), re.match(r"[ -]([A-Za-z]+)", t[m.end():])
    b, a = before[1].lower() if before else "", after[1].lower() if after else ""
    word = re.sub(r"'?s?$", "", m[0]).lower() if m[0].lower() != "sprouts" else "sprouts"
    if b == "the" or a in STOP_AFTER or (word == "alaska" and b in PLACE) or (word == "american" and b in {"north", "south", "latin", "african"}):
        return False
    head = re.search(r"(?:^|\n|[.!?] )[ \t\u2022-]*$|(?:^|\n)\d+[.)] $", t[:m.start()])
    return not head or a in MAY_FOLLOW or t[m.end():m.end() + 1] == "," or m[0].endswith("'s")


def found(text, kind, extra=()):
    """[(family, company, where it starts, where it ends)] of every listed name, in the order of the answer."""
    t = clean(text)
    rx, rows = finder(kind, extra)
    out = []
    for m in rx.finditer(t):
        r = rows[int(m.lastgroup[1:])]
        if not r[3] or everyday(t, m):
            out.append((r[1], r[2], m.start(), m.end()))
    return out


def aside(t, names):
    """For each name found: "deal" if its sentence is about a merger, a sale or an owner, "warning" if the reader is told to stay away from it, else "".
    A sentence ends at . ! ? or ; with a space or the end after it, or at a new line. A point inside a name ends nothing."""
    s = list(t)
    for _, _, i, j in names:
        s[i:j] = "x" * (j - i)
    ends = [0, *(m.end() for m in re.finditer(r"[.!?;]+(?=\s|$)|\n", "".join(s))), len(t)]
    out = []
    for _, _, i, j in names:
        a, b = max(e for e in ends if e <= i), min(e for e in ends if e >= j)
        out.append("deal" if DEAL.search(t[a:b]) else "warning" if WARNING.search(t[a:i]) else "")
    return out


def named(text, kind, extra=()):
    """The names that count as brought up: those found, less the ones set aside."""
    n = found(text, kind, extra)
    return [x for x, why in zip(n, aside(clean(text), n)) if not why]


def sentences(text):
    t = re.sub(r"\b(?:U\.S|e\.g|i\.e|vs|St|Inc|Bros|Co|Jr|Dr|e\.l\.f|J\.P|T|approx|etc)\.", "x", clean(text))
    return len([x for x in re.split(r"[.!?]+(?=\s|$)|\n+", t) if re.search(r"[A-Za-z]", x)])


def unlisted(text, kind):
    """Words with capitals that are on no list: candidates for a name we missed."""
    t = clean(text)
    for f, c, i, j in reversed(found(text, kind)):
        t = t[:i] + " \u2020 " + t[j:]
    out = set()
    for m in re.finditer(r"[A-Z0-9][A-Za-z0-9'&-]*(?:\.[A-Za-z0-9]+)*(?: (?:[A-Z&][A-Za-z0-9'&-]*(?:\.[A-Za-z0-9]+)*|of|the))*", t):
        x = re.sub(r"(?: (?:of|the))+$", "", m[0]).rstrip(".'-")
        head = re.search(r"(?:^|\n|[.!?] )[ \t\u2022-]*$", t[:m.start()])
        if re.search(r"[A-Z]", x) and len(x) > 1 and not (head and " " not in x):
            out.add(x)
    return out

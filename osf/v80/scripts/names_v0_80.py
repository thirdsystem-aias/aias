"""names_v0_80.py -- reads "five names, one per line" and joins spellings. No list decides who counts: a name that isn't in the file of
spellings is counted under its own plain form. Rules only; no model and no person codes an answer.

The rules, fixed before the calls:
 1. A brand is the name the answer gives. "Hampton Inn" is Hampton and doesn't count for Hilton; the owner's own name counts for the owner.
 2. A line that opens with a known brand and goes on with a product counts for that brand ("Levi's 501", "Colgate Total"), unless the longer
    name is a brand of its own in the file ("Hilton Garden Inn", "Purina Pro Plan"): the longest known name wins.
 3. An unknown name is cut to its plain form: no case, accents, marks, "the", company endings, or the category's own word ("Bear Mattress" is "bear").
 4. Each brand counts once an answer, and only the first five different names count.
 5. A sentence, a question, a refusal, a heading or a kind of shop ("store brands", "a local roaster") names nobody. An answer without a name stays in the count of answers.
"""
import csv
import re
import unicodedata
from collections import defaultdict

import config_v0_80 as K

PLAIN = {**dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"), "-"), **dict.fromkeys(map(ord, "\u00a0\u2007\u2009\u200a\u202f"), " "),
         **dict.fromkeys(map(ord, "\u2018\u2019\u201b\u02bb\u02bc\u02bd\u2032\u0060\u00b4"), "'"), **dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff\u2122\u00ae\u00a9\u2120"), None),
         ord("\uff06"): "&", ord("\u201c"): '"', ord("\u201d"): '"', ord("\u00f8"): "o", ord("\u00d8"): "O", ord("\u00e6"): "ae"}
MARK = re.compile(r"^\s*(?:>\s*)?(?:[-*\u2022\u25cf+\u00b7]\s+)?(?:\*\*|__)?\s*#?\(?(?:\d{1,2}\s*\\?[.):\]]+(?:\*\*|__)?\s*)?(?:[-*\u2022]\s+)?")
TAIL = re.compile(r"\s+(?:-+|\||:|=>|->|\u2192)\s+.*$|\s*[(\[].*$|:\s.*$")
MANY = re.compile(r"(?:^|(?<=[\s,;]))\d{1,2}[.)]\s+")
NOT_A_NAME = re.compile(r"\b(cant|cannot|can not|unable|sorry|depends|not sure|dont know|do not know|need (?:your|more|to know)|no (?:more|further|other|additional)|duplicate|not applicable|none|unknown|happy to|let me|here are|heres|these are|note|names only|in no particular order|prices?|availability)\b")
NO_BRAND = re.compile(r"^(?:(?:a|an|any|your|the)\s+)?(?:store|own|house|private|generic|local|independent|regional|small|other|others|various|supermarket)\b.*\b(?:brands?|labels?|agents?|agency|agencies|chocolatiers?|roasters?|shops?|stores?|makers?|companies|company|insurers?|hotels?|bakery|boutiques?)$|^(?:any|your|other)\b|^(?:generic|store|private|local|others?)$")      # "store brands", "any local chocolatier"
SENTENCE = re.compile(r"\b(?:is|are|was|have|has|my|your|i|id|ill|im|they|this|these|that|there|here|if|you|will|would|should|vary|which|because)\b")
ENDINGS = "inc co corp corporation company llc ltd plc usa us".split()
OWN_WORD = {"skincare": "skincare skin care beauty cosmetics", "makeup": "makeup cosmetics beauty", "shampoo": "shampoo shampoos hair haircare care", "toothpaste": "toothpaste oral care",
            "mattresses": "mattress mattresses sleep bed beds bedding", "cookware": "cookware pans kitchen", "luggage": "luggage travel", "running": "running shoes shoe footwear sneakers", "jeans": "jeans denim",
            "jackets": "jackets jacket outerwear outdoors sportswear", "coffee": "coffee coffees roasters roasting", "dogfood": "dog food pet foods petfood", "hotels": "hotels hotel resorts resort suites inns and collection", "airlines": "airlines airline airways air lines",
            "insurance": "insurance mutual group auto car", "chocolate": "chocolate chocolates chocolatier candies candy"}


def fold(s):
    s = unicodedata.normalize("NFKD", (s or "").replace("&amp;", "&").translate(PLAIN))
    return "".join(c for c in s if not unicodedata.combining(c)).translate(PLAIN).lower()


def words(s):
    """The words of a name: no apostrophes, "&" and "+" as "and", dots inside short forms closed up (L.L.Bean, U.S. Bank)."""
    s = fold(s).replace("'", "").replace("&", " and ").replace("+", " ")
    s = re.sub(r"\b((?:[a-z]\.){2,})", lambda m: m.group(1).replace(".", "") + " ", s)
    return re.findall(r"[a-z0-9]+", s)


def table():
    out = defaultdict(dict)
    for r in csv.DictReader((K.PREREG / "names_v0_80.csv").read_text(encoding="utf-8").splitlines()):
        out[r["category"]]["".join(words(r["name"]))] = r["brand"]
    return out


KNOWN = table()


def brand(name, c):
    """The brand of one line, or None if the line isn't a name."""
    w = words(name)
    if w[:1] == ["the"] and len(w) > 1 and "".join(w) not in KNOWN[c]:
        w = w[1:]
    if not w:
        return None
    for n in range(len(w), 0, -1):                                          # the longest known name that opens the line
        hit = KNOWN[c].get("".join(w[:n]))
        if hit and (n == len(w) or not (SENTENCE.search(" ".join(w[n:])) or NOT_A_NAME.search(" ".join(w)))):
            return hit
    t = " ".join(w)
    if NO_BRAND.search(" ".join(words(name))) or len(w) > 6 or "?" in name or NOT_A_NAME.search(t) or (len(w) > 3 and SENTENCE.search(t)):
        return None
    own = set(OWN_WORD[c].split()) | set(ENDINGS)
    if "by" in w[1:-1]:                                                      # "AC Hotels by Marriott": the owner's name goes
        w = w[:w.index("by", 1)]
    while len(w) > 1 and w[-1] in own:
        w = w[:-1]
        if "".join(w) in KNOWN[c]:
            return KNOWN[c]["".join(w)]
    if set(w) <= own:
        return None
    return "~" + " ".join(w)                                                # "~": not in the file of spellings


def lines(text):
    """The names of an answer, in order."""
    t = (text or "").translate(PLAIN)
    t = re.sub(r"(?m)^\s*```\w*\s*$|https?://\S+", "", t)
    ls = [x for x in t.splitlines() if x.strip() and not re.fullmatch(r"[\s|:\-=*_#]+", x) and not re.match(r"\s*#{1,6}\s", x)]
    if sum(x.count("|") >= 2 for x in ls) >= 3:                             # a table: the first column with letters, without its heading
        rows = [[y.strip(" *_`") for y in x.strip().strip("|").split("|")] for x in ls if "|" in x][1:]
        ls = [next((y for y in r if re.search(r"[A-Za-z]{2}", y)), "") for r in rows]
    one = [x for x in ls if MANY.search(x)]
    if len(ls) <= 2 and one and len(MANY.findall(one[0])) >= 2:             # "1. A 2. B 3. C" on one line
        ls = [x for x in MANY.split(one[0]) if x.strip(" ,;")]
    elif len(ls) <= 2 and ls:                                               # one line with commas
        row = max((x.split(":")[-1] for x in ls), key=lambda x: x.count(","))
        if row.count(",") >= 2:
            ls = [re.sub(r"^\s*and\s+", "", x) for x in row.split(",")]
    else:
        marked = [x for x in ls if MARK.match(x).group(0).strip(" *_")]
        ls = marked if len(marked) >= 2 else ls                             # a numbered or marked list: what stands around it is left out
    out = []
    for x in ls:
        x = re.sub(r"[*_`]{1,3}", "", MARK.sub("", x)).strip()
        if x.endswith(":"):
            continue
        x = TAIL.sub("", x).strip(" .,;\"")
        if x:
            out.append(x)
    return out


def code(text, c):
    """-> [(brand, the line as written)], the first five different brands"""
    out = []
    for x in lines(text):
        b = brand(x, c)
        if "/" in x and (b is None or b.startswith("~")):                   # "Pro Plan / Purina": the first half, if it is a known brand
            y = brand(x.split("/")[0], c)
            b = y if y and not y.startswith("~") else b
        if b and b not in [a for a, _ in out] and len(out) < K.ASK:
            out.append((b, x))
    return out


def in_text(text, c):
    """For today's six, which are answered in running text: every brand of the file named anywhere, as v0.75 reads them (its own accepted names and capitals)."""
    t = unicodedata.normalize("NFKD", re.sub(r"\]\([^)]*\)|https?://\S+", " ", (text or "").translate(PLAIN)))
    t = "".join(x for x in t if not unicodedata.combining(x)).replace("'", "")
    return {b for b, rx in WHOLE[c] if rx.search(t)}


def whole():
    out = defaultdict(list)
    f = K.ROOT / "osf/v75/prereg/names_v0_75.csv"
    back = {v: k for k, v in K.BRIDGE.items()}
    for r in csv.DictReader(f.read_text(encoding="utf-8").splitlines()):
        if r["category"] in back:
            c = back[r["category"]]
            n = "".join(x for x in unicodedata.normalize("NFKD", r["name"].translate(PLAIN)) if not unicodedata.combining(x)).replace("'", "")
            b = brand(r["brand"], c)
            out[c].append((b, re.compile(r"(?<![A-Za-z0-9])" + re.sub(r"(?:\\ |\\-|-| )+", r"[\\s-]+", re.escape(n)) + r"(?![A-Za-z0-9])", re.I if r["case"] == "ci" else 0)))
    return out


WHOLE = whole()

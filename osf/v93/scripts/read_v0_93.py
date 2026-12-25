"""read_v0_93.py -- finds the brands an answer recommends, listed by us or not. Rules only: no model and no person reads an answer.

What counts as a recommendation: a name that opens an entry of the answer (an item of a list, a numbered or bold heading, a row of a table),
or the names that follow a label ("Bourbon: Woodford Reserve, Four Roses"). Names inside a description don't count, and neither do the
lines under a brand (its products, its smaller chains). An answer without entries is read by its bold names, and without those by every
name of the two dictionaries that stands in it. A brand counts once an answer.

The same rules find listed and unlisted brands. Three files decide what a string is:
  listed_v0_93.csv      the names that the program's own readers accept for the brands on our lists
  others_v0_93.csv      names of brands that aren't on the list of the category
  not_brands_v0_93.csv  strings that name no brand ("Best for families", "Bourbon", "Retinol")
A string in none of them is UNKNOWN. It is never dropped in silence: the scorer counts it.
"""
import csv
import re
import unicodedata
from collections import defaultdict

PLAIN = {**dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2015\u2212"), "-"), **dict.fromkeys(map(ord, "\u2013\u2014"), "\u2014"),
         **dict.fromkeys(map(ord, "\u00a0\u2007\u2009\u200a\u202f"), " "), **dict.fromkeys(map(ord, "\u2018\u2019\u201b\u02bb\u02bc\u2032\u0060\u00b4"), "'"),
         **dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff\u2122\u00ae\u00a9\u2120\ufe0f"), None), ord("\uff06"): "&", ord("\u201c"): '"', ord("\u201d"): '"',
         ord("\u00f8"): "o", ord("\u00d8"): "O", ord("\u00e6"): "ae", ord("\u0153"): "oe"}
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)|https?://\S+")
ITEM = re.compile(r"^(\s*)(?:>\s*)?(?:([-*+\u2022\u25cf\u25e6\u00b7])\s+|((?:\*\*|__)?\s*#?\(?\d{1,2}\s*\\?[.):]\s*))")
HEAD = re.compile(r"^\s*#{1,6}\s+")
BOLD = re.compile(r"\*\*(.+?)\*\*|__(.+?)__")
WHOLE_BOLD = re.compile(r"^\s*(?:\*\*|__)([^*_]+)(?:\*\*|__)\s*:?\s*(?:\([^)]*\))?\s*$")
OPENS_BOLD = re.compile(r"^\s*(?:\*\*|__)([^*]+?)(?:\*\*|__)\s*(?::|\u2014|-\s|\(|$)")
CUT = re.compile(r"\s*(?:\u2014|:|\||\u2192|=>|->|\s-{1,2}\s|[(\[]).*$", re.S)
STOP = re.compile(r"(?<!\b[A-Z])[.!?](?:\s|$)")
SPLIT = re.compile(r"\s*(?:,|;|/|\s&\s|\+|\band\b|\bor\b|\bvs\.?(?=\s))\s*", re.I)
SMALL = set("a an and at by d da de del der di du el for in la las le les los of on or the to und van von with y n s & +".split())
AVOID = re.compile(r"\b(avoid|skip|steer clear|stay away|think twice|not recommend|wouldn'?t recommend|be (?:careful|cautious)|less ideal|probably not|pass on)\b", re.I)
OWNED = re.compile(r"\W*(?:owned|made|founded|run|operated|similar|related)\s+(?:by|to)\b", re.I)
LONGEST = 7
OWN = set("""hotel hotels resort resorts suites inn inns and collection insurance auto car group mutual gin vodka rum tequila mezcal whiskey whisky bourbon rye cognac scotch
skincare skin care beauty cosmetics makeup pharmacy pharmacies store stores market markets supermarket supermarkets foods gas station stations company co""".split())


def fold(s):
    s = unicodedata.normalize("NFKD", (s or "").replace("&amp;", "&").translate(PLAIN))
    return "".join(c for c in s if not unicodedata.combining(c)).translate(PLAIN).lower()


def words(s):
    s = re.sub(r"'s\b", "s", fold(s)).replace("'", "").replace("&", " and ").replace("+", " ")
    s = re.sub(r"\b((?:[a-z][.\u00b7\u2022\u2219]){1,}[a-z]?)(?![a-z])", lambda m: re.sub(r"[.\u00b7\u2022\u2219]", "", m.group(1)) + " ", s)
    return re.findall(r"[a-z0-9]+", s)


def key(s):
    w = words(s)
    return "".join(w[1:] if len(w) > 1 and w[0] == "the" else w)


def bare(s):
    """No accents and no apostrophes; capitals stay"""
    return "".join(c for c in unicodedata.normalize("NFKD", s.translate(PLAIN)) if not unicodedata.combining(c)).replace("'", "")


class Names:
    """The dictionaries of one category."""
    def __init__(self, listed, others, no, exact=(), cased=()):
        """exact: names that are common words too, and count only when they stand alone ("Fresh", never "Fresh produce").
        cased: listed names that our readers accept only as written ("Nationwide", never "nationwide")"""
        self.brand, self.is_listed = {}, {}
        self.exact, cs = {key(x) for x in exact}, set(cased)
        self.cased = {k: [self.rx(n, 0 if n in cs else re.I) for _, n in sorted(listed) if key(n) == k] for k in {key(x) for x in cs}}
        for on, rows in ((False, others), (True, listed)):                  # a name on both files is a listed one
            for b, n in rows:
                k = key(n)
                if k:
                    self.brand[k], self.is_listed[k] = b, on
        self.no, self.memo = {key(x) for x in no}, {}
        self.small = {key(n): self.rx(n) for _, n in others}
        self.listed_words = sorted({tuple(words(n)) for _, n in listed if words(n)}, key=lambda x: (-len(x), x))
        self.together = sorted({n for _, n in listed + others if SPLIT.search(n.translate(PLAIN))}, key=lambda x: (-len(x), x))
        self.any = [(b, on, self.rx(n)) for on, rows in ((True, listed), (False, others))   # the longest first: the order of the files plays no part
                    for b, n in sorted(rows, key=lambda x: (-len(x[1]), x[1], x[0])) if key(n) not in self.exact]

    def forget(self):
        """Leaves only the listed names: used to print the strings that had to be sorted"""
        self.brand = {k: b for k, b in self.brand.items() if self.is_listed[k]}
        self.no, self.memo, self.any = set(), {}, [x for x in self.any if x[1]]

    @staticmethod
    def rx(name, flags=0):
        t = bare(name)
        return re.compile(r"(?<![A-Za-z0-9])" + re.sub(r"(?:\\ |\\-|-| )+", r"[\\s-]+", re.escape(t)) + r"(?![A-Za-z0-9])", flags)

    def one(self, s):
        """-> (brand, listed?) | "no" | None (unknown)"""
        if s not in self.memo:
            self.memo[s] = self._one(s)
        return self.memo[s]

    def _one(self, s):
        k = key(s)
        if not k or k in self.no:
            return "no"
        if k in self.brand:
            return self.brand[k], self.is_listed[k]
        if ":" in s and key(s.split(":")[-1]) in self.brand:                # "Gin: The Botanist"
            return self.one(s.split(":")[-1])
        if OWNED.match(s):                                                  # "Owned by Walmart" names an owner, not a recommendation
            return "no"
        short, t, first = looks(s), bare(s), re.search(r"[A-Za-z0-9]", bare(s))
        big = bool(first) and not first.group(0).islower()
        w, w2 = words(s), words(re.sub(r"'s\b", "", s.translate(PLAIN)))     # the second: "Alba's range"
        for q in self.listed_words:                                         # our readers count "Hampton by Hilton" for Hilton
            j = "".join(q[1:] if q[0] == "the" and len(q) > 1 else q)
            spots = {i for v in (w, w2) for i in range(len(v) - len(q) + 1) if tuple(v[i:i + len(q)]) == q}
            if spots and (short or (big and min(spots) <= (w[0] == "the"))) and (j not in self.cased or any(x.search(t) for x in self.cased[j])):
                return self.brand[j], True
        for v in (w, w2):
            v = v[1:] if v[:1] == ["the"] and len(v) > 1 else v
            for n in range(len(v), 0, -1):                                  # the longest known name that opens the string
                j = "".join(v[:n])
                if j in self.brand and not self.is_listed[j] and (j not in self.exact or set(v[n:]) <= OWN) and (big or self.small[j].match(t)):
                    return self.brand[j], False
        if short:                                                           # "Choose Kestrel"; "Made by Kestrel" isn't a name
            for b, on, rx in self.any:
                m = rx.search(t)
                if m and not on and not re.search(r"\b(?:by|from|of|at|to)\s+(?:the\s+)?$", t[:m.start()], re.I):
                    return b, False
        return None

    def many(self, s):
        """The names of one string: [(piece, result)]"""
        k = key(s)
        if k in self.brand or k in self.no or not SPLIT.search(s):
            return [(s, self.one(s))]
        kept = []
        for n in self.together:                                             # "Good & Gather" stays whole
            t = re.compile(r"(?<!\w)" + re.escape(n.translate(PLAIN)) + r"(?!\w)", re.I)
            if t.search(s):
                kept.append(n)
                s = t.sub(f"\x00{len(kept) - 1}\x00", s)
        out = []
        for p in SPLIT.split(s):
            p = re.sub("\x00(\\d+)\x00", lambda m: kept[int(m.group(1))], p or "").strip(" .\"'*_")
            if p:
                out.append((p, self.one(p)))
        return out


def looks(s):
    """Could the string be a name? Short, and its main words start with a capital or a digit."""
    w = re.findall(r"[^\W_][\w.'\u00b7&-]*", s)
    main = [x for x in w if x.lower() not in SMALL]
    return bool(main) and len(w) <= LONGEST and not s.rstrip().endswith("?") and all(x[0].isupper() or x[0].isdigit() or re.match(r"[a-z]\.|[a-z][A-Z]", x) for x in main)


def clean(s):
    return re.sub(r"[*_]{1,3}|[\U0001F000-\U0001FFFF\u2600-\u27BF\u2B50\u2B55]", "", s).strip(" \t.,;:\"")


def after(rest, nm):
    """The names behind a label: the bold ones, or else the capitalized pieces of the first sentence."""
    bold = [clean(CUT.sub("", a or b)) for a, b in BOLD.findall(rest)]
    if not bold:
        r = re.sub(r"\([^)]*\)", "", STOP.split(re.sub(r"\b(St|Dr|Mt|Co|Inc)\. ", "\\1\u2024 ", rest))[0]).replace("\u2024", ".")
        bold = [clean(re.sub(r"\s+\u2014.*$", "", r))]
        if not bold[0] or (not SPLIT.search(bold[0]) and not looks(bold[0])):
            return []
    out = [x for b in bold if b for x in nm.many(b)]
    return [(p, r) for p, r in out if isinstance(r, tuple) or (r is None and looks(p))]


def entries(text, nm):
    """-> ([(piece, result)] in order, how the answer was read)"""
    t = LINK.sub(lambda m: m.group(1) or " ", (text or "").translate(PLAIN))
    out, parent, skip = [], None, False
    ls = t.splitlines()
    for i, line in enumerate(ls):
        if not line.strip() or re.fullmatch(r"[\s|:\-=*_#]+", line):
            continue
        if line.count("|") >= 2:                                            # a row of a table; the row above the rule is its heading
            if i + 1 < len(ls) and re.fullmatch(r"\s*\|?[\s|:\-]+\|?\s*", ls[i + 1]) and "-" in ls[i + 1]:
                continue
            for cell in [clean(re.sub(r"\([^)]*\)", "", c)) for c in line.strip().strip("|").split("|")][:2]:
                got = [(p, r) for p, r in nm.many(cell) if isinstance(r, tuple) or (r is None and looks(p))] if cell else []
                out += got if not skip else []
                if any(isinstance(r, tuple) for _, r in got):
                    break
            continue
        m, h = ITEM.match(line), HEAD.match(line)
        body = line[h.end():] if h else line
        n = ITEM.match(body)
        num = bool(n and n.group(3))
        if h or (num and WHOLE_BOLD.match(body)) or (not m and OPENS_BOLD.match(line)):
            kind, indent = "head", 0
        elif m:
            kind, indent = ("number" if num else "bullet"), len(m.group(1).expandtabs(4))
        else:
            continue                                                        # running text
        if parent and ((kind == "bullet" and (parent[0] in ("head", "number") or indent > parent[1])) or (kind == "number" and indent > parent[1])):
            continue                                                        # a line under a brand
        s = body[n.end():] if n else body
        if n and n.group(3) and n.group(3).lstrip().startswith(("**", "__")):
            s = "**" + s
        plain = clean(CUT.sub("", s))
        if kind == "head":
            skip = bool(AVOID.search(s))
        if skip or AVOID.search(plain):
            parent = None
            continue
        first = BOLD.match(s.strip())
        lead = clean(CUT.sub("", first.group(1) or first.group(2))) if first else plain
        if first and re.match(r"\s*(?:,|/|&|\+|and\b|or\b)\s*(?:and\s+|or\s+)?(?:\*\*|__)", s.strip()[first.end():]):
            lead = plain                                                    # "**A**, **B** or **C**: ..."
        end = STOP.search(re.sub(r"\b(St|Dr|Mt|Mrs|Mr)\.", r"\1_", lead))
        lead = lead[:end.start()] if end and key(lead) not in nm.brand else lead
        got = nm.many(lead) if lead else []
        hit = [(p, r) for p, r in got if isinstance(r, tuple)]
        new = [(p, r) for p, r in got if r is None and looks(p)]
        if hit:
            out += hit + new
            parent = (kind, indent)
            continue
        parent = None
        rest = s.strip()[first.end():] if first else (CUT.search(s).group(0) if CUT.search(s) else "")
        label = re.match(r"\s*[:\u2014]|\s+-\s", rest) or (first and (first.group(1) or first.group(2)).rstrip().endswith(":"))
        out += new + (after(rest.lstrip(" :\u2014-"), nm) if label else [])
    if any(isinstance(r, tuple) for _, r in out):
        return out, "entries"
    bold = [x for a, b in BOLD.findall(t) for x in nm.many(clean(CUT.sub("", a or b)))]
    if any(isinstance(r, tuple) for _, r in bold):
        return [(p, r) for p, r in bold if isinstance(r, tuple) or (r is None and looks(p))], "bold"
    u = bare(t)
    return out + [(b, (b, on)) for b, on, rx in nm.any if rx.search(u)], "text"


def recommended(text, nm):
    """-> (listed brands, unlisted brands, unknown strings, how it was read). Each counts once."""
    got, how = entries(text, nm)
    L, U, X = [], [], []
    for p, r in got:
        if r is None:
            X.append(p)
        elif r != "no":
            (L if r[1] else U).append(r[0])
    return list(dict.fromkeys(L)), list(dict.fromkeys(U)), list({key(x): x for x in X}.values()), how


def load(folder, categories):
    """{category: Names}"""
    def rows(f):
        d = defaultdict(list)
        p = folder / f
        for r in csv.DictReader(p.read_text(encoding="utf-8").splitlines()) if p.exists() else []:
            d[r["category"]].append(r)
        return d
    a, b, c = rows("listed_v0_93.csv"), rows("others_v0_93.csv"), rows("not_brands_v0_93.csv")
    pairs = lambda rs: [(r["brand"], r["name"]) for r in rs]
    return {k: Names(pairs(a[k]), pairs(b[k]), [r["name"] for r in c[k] + c["ALL"]], [r["name"] for r in b[k] if r["exact"] == "1"],
                     [r["name"] for r in a[k] if r["case"] == "cs"]) for k in categories}

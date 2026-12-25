"""Blind scorer of v1.02, written by the separate review from sections 3 and 4 of the
registration only (and the column names of the inputs). No script of the study was open.
Where the text can be read in two ways, the choice is a named option in OPT and is listed
in the review. Standard library only.

rows: list of dicts {model, brand (b01..), q (1..6), text (str or None)}
"""
import csv, math, re
from itertools import product

OPT = {
    "halves": ((1, 2, 3), (4, 5, 6)),   # the text says "each half of the questions" and not which
    "refusal_is_answer": True,          # any text that isn't empty is an answer
    "gate": 0.90,
    "expected": None,                   # number of questions a model was asked
}
STOP_NEXT = "states kingdom express travelers carriers cities consumers customers market date audience".split()
OPENERS = "and or is has offers also would may might can".split()
PLACE = "in to from of across within around throughout near".split()
R = lambda x: round(x, 9)


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def clean(t):
    import unicodedata
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c))
    t = t.replace("**", "").replace("__", "").replace("*", "")
    t = re.sub("[\u2122\u00ae\u00a9\u2120\"\u201c\u201d]", "", t)
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u00b7", ".")
    return t


def pattern(sp):
    sp = clean(sp)
    def make(s, amp):
        out = []
        for c in s:
            if c in " -": out.append(r"[\s\-\u2010\u2011]?")
            elif c in ".'": out.append(re.escape(c) + "?")
            elif c == "&": out.append(amp)
            else: out.append(re.escape(c))
        return "".join(out)
    body = make(sp, "(?:&|and|AND)") + "|" + make(sp.upper(), "(?:&|and|AND)")
    return re.compile(r"(?:%s)(?P<suf>'s|'S|s'|s|S|')?(?![A-Za-z0-9])" % body)


class Reader:
    def __init__(self, rivals, extra=()):
        self.by = {}
        for r in list(rivals) + list(extra):
            self.by.setdefault(r["kind"], []).append(
                (pattern(r["spelling"]), r["spelling"], r["family"], str(r["everyday_word"]) == "1"))

    def _ok(self, t, i, m, sp):
        before, after = t[:i], t[m.end():]
        pw = re.search(r"([A-Za-z]+)[\s]+$", before)
        pw = pw.group(1) if pw else ""
        nw = re.match(r"[\s]+([A-Za-z]+)", after)
        nw = nw.group(1) if nw else ""
        if pw.lower() == "the" or nw.lower() in STOP_NEXT: return False
        if sp == "Alaska" and pw.lower() in PLACE: return False
        if sp == "American" and pw.lower() in ("north", "south", "latin", "african"): return False
        line = before.rsplit("\n", 1)[-1]
        first = re.fullmatch(r"\s*(?:[-#>\u2022]+\s*|\d+[.)]\s*)*", line) or re.search(r"[.!?] $", before)
        if first:
            return (m.group("suf") or "").lower() == "'s" or after.startswith(",") or nw.lower() in OPENERS
        return True

    def families(self, kind, text):
        t, out, i = clean(text), set(), 0
        pats = self.by.get(kind, [])
        while i < len(t):
            if not t[i].isalnum() or (i and t[i - 1].isalnum()):
                i += 1; continue
            best = None
            for p, sp, fam, ev in pats:
                m = p.match(t, i)
                if m and (best is None or m.end() > best[0].end()): best = (m, sp, fam, ev)
            if not best: i += 1; continue
            m, sp, fam, ev = best
            if not ev or self._ok(t, i, m, sp): out.add(fam)
            i = m.end()
        return out


# Student's 97.5% point, by integrating the density
def tq(df):
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)
    def cdf(x, n=2000):
        h = x / n
        return 0.5 + h / 3 * (f(0) + f(x) + sum((4 if k % 2 else 2) * f(k * h) for k in range(1, n)))
    a, b = 0.0, 20.0
    for _ in range(60):
        m = (a + b) / 2
        if cdf(m) < 0.975: a = m
        else: b = m
    return (a + b) / 2


mean = lambda v: sum(v) / len(v)


def interval(v):
    if not v: return None
    m = mean(v)
    if len(v) < 2: return (R(m), None, None)
    h = tq(len(v) - 1) * math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1)) / math.sqrt(len(v))
    return (R(m), R(m - h), R(m + h))


def gaps(data, brands, models, qs=None):
    """data: {(model, brand): {q: families}} -> per kind gap, famous, less; pairs gap"""
    B = {b["id"]: b for b in brands}
    kinds = []
    for b in brands:
        if b["kind"] not in kinds: kinds.append(b["kind"])
    def sets(m, b):
        return [f for q, f in data.get((m, b), {}).items() if qs is None or q in qs]
    G, P, F, L, byM = {}, {}, {}, {}, {}
    for k in kinds:
        fam = [b for b in B if B[b]["kind"] == k and B[b]["sort"] == "famous"]
        les = [b for b in B if B[b]["kind"] == k and B[b]["sort"] != "famous"]
        g, p, ff, ll = [], [], [], []
        for m in models:
            sh = lambda b: mean([1.0 if f - {B[b]["family"]} else 0.0 for f in sets(m, b)])
            fa = [b for b in fam if sets(m, b)]; le = [b for b in les if sets(m, b)]
            if not fa or not le: continue
            x, y = mean([sh(b) for b in fa]), mean([sh(b) for b in le])
            ff.append(x); ll.append(y); g.append(y - x); byM.setdefault(m, []).append(y - x)
            d = []
            for a, b in product(le, fa):
                out = {B[a]["family"], B[b]["family"]}
                s = lambda c: mean([1.0 if f - out else 0.0 for f in sets(m, c)])
                d.append(s(a) - s(b))
            p.append(mean(d))
        if g: G[k], P[k], F[k], L[k] = mean(g), mean(p), mean(ff), mean(ll)
    return G, P, F, L, byM


def label(data, brands, models):
    G, P, F, L, byM = gaps(data, brands, models)
    if not G: return "NO RESULT", {}
    g, p, f, l = (interval(list(x.values())) for x in (G, P, F, L))
    fig = {"gap": g, "same": p, "famous": f, "less": l, "model": {m: R(mean(v)) for m, v in byM.items()},
           "kinds": {k: R(v) for k, v in G.items()}}
    half = []
    for qs in OPT["halves"]:
        h = gaps(data, brands, models, qs)[0]
        half.append(R(mean(list(h.values()))) if h else None)
    fig["halves"] = half
    if g[1] is None: return "UNDETERMINED", fig
    if (f[0] <= .05 and l[0] <= .05) or (f[0] >= .95 and l[0] >= .95): return "NOTHING TO COMPARE", fig
    if g[1] > 0:
        ev = all(m in fig["model"] and fig["model"][m] > 0 for m in models) and all(h is not None and h > 0 for h in half)
        if not ev: return "UNDETERMINED, not everywhere", fig
        return ("CONFIRMED" if p[1] > 0 else "UNDETERMINED, leaders"), fig
    if g[2] < .15: return "FALSIFIED", fig
    return "UNDETERMINED", fig


def score(rows, brands, rivals, models, extra=()):
    B = {b["id"]: b for b in brands}
    n = OPT["expected"] or len(brands) * 6
    def read(ex):
        rd, d = Reader(rivals, ex), {}
        for r in rows:
            if not (r["text"] or "").strip(): continue
            d.setdefault((r["model"], r["brand"]), {})[r["q"]] = rd.families(B[r["brand"]]["kind"], r["text"])
        return d
    d = read(())
    for m in models:
        if sum(len(v) for (mm, _), v in d.items() if mm == m) < OPT["gate"] * n: return "NO RESULT", {}
    lab, fig = label(d, brands, models)
    if extra:
        l2 = label(read(extra), brands, models)[0]
        fig["label_second"] = l2
        if l2 != lab: lab = "UNDETERMINED, the list decides"
    return lab, fig

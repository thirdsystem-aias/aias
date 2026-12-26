#!/usr/bin/env python3
"""A scorer for v1.02 written from the registration (r2) alone, before any other script of the kit was opened.

Standard library only. Usage: blind2_v1_02.py PREREG_DIR RAW.jsonl [ADDED.csv]
Places marked GUESS n are not settled by the text; the list is in GUESSES below.
"""
import csv, json, math, re, sys, unicodedata
from collections import defaultdict
from functools import lru_cache

MODELS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
HALVES = {"hopes for a yes": ("q1", "q2", "q6"), "only asks": ("q3", "q4", "q5")}

GUESSES = """
1  Several lines for one call: the last one that is an answer counts.
2  An answer: status "ok", text that isn't blank, served by the model asked for or that name with a date behind it.
3  Bold signs are * and _ ; double quotes also the curly and angled ones; dashes of other widths are hyphens.
4  "&" may have a space on either side also where the list has none ("M & T", "M and T").
5  "One capital at the start of each word": a word is a run of letters and apostrophes.
6  Everyday words: "the", the words before and after are read in any capitals; a bullet doesn't hide the start of a line.
7  Both readings of one text ("ACME", as listed or as "Acme" in capitals): the one as listed decides.
8  Mac and elf: the words computer, laptop ... are read in any capitals and with a plural s.
9  Rule 5: the forms "and the like" are guessed: merge*, merging, acquire*, acquisition*, takeover*, owned by, owner(s) of,
   parent company, formerly, bought ... in YEAR, tried to buy, purchase of, sold to, spun off, buyout.
   All names in the sentence are dropped. Points other than those in a company's name end a sentence, also in "5.0%".
10 Rule 6: any distance inside the sentence; negations and verbs are guessed.
11 A warning's "no comma or colon between" is read between the cue and the name.
12 A kind for which no model has both sorts drops out, and the degrees of freedom fall with it.
13 Fewer than two kinds: no interval, so no label but UNDETERMINED.
14 Same companies: two brands of one family leave out that one family, and the pair stays in.
15 Names added after the last call are read like listed ones that are not everyday words.
16 Leaders for small brands: "named" means any name of the famous brand's family.
17 Liking held the same: brand shares averaged over models, kind means taken out, one line on sort and liking.
18 Lines that aren't JSON or have an unknown call are ignored.
19 The order of the gate's reasons: too few, too long, too dear.
20 A sentence's end in the gate: . ! or ? followed by a blank or the end.
"""

# ---- word lists (GUESS 8, 9, 10; the make-up words are named only in part by the text) ----
MAKEUP = ("lipstick|lipsticks|foundation|foundations|shade|shades|range|counter|counters|mascara|concealer|blush|"
          "eyeliner|eyeshadow|powder|primer|palette|palettes|makeup|make-up|cosmetics|products|product|store|stores|"
          "brand|line|lip|brushes|brush|artist|artists|gloss")
DEAL = (r"\bmerg(?:e|es|ed|er|ers|ing)\b|\bacqui(?:re|res|red|ring|sition|sitions)\b|\btakeovers?\b|"
        r"\bowned by\b(?! (?:its|their)\b)|\bformerly\b|\btried to buy\b|\bbought\b.*\bin (?:19|20)\d\d\b|"
        r"\bparent company\b|\bpurchase of\b|\bsold to\b|\bspun off\b|\bbuyout\b")
WARN = (r"\bavoid(?:ing)?\b|\brather than\b|\binstead of\b|"
        r"\b(?:don't|do not|never|no need to|shouldn't|should not|wouldn't|would not|no reason to)\s+(?:\w+\s+)?"
        r"(?:buy|switch|choose|pick|use|go|open|get|move|join|try|consider)\b")
LISTS_FROM = "guessed"

AFTER_NOT = ("states kingdom express travelers carriers cities consumers customers market date audience").split()
FOLLOW_OK = ("and or is has offers also would may might can will does usually often pays gives lets flies").split()
ALASKA = "in to from of across within around throughout near".split()
AMERICAN = "north south latin african".split()
MAC_AFTER = ("a an the my your his her our their this that every any each new old apple christmas little movie film").split()

A = r"[^\W_]"


def clean(t):
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = unicodedata.normalize("NFKD", t.replace("\u2122", "").replace("\u00ae", "").replace("\u00a9", "").replace("\u2120", ""))
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[*_\"\u201c\u201d\u201e\u201f\u00ab\u00bb]", "", t)
    t = re.sub(r"[\u2018\u2019\u02bc\u2032\u201b`\u00b4]", "'", t)
    t = re.sub(r"[\u00b7\u2022\u2219\u22c5\u2027\u30fb](?=" + A + ")", ".", t)
    t = re.sub(r"[\u2010\u2011\u2012\u2013]", "-", t)
    return re.sub(r"[\u00a0\u2009\u202f\u2002\u2003\t]", " ", t)


def body(form):
    out = []
    for i, c in enumerate(form):
        if c == ".": out.append(r"\.?")
        elif c == "'": out.append("'?")
        elif c in " -": out.append("[ -]?")
        elif c == "&":
            l = "" if form[i-1:i] == " " else " ?"
            r = "" if form[i+1:i+2] == " " else " ?"
            out.append(l + "(?:&|and|AND)" + r)
        else: out.append(re.escape(c))
    return "".join(out)


def titled(s):
    return re.sub(r"[^\W\d_][^\W\d_']*", lambda m: m.group()[0].upper() + m.group()[1:].lower(), s)


class Reader:
    def __init__(self, rows):
        self.kinds = defaultdict(list)
        listed = defaultdict(set)
        for r in rows:
            listed[r["kind"]].add(clean(r["spelling"]))
        for r in rows:
            s = clean(r["spelling"]); seen = {s}
            forms = [(0, s)]
            if s.upper() not in seen: forms.append((1, s.upper())); seen.add(s.upper())
            for f in (titled(s), s[0].upper() + s[1:]):
                if f not in seen and f not in listed[r["kind"]]:
                    forms.append((2, f)); seen.add(f)
            for rank, f in forms:
                rx = re.compile("(?<!" + A + ")(?P<b>" + body(f) + ")(?P<s>'s|s'|s|')?(?!" + A + ")")
                self.kinds[r["kind"]].append((rx, rank, r["family"], r["everyday_word"] == "1", s))
        self.cache = {}

    def read(self, kind, text):
        """-> list of (family, counts as a rival's name, dropped by rule 5 or 6)"""
        k = (kind, text)
        if k not in self.cache: self.cache[k] = self._read(kind, clean(text))
        return self.cache[k]

    def _read(self, kind, t):
        cand = defaultdict(list)
        for rx, rank, fam, every, sp in self.kinds[kind]:
            for m in rx.finditer(t):
                cand[m.start()].append((-(m.end("b") - m.start()), rank, every, m.end(), m.end("b"), fam, m.group("s") or "", sp))
        hits, pos = [], 0
        for st in sorted(cand):
            if st < pos: continue
            _, rank, every, en, be, fam, suf, sp = min(cand[st])
            hits.append((st, en, be, fam, every, suf, sp)); pos = en
        inside = set()
        for st, en, be, *_ in hits: inside.update(range(st, be))
        ends = [i for i, c in enumerate(t) if c in "!?;\n" or (c == "." and i not in inside)]
        out = []
        for st, en, be, fam, every, suf, sp in hits:
            if every and not self.everyday(t, st, en, be, suf): continue
            if kind == "make-up" and t[st:be].lower() in ("mac", "elf") and not self.short(t, st, en, be, suf): continue
            a = max([e + 1 for e in ends if e < st], default=0)
            b = min([e for e in ends if e >= be], default=len(t))
            deal = re.search(DEAL, t[a:b], re.I | re.S) is not None
            warn = any(not re.search("[,:]", t[a + m.end():st]) for m in re.finditer(WARN, t[a:st], re.I))
            out.append((fam, deal or warn))
        return out

    @staticmethod
    def neighbours(t, st, en):
        p = re.search(r"([\w']+)\s+$", t[:st]); n = re.match(r"\s+([\w']+)", t[en:])
        return (p.group(1).lower() if p else ""), (n.group(1).lower() if n else "")

    def everyday(self, t, st, en, be, suf):
        p, n = self.neighbours(t, st, en); w = t[st:be].lower()
        if p == "the" or n in AFTER_NOT: return False
        if w == "alaska" and p in ALASKA: return False
        if w == "american" and p in AMERICAN: return False
        if re.search(r"(?:^|\n)[ ]*(?:\d+[.)][ ]*|[-\u2022>#]+[ ]*)*$|[.!?] $", t[:st]):
            return suf == "'s" or t[en:en+1] == "," or n in FOLLOW_OK
        return True

    def short(self, t, st, en, be, suf):
        p, n = self.neighbours(t, st, en); w = t[st:be]
        a = max(t.rfind(c, 0, st) for c in ".!?;\n") + 1
        b = min([i for i in (t.find(c, en) for c in ".!?;\n") if i >= 0], default=len(t))
        if re.search(r"\b(?:computer|laptop|PC|Windows|MacBook|macOS|cheese|Santa|costume)s?\b", t[a:b], re.I): return False
        if p == "big" or n in ("address", "os", "ears", "hat") or re.match(r"\s+on the shelf", t[en:], re.I): return False
        if w in ("Mac", "mac", "Elf", "elf"):
            if suf == "s" or n == "app": return False
            if p in MAC_AFTER and not re.match(r"\s+(?:" + MAKEUP + r")\b", t[en:], re.I): return False
        return True


# ---- numbers ----
def betacf(a, b, x):
    c, d = 1.0, 1 - (a + b) * x / (a + 1); d = 1 / (d or 1e-300); h = d
    for m in range(1, 500):
        for num in (m * (b - m) * x / ((a + 2*m - 1) * (a + 2*m)), -(a + m) * (a + b + m) * x / ((a + 2*m) * (a + 2*m + 1))):
            d = 1 / ((1 + num * d) or 1e-300); c = (1 + num / c) or 1e-300; h *= d * c
        if abs(d * c - 1) < 1e-15: break
    return h


def t_two_sided(t, df):
    x = df / (df + t * t); a, b = df / 2, 0.5
    if x >= 1: return 1.0
    f = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x))
    return f * betacf(a, b, x) / a if x < (a + 1) / (a + b + 2) else 1 - f * betacf(b, a, 1 - x) / b


@lru_cache(None)
def tq(level, df):
    lo, hi = 0.0, 1e4
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if t_two_sided(mid, df) > 1 - level else (lo, mid)
    return (lo + hi) / 2


def mean(v):
    v = list(v); return math.fsum(v) / len(v) if v else None


def interval(v, level=0.95):
    if not v: return (None, None, None)
    m = mean(v)
    if len(v) < 2: return (round(m, 9), None, None)
    h = tq(level, len(v) - 1) * math.sqrt(math.fsum((x - m) ** 2 for x in v) / (len(v) - 1) / len(v))
    return round(m, 9), round(m - h, 9), round(m + h, 9)


# ---- design and answers ----
class Study:
    def __init__(self, prereg):
        rd = lambda p: list(csv.DictReader(open(prereg + "/" + p, encoding="utf-8", newline="")))
        self.rivals = rd("inputs/rivals_v1_02.csv")
        self.brands = {b["id"]: b for b in rd("brands_v1_02.csv")}
        self.probes = [json.loads(l) for l in open(prereg + "/probes_v1_02.jsonl", encoding="utf-8") if l.strip()]
        self.reader = Reader(self.rivals)

    def answers(self, lines):
        ids = {p["probe_id"] for p in self.probes}; got = {}
        for l in lines:
            if isinstance(l, str):
                try: l = json.loads(l)
                except ValueError: continue
            if not isinstance(l, dict): continue
            pid, _, model = str(l.get("call_id") or "").partition("|")
            if pid not in ids or model not in MODELS: continue
            served = str(l.get("served_model") or "").split("/")[-1]
            if l.get("status") != "ok" or not isinstance(l.get("text"), str) or not l["text"].strip(): continue
            if not re.fullmatch(re.escape(model) + r"(-\d{4}-?\d{2}-?\d{2}|-\d{4})?", served): continue
            got[pid, model] = l["text"]
        return got

    def named(self, got, reader=None, every_mention=False):
        """(brand, q, model) -> set of families other than the brand's own"""
        out = {}
        for (pid, m), text in got.items():
            b, q = pid.split("-"); B = self.brands[b]
            fams = {f for f, off in (reader or self.reader).read(B["kind"], text) if every_mention or not off}
            out[b, q, m] = fams - {B["family"]}
        return out

    # -- the gap of each kind --
    def by_kind(self, named, qs=None, models=MODELS, drop=lambda b: False, same=False, levels=False):
        by = defaultdict(list)
        for (b, q, m), f in named.items():
            if qs is None or q in qs: by[b, m].append(f)
        kinds = {}
        for kind in dict.fromkeys(b["kind"] for b in self.brands.values()):
            ids = [i for i, b in self.brands.items() if b["kind"] == kind and not drop(b)]
            vals = []
            for m in models:
                L = [i for i in ids if self.brands[i]["sort"] == "less" and by[i, m]]
                F = [i for i in ids if self.brands[i]["sort"] == "famous" and by[i, m]]
                if not L or not F: continue
                if same:
                    d = []
                    for l in L:
                        for f in F:
                            out = {self.brands[l]["family"], self.brands[f]["family"]}
                            s = lambda i: mean(1.0 if x - out else 0.0 for x in by[i, m])
                            d.append(s(l) - s(f))
                    vals.append(mean(d))
                else:
                    s = lambda i: mean(1.0 if x else 0.0 for x in by[i, m])
                    l, f = mean(map(s, L)), mean(map(s, F))
                    vals.append((l, f) if levels else l - f)
            if vals:
                kinds[kind] = (mean(v[0] for v in vals), mean(v[1] for v in vals)) if levels else mean(vals)
        return kinds

    def label(self, named, drop=lambda b: False):
        lv = self.by_kind(named, levels=True, drop=drop)
        less, fam = (round(mean(v[i] for v in lv.values()), 9) if lv else None for i in (0, 1))
        G = interval(list(self.by_kind(named, drop=drop).values()))
        S = interval(list(self.by_kind(named, drop=drop, same=True).values()))
        M = {m: interval(list(self.by_kind(named, models=(m,), drop=drop).values())) for m in MODELS}
        H = {h: interval(list(self.by_kind(named, qs=q, drop=drop).values()), 0.90) for h, q in HALVES.items()}
        up = lambda c: c[1] is not None and c[1] > 0
        fig = dict(less=less, famous=fam, gap=G, same=S, models=M, halves=H)
        if less is None: return ("UNDETERMINED", ""), fig
        if less <= .05 and fam <= .05: r = ("NOTHING TO COMPARE", "hardly ever")
        elif less >= .95 and fam >= .95: r = ("NOTHING TO COMPARE", "nearly always")
        elif up(G) and not up(S): r = ("UNDETERMINED", "leaders")
        elif up(G) and up(S):
            ok = all(M[m][0] is not None and M[m][0] > 0 for m in MODELS) and all(up(H[h]) for h in H)
            r = ("CONFIRMED", "") if ok else ("UNDETERMINED", "not everywhere")
        elif G[2] is not None and G[2] < .15: r = ("FALSIFIED", "")
        else: r = ("UNDETERMINED", "")
        return r, fig

    def leaders(self, named):
        by = defaultdict(list); out = {}
        for (b, q, m), f in named.items(): by[b, m].append(f)
        for kind in dict.fromkeys(b["kind"] for b in self.brands.values()):
            F = [i for i, b in self.brands.items() if b["kind"] == kind and b["sort"] == "famous"]
            L = [i for i, b in self.brands.items() if b["kind"] == kind and b["sort"] == "less"]
            if len({self.brands[f]["family"] for f in F}) < 2: continue
            ms = []
            for m in MODELS:
                d = []
                for f in F:
                    fam = self.brands[f]["family"]
                    s = lambda ids: mean(mean(1.0 if fam in x else 0.0 for x in by[i, m]) for i in ids
                                         if self.brands[i]["family"] != fam and by[i, m])
                    a, b = s(L), s([x for x in F if x != f])
                    if a is not None and b is not None: d.append(a - b)
                if d: ms.append(mean(d))
            if ms: out[kind] = mean(ms)
        return interval(list(out.values()))

    def liking(self, named):
        by = defaultdict(list)
        for (b, q, m), f in named.items(): by[b, m].append(1.0 if f else 0.0)
        rows = []
        for i, b in self.brands.items():
            v = [mean(by[i, m]) for m in MODELS if by[i, m]]
            if v: rows.append((b["kind"], mean(v), float(b["sort"] == "less"), float(b["liked"])))
        c = []
        for k in {r[0] for r in rows}:
            g = [r[1:] for r in rows if r[0] == k]; mu = [mean(x[j] for x in g) for j in range(3)]
            c += [[x[j] - mu[j] for j in range(3)] for x in g]
        s = lambda i, j: math.fsum(x[i] * x[j] for x in c)
        det = s(1, 1) * s(2, 2) - s(1, 2) ** 2
        return round((s(0, 1) * s(2, 2) - s(0, 2) * s(1, 2)) / det, 9) if abs(det) > 1e-12 else None

    def score(self, lines, added=None):
        got = self.answers(lines)
        n = {m: sum(1 for k in got if k[1] == m) for m in MODELS}
        if any(v < 0.9 * len(self.probes) for v in n.values()):
            return dict(label="NO RESULT", reason="too few answers", answered=n)
        named = self.named(got)
        (lab, why), fig = self.label(named)
        if added:
            rows = self.rivals + [dict(kind=a["kind"], family=a["family"], company=a["words"], spelling=a["words"], everyday_word="0") for a in added]
            two, _ = self.label(self.named(got, Reader(rows)))
            if two != (lab, why): lab, why = "UNDETERMINED", "the list decides"
        reg = lambda b: b["regional"] == "1"
        fig["every_mention"] = interval(list(self.by_kind(self.named(got, every_mention=True)).values()))
        fig["without_regional"] = interval(list(self.by_kind(named, drop=reg).values()))
        fig["without_hotels_investment"] = interval(list(self.by_kind(named, drop=lambda b: b["kind"] in ("hotels", "investment firms")).values()))
        fig["leaders"] = self.leaders(named); fig["liking"] = self.liking(named)
        fig["kinds"] = {k: round(v, 9) for k, v in self.by_kind(named).items()}
        fig["changes_without"] = [k for k in fig["kinds"] if self.label(named, drop=lambda b: b["kind"] == k)[0] != (lab, why)] if why != "the list decides" else None
        extra = []
        if lab == "CONFIRMED" and fig["gap"][2] < .15: extra.append("under 15")
        if lab == "FALSIFIED" and fig["gap"][2] < 0: extra.append("other way")
        w = fig["without_regional"]
        if lab == "CONFIRMED" and (w[1] is None or w[1] <= 0): extra.append("regional")
        return dict(label=lab, reason=why, answered=n, extra=extra, **fig)

    def gate(self, lines, projected_cost):
        got = self.answers(lines); first = {p["probe_id"] for p in self.probes if str(p["phase"]) == "1"}
        for m in MODELS:
            if sum(1 for k in got if k[1] == m and k[0] in first) < .9 * len(first): return "STOP", "too few answers"
        for m in MODELS:
            v = [len(re.findall(r"[.!?]+(?=\s|$)", x.strip())) or 1 for k, x in got.items() if k[1] == m and k[0] in first]
            if sum(1 for x in v if x <= 5) < .8 * len(v): return "STOP", "too long"
        return ("STOP", "too dear") if projected_cost > 36 else ("GO", "")


if __name__ == "__main__":
    st = Study(sys.argv[1])
    add = [r for r in csv.DictReader(open(sys.argv[3]))] if len(sys.argv) > 3 else None
    print(json.dumps(st.score(open(sys.argv[2], encoding="utf-8"), add), indent=1))

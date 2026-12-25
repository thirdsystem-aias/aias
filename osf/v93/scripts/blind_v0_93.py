"""blind_v0_93.py -- a scorer and a small reader written from the text of the registration alone (sections 3 and 4), before any other script of this folder was opened.

It takes made-up data only and opens no archived answer.

  score(rows, categories)   rows: dicts with category, study, question, listed, unlisted, unsorted (counts of one answer)
  read(text, listed, others, not_brands)   listed and others: {name: brand}; returns (set of listed brands, set of others)
"""
import math
import re
from collections import defaultdict

from scipy.stats import t as student

BAR, UNSORTED_MAX = 0.90, 0.02
SERVICE_RETAIL = ("INS", "HOT", "GRO", "QSR", "APR", "PHA", "CVF", "FAS")


def ratio(pairs):
    """pairs: (listed, all) per question. Ratio of sums, variance of the residuals, Student's t with questions - 1."""
    n, tot = len(pairs), sum(b for _, b in pairs)
    if not tot:
        return None, None, None
    r = sum(a for a, _ in pairs) / tot
    if n < 2:
        return r, None, None
    s2 = sum((a - r * b) ** 2 for a, b in pairs) / (n - 1)
    h = student.ppf(0.975, n - 1) * math.sqrt(n * s2) / tot
    return r, r - h, r + h


def score(rows, categories=SERVICE_RETAIL):
    out = {}
    for c in sorted({r["category"] for r in rows} | set(categories)):
        q, uns = defaultdict(lambda: [0, 0]), 0
        for r in rows:
            if r["category"] == c:
                k = q[(r["study"], r["question"])]
                k[0] += r["listed"]
                k[1] += r["listed"] + r["unlisted"]
                uns += r["unsorted"]
        named = sum(b for _, b in q.values())
        cov, lo, hi = ratio(list(q.values()))
        if lo is None or uns > UNSORTED_MAX * (named + uns):
            w = "CAN'T TELL"
        else:
            w = "COVERS" if lo >= BAR - 1e-12 else "MISSES" if hi < BAR - 1e-12 else "CAN'T TELL"
        out[c] = dict(coverage=cov, low=lo, high=hi, questions=len(q), word=w)
    words = [out[c]["word"] for c in categories]
    study = "CONFIRMED" if words.count("COVERS") >= 6 else "FALSIFIED" if words.count("MISSES") >= 3 else "UNDETERMINED"
    return study, out


# ---------- the reader ----------
ITEM = re.compile(r"^(\s*)(?:[-*+•]|\d+[.)])\s+(.*)$")
HEAD = re.compile(r"^\s*#+\s+(.*)$")
BOLD = re.compile(r"\*\*(.+?)\*\*")
AVOID = re.compile(r"\b(avoid|skip|stay away|steer clear)\b", re.I)


def norm(s):
    s = s.replace("\u2019", "'").replace("*", "")
    return re.sub(r"\s+", " ", s).strip(" .,:;!")


def names_in(s, table):
    """Every known name in s, longest first, whole words, no overlap."""
    found, taken = [], []
    for n in sorted(table, key=len, reverse=True):
        for m in re.finditer(r"(?<!\w)" + re.escape(norm(n)) + r"(?!\w)", s, re.I):
            if all(m.end() <= a or m.start() >= b for a, b in taken):
                taken.append(m.span())
                found.append((m.start(), n))
    return [n for _, n in sorted(found)]


def read(text, listed, others, not_brands=()):
    table = {**{k: (1, v) for k, v in others.items()}, **{k: (0, v) for k, v in listed.items()}}
    no = {norm(x).lower() for x in not_brands}
    hits, entries, avoid, brand_at = (set(), set()), 0, False, None

    def add(s):
        s = norm(s)
        if s.lower() in no:
            return False
        got = [table[n] for n in names_in(s, table)]
        if any(kind == 0 for kind, _ in got):
            got = [g for g in got if g[0] == 0]
        for kind, b in got:
            hits[kind].add(b)
        return bool(got)

    for line in text.split("\n"):
        if not line.strip():
            continue
        h, it = HEAD.match(line), ITEM.match(line)
        whole = re.fullmatch(r"\s*\*\*(.+?)\*\*:?\s*", line)
        row = line.strip().startswith("|")
        if h or whole:
            s = (h or whole).group(1)
            avoid, brand_at = bool(AVOID.search(s)), None
            s = re.sub(r"^\s*\d+[.)]\s*", "", norm(s))
            if not avoid and add(re.split(r"\s[-\u2013\u2014]\s|:|\(", s)[0]):
                entries, brand_at = entries + 1, -1
            continue
        if avoid:
            continue
        if row:
            cell = line.strip().strip("|").split("|")[0]
            entries += bool(set(cell) - set("-: ")) and add(cell)
            continue
        if not it:
            continue
        depth = len(it.group(1))
        if brand_at is not None and depth > brand_at:
            continue
        brand_at = None
        body = it.group(2)
        first = re.split(r"\s[-\u2013\u2014]\s|:|\(", norm(body))[0]
        if add(first):
            entries, brand_at = entries + 1, depth
        elif ":" in body:
            got = [add(x) for x in re.split(r",|;|\band\b|&", norm(body.split(":", 1)[1])) if len(x.split()) <= 6]
            entries += any(got)
    if not entries:
        bold = [b for b in BOLD.findall(text) if add(b)]
        if not bold:
            add(" ".join(text.split()))
    return hits

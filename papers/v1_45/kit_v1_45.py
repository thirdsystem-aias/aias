"""What the text programs of v1.45 and v1.46 share: rounding, reading the registration word for word, filling, and the limits of the site. The file is the same in both
studies but for the study's number. Written on December 25, 2026, before either study had a result."""
import json
import os
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

STUDY = "v1.45"
S_ = STUDY.replace(".", "_")
TAG = STUDY + "-prereg-r1"
HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AIAS_ROOT", HERE.parents[1]))
REG = ROOT / f"osf/methodology/{S_}/prereg/PRE_REGISTRATION_{S_}.md"
MINUS = "\u2212"
EMPLOYER = "Samsung"


def stop(why):
    raise SystemExit("REFUSED: " + why)


def rnd(x, n=0):
    return str(Decimal(repr(round(float(x), 9))).quantize(Decimal(1).scaleb(-n), ROUND_HALF_UP))


def safe(x, n=0, bars=()):
    """Rounded, with more decimals where rounding would hide on which side of a bar the value is."""
    x = round(float(x), 9)
    for k in range(n, n + 7):
        s = rnd(x, k)
        if all((float(s) > b) == (x > b) and (float(s) < b) == (x < b) for b in bars):
            break
    return (s.lstrip("-") if float(s) == 0 else s).replace("-", MINUS)


def pct(x, bars=()):
    return safe(100 * x, 0, bars) + "%"


def words(xs, last="and"):
    xs = list(xs)
    return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]


NUMBERS = "no one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen".split()


def count(n):
    return NUMBERS[n] if 0 <= n < len(NUMBERS) else str(n)


def of(k, n):
    """six of the eight, all eight, none of the eight"""
    return "all " + count(n) if k == n else ("none" if k == 0 else count(k)) + " of the " + count(n)


def cap(s):
    return s[:1].upper() + s[1:]


def words(xs):
    return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def flat(s):
    return " ".join(s.split())


def section(t, start, end="\n## "):
    i = t.index(start)
    j = t.find(end, i + 5)
    return t[i:j if j > 0 else len(t)]


def one(pattern, text):
    m = re.search(pattern, text, re.S)
    if not m:
        stop("the registration no longer has the sentence for: " + pattern[:60])
    return flat(m.group(1))


def no_pointer(s):
    """Without "(section 6)" and "(line 2)", which point into the registration and would mislead in another text."""
    return re.sub(r" \((?:section \d+(?:, line \d+)?|line \d+)\)", "", s)


def group(t):
    """What the section on the group of studies asks of every text that quotes the result."""
    s = section(t, "One of a group of studies")
    return {"GROUP_N": one(r"we began a group of (\w+) studies that make no new calls", s), "GROUP_FOLDER": one(r"https://osf\.io/ec6wh, folder `([^`]+)`", s),
            "GROUP_FALSE_YES": no_pointer(one(r"(In made-up answers where there is nothing to find, this study says yes in .+?)\. The register", s) + "."),
            "GROUP_SHARED": one(r"(Studies that share answers also share their accidents: .+?)\n", s)}


def declared(t, names):
    """The declarations of the registration, word for word."""
    s = section(t, "Declarations")
    return "\n\n".join("**" + n + ".** " + one(r"\*\*" + re.escape(n) + r"\.\*\* (.+?)(?=\n\n|\s\*\*[A-Z][^*]+\.\*\* |\Z)", s) for n in names)


class Values:
    """.val holds what is printed, .prov where it comes from."""

    def __init__(self):
        self.val, self.prov = {}, {}

    def set(self, k, value, printed, source):
        self.val[k] = str(printed)
        self.prov[k] = {"value": value, "printed": str(printed), "source": source}


def fill(text, res):
    used = set()

    def put(m):
        used.add(m.group(1))
        return res.val[m.group(1)]
    out = re.sub(r"\{\{(\w+)\}\}", put, text)
    if "{{" in out:
        stop("a number is open: " + out[out.index("{{"):][:60])
    return out, used


def expand(text, blocks):
    """{{>name}} is a block of text. An empty block takes its paragraph with it."""
    for _ in range(3):
        text = re.sub(r"\{\{>(\w+)\}\}", lambda m: blocks[m.group(1)], text)
    text = re.sub(r"(?<=\S) {2,}(?=\S)", " ", text)
    return re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+\n", "\n", text))


def curly(s):
    return re.sub(r'"([^"]*)"', "\u201c\\1\u201d", s).replace("'", "\u2019")


def read(folder, name, released):
    """The scorer's file. Made-up results are read without released, real ones only with it."""
    d = Path(folder).resolve()
    madeup = (d / "MADE_UP").exists()
    if madeup == bool(released):
        stop("made-up results are read without --released, and real ones only with it, once the result may be read")
    f = d / name
    return madeup, json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def site_limits(e):
    """The limits of the site's own tests (tests/unit/plain.test.ts)."""
    p = e["plain.json"][STUDY]
    s = re.split(r"(?<=[.?!])\s+(?=[A-Z])", p["short"])
    n = len(p["short"].split()), max(len(x.split()) for x in s)
    if not (60 < len(p["found"]) <= 160 and 2 <= len(s) <= 11 and n[0] <= 258 and n[1] <= 45):
        stop(f"the site's limits: found {len(p['found'])}, sentences {len(s)}, words {n[0]}, longest {n[1]}")
    if re.search("['\"]", p["found"] + p["short"]) or re.search(EMPLOYER + r"|\{\{", json.dumps(e, ensure_ascii=False)):
        stop("a straight quote, an open number or the employer's name")

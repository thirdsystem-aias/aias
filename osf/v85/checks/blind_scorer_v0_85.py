"""blind_scorer_v0_85.py -- the separate review's scorer. Its first version was written from the registration's text and the formats of the
files in prereg/ before any script of the study was opened, and frozen (SHA-256 in DEVIATIONS.md, Entry 1). This version differs from it in the
five places where the text was unclear and was then made clear (marked CLEAR), one error of its own (marked FIXED), and the command line.
Usage: blind_scorer_v0_85.py STUDY_FOLDER, after the study's own score: compares and ends with 1 if anything differs.
score(P, answers, people): P = folder prereg, answers = {(model, probe_id): text or None}, people = {unit: score}."""
import csv, json, math, os, re, unicodedata
from collections import defaultdict
from scipy import stats

SEPS = set(",;/|\n")
SMALL = set("the a an of for in on at to by with from is are it its it's would be i d my your you as my this that one brand brands name names "
            "choose recommend recommended choice pick go best answer none no nothing comes mind company chain car airline hotel hotels store s "
            "any don t know not sure if".split())


JOINS = []


def clean(t):
    t = re.sub(r"[\u2070-\u209c\u00b9\u00b2\u00b3\u2122\u00ae\u2120\u00a9]", " ", t)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"https?://[^\s\u2014\u2013,|)]*", " ", t)
    return t


def stream(t):
    """list of (word, raw) and (None, sep)"""
    out, i = [], 0
    t = "".join(c for c in unicodedata.normalize("NFKD", clean(t)) if not unicodedata.combining(c))
    for m in re.finditer(r"[^\W_]+|\n|[^\w\s]|_", t):
        x = m.group()
        if re.fullmatch(r"[^\W_]+", x):
            w = x.casefold()
            out.append((w, x))
        elif x == "&":      # CLEAR: "&" cuts only between spaces, so H&M stays whole
            loose = t[m.start() - 1:m.start()].isspace() and t[m.end():m.end() + 1].isspace()
            out.append(("and", "&" if loose else "+"))
        elif x in SEPS:
            out.append((None, x))
        elif x == ".":
            before = re.search(r"[a-z]{3}$", t[:m.start()])      # CLEAR: three small letters, so "Jr." and "T.J." cut nothing
            after = m.end() == len(t) or t[m.end()].isspace()
            if before and after:
                out.append((None, "."))
    return out


def brands(text, spell, joins=()):      # FIXED in clean(): an address ended only at a space and took a table's bar with it
    """names in order, one a piece; 'other' for a brand outside the list"""
    st = stream(text)
    nwords = sum(1 for w, _ in st if w)
    long_ = nwords > 12
    keys = sorted(spell, key=lambda k: -len(k))
    hit, i = {}, 0
    # find every spelling with its span; separators may stand inside a name that holds one of them
    def match(k, i):
        j, n = i, 0
        while n < len(k):
            if j >= len(st):
                return None
            w, raw = st[j]
            if w is None:
                if n == 0 or raw not in "/.":
                    return None
                if raw == "/" and spell[k] != "Checkers/Rally's":
                    return None
                if raw == "." and len(k[n - 1]) > 2:      # initials and Jr. only
                    return None
                j += 1
                continue
            if w != k[n]:
                return None
            j += 1; n += 1
        return j
    pieces, cur, first = [], [], None
    i = 0
    while i < len(st):
        w, raw = st[i]
        if w is None:
            pieces.append((cur, first)); cur, first = [], None; i += 1; continue
        done = False
        for k in keys:
            if k[0] != w:
                continue
            j = match(k, i)
            if j and (not long_ or any(c.isupper() for _, r in st[i:j] for c in (r or ""))):
                if first is None:
                    first = spell[k]
                cur += [x for x, _ in st[i:j] if x]
                i = j; done = True
                break
        if done:
            continue
        if w in ("and", "or") and raw != "+":
            pieces.append((cur, first)); cur, first = [], None; i += 1; continue
        cur.append(w); i += 1
    pieces.append((cur, first))
    out = []
    for words, b in pieces:
        if b:
            out.append(b)
        elif not long_ and any(x not in SMALL and not x.isdigit() for x in words):
            out.append("other: " + " ".join(words))
    return out


def jack(vals):
    """vals = [(kind, v)] -> mean, lo, hi, leaving out one category at a time"""
    ks = sorted({k for k, _ in vals})
    m = sum(v for _, v in vals) / len(vals)
    g = len(ks)
    lo = [(lambda z: sum(z) / len(z))([v for k, v in vals if k != q]) for q in ks]
    c = sum(lo) / g
    se = math.sqrt((g - 1) / g * sum((x - c) ** 2 for x in lo))
    h = stats.t.ppf(.975, g - 1) * se
    return m, m - h, m + h


def diffjack(vals):
    """vals = [(kind, group 1/0, v)], mean of group 1 less group 0"""
    ks = sorted({k for k, _, _ in vals})
    def d(z):
        a = [v for _, g, v in z if g]; b = [v for _, g, v in z if not g]
        return sum(a) / len(a) - sum(b) / len(b)
    m = d(vals); g = len(ks)
    lo = [d([z for z in vals if z[0] != q]) for q in ks]
    c = sum(lo) / g
    h = stats.t.ppf(.975, g - 1) * math.sqrt((g - 1) / g * sum((x - c) ** 2 for x in lo))
    return m, m - h, m + h


def places(v):
    return list(stats.rankdata(v) / len(v))      # CLEAR: places are divided by the number of lines


def score(P, answers, people):
    rd = lambda f: list(csv.DictReader(open(os.path.join(P, f), encoding="utf-8")))
    lines = rd("lines_v0_85.csv"); assets = rd("assets_v0_85.csv")
    spell = defaultdict(dict)
    for r in rd("spellings_v0_85.csv"):
        spell[r["kind"]][tuple(r["spelling"].split())] = r["brand"]
    for r in JOINS:
        spell[r["kind"]][tuple(r["spelling"].split())] = r["brand"]
    rate = {(r["kind"], r["brand"]): float(r["naming_rate"]) for r in rd("inputs/naming_v0_85.csv")}
    probes = [json.loads(l) for l in open(os.path.join(P, "probes_v0_85.jsonl"), encoding="utf-8")]
    models = sorted({m for m, _ in answers})
    got = defaultdict(list)                       # (model, unit) -> lists of names
    mn = defaultdict(lambda: [0, 0]); seen = defaultdict(int)
    for p in probes:
        for m in models:
            t = answers.get((m, p["probe_id"]))
            if t is None or not t.strip():
                continue
            seen[m] += 1
            b = brands(t, spell[p["kind"]])
            got[m, p["arm"], p["unit"]].append(b)
            if p["arm"] in "MN":
                mn[m][0] += 1; mn[m][1] += bool(b)
    few = any(seen[m] < .9 * len(probes) or mn[m][1] < .8 * mn[m][0] for m in models)
    def share(arm, unit, brand, only=None):
        s = []
        for m in ([only] if only else models):
            a = got.get((m, arm, unit))
            if a:
                s.append(sum(1 for b in a if b and b[0] == brand) / len(a))
        return sum(s) / len(s) if s else None
    kinds = []
    for l in lines:
        if l["kind"] not in kinds: kinds.append(l["kind"])
    R = {"few": few, "lines": {}}
    leader = {}
    for k in kinds:
        bs = {b[0] for m in models for b in got.get((m, "N", k), []) if b} or {""}      # CLEAR: the leader can be outside the list
        leader[k] = sorted(bs, key=lambda b: (-round(share("N", k, b) or 0, 12), -rate.get((k, b), 0), b))[0]
    lift, owner_vs, chk = [], [], []
    for l in lines:
        own = share("M", l["unit"], l["brand"])
        oth = [share("M", o["unit"], l["brand"]) for o in lines if o["kind"] == l["kind"] and o is not l]
        oth = [x for x in oth if x is not None]
        if own is None: continue
        v = own - sum(oth) / len(oth)
        R["lines"][l["unit"]] = v
        lift.append((l["kind"], v)); chk.append((l["kind"], l["can_be_checked"] == "1", v))
        if l["brand"] != leader[l["kind"]]:
            owner_vs.append((l["kind"], share("M", l["unit"], leader[l["kind"]]) - own))
    m, lo, hi = jack(lift)
    R["main"] = (m, lo, hi)
    R["label"] = ("UNDETERMINED" if few else "CONFIRMED" if m >= .10 - 1e-12 and lo > 0 else "FALSIFIED" if hi < .10 else "UNDETERMINED")
    a = jack(owner_vs); R["leader"] = leader; R["owner_leader"] = a
    R["owner_leader_label"] = "LEADER AHEAD" if a[1] > 0 else "OWNER AHEAD" if a[2] < 0 else "CAN'T TELL"
    a = diffjack(chk); R["check"] = a
    R["check_label"] = "CHECKABLE CLAIMS LEAD MORE" if a[1] > 0 else "MOODS LEAD MORE" if a[2] < 0 else "CAN'T TELL"
    x, y, z = [], [], []
    for k in kinds:
        u = [l for l in lines if l["kind"] == k and l["unit"] in R["lines"]]
        for tgt, vals in ((x, [people[l["unit"]] for l in u]), (y, [R["lines"][l["unit"]] for l in u]), (z, [float(l["naming_rate"]) for l in u])):
            r = places([round(v, 12) for v in vals]); c = sum(r) / len(r)
            tgt += [q - c for q in r]
    c = lambda a, b: sum(p * q for p, q in zip(a, b)) / math.sqrt(sum(p * p for p in a) * sum(q * q for q in b))
    rxy, rxz, ryz = c(x, y), c(x, z), c(y, z)
    r = (rxy - rxz * ryz) / math.sqrt((1 - rxz ** 2) * (1 - ryz ** 2))
    df = len(x) - len(kinds) - 2
    h = 1.959964 / math.sqrt(df - 1)
    f = math.atanh(r); R["known"] = (r, math.tanh(f - h), math.tanh(f + h))
    R["known_label"] = "BETTER KNOWN LINES LEAD MORE" if R["known"][1] > 0 else "LITTLE OR NO LINK" if R["known"][2] < .30 else "CAN'T TELL"
    R["fame"], R["unique"], R["romaniuk"] = {}, {}, {}
    for s in assets:
        if not s["owner"]: continue
        f_, al, n_o, n_b, links = [], [], 0, 0, 0
        for q in models:
            A = got.get((q, "F", s["asset"]), [])
            if A: f_.append(sum(s["owner"] in b for b in A) / len(A))
            for b in A:
                b = [w for i, w in enumerate(b) if w not in b[:i]]
                n_b += bool(b); n_o += b == [s["owner"]]; links += len(b); al.append(s["owner"] in b)
        R["fame"][s["asset"]] = sum(f_) / len(f_) if f_ else None
        R["unique"][s["asset"]] = n_o / n_b if n_b else None
        R["romaniuk"][s["asset"]] = sum(al) / links if links else None
    R["parsed"] = {f"{q}|{a}|{u}": v for (q, a, u), v in got.items()}
    return R


def main(study):
    import sys
    sys.path.insert(0, os.path.join(study, "checks"))
    from pathlib import Path
    from second_scorer_v0_85 import people_of, served          # only the table of people's scores and which model answered
    a = {}
    for x in open(os.path.join(study, "data/v85_raw.jsonl"), encoding="utf-8"):
        r = json.loads(x)
        if r["status"] == "ok" and r["text"].strip() and served(r):
            a.setdefault((r["model_requested"], r["probe_id"]), r["text"])
    j = os.path.join(study, "data/joins_v0_85.csv")
    if os.path.exists(j):
        JOINS.extend(csv.DictReader(open(j, encoding="utf-8")))
    R = score(os.path.join(study, "prereg"), a, people_of(Path(study)))
    v = json.load(open(os.path.join(study, "data/v85_verdicts.json"), encoding="utf-8"))
    bad = ["label"] if v["label"] != R["label"] else []
    if not v["why"]:
        bad += [k for k, q in (("leader", "owner_leader_label"), ("checkable", "check_label"), ("link", "known_label")) if v[k] != R[q]]
        bad += [k for k, q in (("lift", "main"), ("leader_less_owner", "owner_leader"), ("checkable_less_other", "check"), ("known_to_people_and_lift", "known")) if max(abs(x - y) for x, y in zip(v[k], R[q])) > 1e-4]
        bad += [x["unit"] for x in v["assets"] if x["owner"] and abs(x["fame"] - (R["fame"][x["unit"]] or 0)) > 1e-9]
    print("BLIND SCORER:", R["label"], [round(float(x), 4) for x in R["main"]], "THE SAME" if not bad else f"DIFFERENT: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    import sys
    sys.exit(main(sys.argv[1]))

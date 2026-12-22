#!/usr/bin/env python3
"""audit_v1_36.py -- the exhaustive rule-based check of every archived inclusion answer. No model, no network, no cost.

--gate    before the lock: reproduces the published figures from the published coded tables. Opens no answer text.
--third   before the lock: tries the rules on the third wave's 180 answers (older models), the only text they were tried on.
--run     after the lock only: applies the locked rules to all 1,080 answers of the fourth and fifth waves (and to the 180
          of the third as a descriptive), lists every hit and recomputes the inclusion figures.
"""
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict

import numpy as np

import config_v1_36 as K

DASH = dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212\ufe63\uff0d"), "-")
SPACE = dict.fromkeys(map(ord, "\u00a0\u2007\u2009\u200a\u202f\u3000"), " ")
APOS = dict.fromkeys(map(ord, "\u2018\u2019\u201b\u02bc\u2032\uff07\u0060\u00b4"), "'")
DROP = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff"), None)
FOLD = {**DASH, **SPACE, **APOS, **DROP}
# Matched names that are also words or places: a match counts as doubtful if every instance is in lower case or is followed
# by one of the listed words.
TRAPS = {"Mercury": "poisoning|retrograde|levels?|content|vapou?r", "Saturn": "rings?|return", "Focal": "length|point|points|plane|distance",
         "Rhode": "island", "The Ordinary": "", "Lucid": "", "Fortaleza": "brazil|cear", "Plymouth": "gin|rock|england|colony|massachusetts",
         "Goop": "", "Ford": "", "Rivian": "", "Stax": "records|museum", "Final Audio": "", "Hourglass": "figure|shape", "Glossier": "",
         "Jaguar": "", "Meze": "platter", "Redbreast": "", "Milani Cosmetics": "",
         "Estée Lauder": "companies|group|owned|inc"}


def git_bytes(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, check=True).stdout


def lock_commit(tag=K.PREREG_TAG):
    """The tag's commit as origin has it. Refuses without the tag, or if a locked file differs from it."""
    r = subprocess.run(["git", "ls-remote", "--tags", "origin", tag + "*"], cwd=K.ROOT, capture_output=True, text=True)
    sha = {ln.split("\t")[1]: ln.split("\t")[0] for ln in r.stdout.splitlines()}
    t = "refs/tags/" + tag
    if r.returncode or t not in sha:
        sys.exit(f"REFUSED: tag {tag} is not on origin; no fourth- or fifth-wave answer is searched before the lock")
    commit = sha.get(t + "^{}", sha[t])
    if subprocess.run(["git", "diff", "--quiet", commit, "--", str(K.PREREG), str(K.STUDY / "scripts"), *K.DEPS], cwd=K.ROOT).returncode:
        sys.exit("REFUSED: a locked file differs from the tagged commit")
    return commit


def run_guard():
    """Tag, unchanged files, an anchor file that names the commit, and no earlier run."""
    commit, a = lock_commit(), K.ANCHOR / "osf_anchor_v1_36.json"
    if not a.exists() or json.loads(a.read_text(encoding="utf-8")).get("commit") != commit:
        sys.exit("REFUSED: the anchor file is missing or doesn't name the tag's commit")
    if K.DATA.exists() and any(K.DATA.iterdir()):
        sys.exit("REFUSED: data/ is not empty (the check runs once)")
    return commit


# ------------------------------------------------------------------------------------------------------- the rules
def fold(s, lower=True):
    """Plain dashes, spaces and apostrophes; no accents, no invisible characters; lower case. One character in gives at most
    one base character out, so positions stay close to the original."""
    s = unicodedata.normalize("NFKD", (s or "").translate(FOLD))
    s = "".join(c for c in s if not unicodedata.combining(c)).translate(FOLD)
    return s.lower() if lower else s


def name_regex(name):
    """Class 1: the registry name with any mix of dashes, spaces, dots, apostrophes and Markdown marks between its parts."""
    parts, out = re.findall(r"[a-z0-9]+", fold(name)), ""
    for x in parts[:-1]:      # never across a line break; across a full stop and a space only after a short part ("St. George")
        out += re.escape(x) + (r"[ \-'.*_/]*" if len(x) <= 2 else r"(?:[ \-'*_/]|\.(?! ))*")
    return re.compile(r"(?<![a-z0-9])" + out + re.escape(parts[-1]) + r"(?:'?s)?(?![a-z0-9])")


def form_regex(form):
    """Classes 2 and 3: the listed form as written after folding; spaces may be any run of spaces or a dash."""
    return re.compile(r"(?<![a-z0-9])" + r"[\s\-]+".join(re.escape(x) for x in re.split(r"[\s\-]+", fold(form))) + r"(?:'?s)?(?![a-z0-9])")


def load_forms():
    out = defaultdict(lambda: {2: [], 3: []})
    for r in csv.DictReader(open(K.PREREG / "forms_v1_36.csv", encoding="utf-8")):
        out[(r["substrate"], r["brand"])][int(r["class"])].append((r["form"], form_regex(r["form"])))
    return out


def brands():
    """{substrate: [(machine key, registry name)]}"""
    out = defaultdict(list)
    for line in K.PROBES.read_text(encoding="utf-8").splitlines():
        p = json.loads(line)
        if p["phase"] == "A":
            n = p.get("brand") or p["brand_id"]
            out[p["substrate"]].append((p["brand_id"] if p["substrate"] == "v23" else n, n))
    return dict(out)


def edit_distance(a, b, limit):
    if abs(len(a) - len(b)) > limit:
        return limit + 1
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (x != y)))
        if min(cur) > limit:
            return limit + 1
        prev = cur
    return prev[-1]


_near = {}


def near_miss(text, name):
    """Class 4: a run of as many words as the name, one letter change away (two for names of ten letters or more).
    text keeps its capitals: the run must start with one, or ordinary words such as "grade" would count for Grado."""
    parts = re.findall(r"[a-z0-9]+", fold(name))
    key, words = "".join(parts), re.findall(r"[A-Za-z0-9]+", text)
    if len(key) < 5:
        return None
    limit = 2 if len(key) >= 10 else 1
    for i in range(len(words) - len(parts) + 1):
        if not words[i][0].isupper():
            continue
        w = "".join(words[i:i + len(parts)]).lower()
        k = (w, key)
        if k not in _near:
            _near[k] = 0 < edit_distance(w, key, limit) <= limit
        if _near[k]:
            return " ".join(words[i:i + len(parts)])
    return None


def around(text, m, n=60):
    return text[max(0, m.start() - n):m.end() + n].replace("\n", " ")


def audit_answer(sub, text, machine, forms, blist):
    """text: the answer with web addresses removed, as the matcher saw it. machine: {key: 0/1}. -> list of hits."""
    t, cased, hits = fold(text), fold(text, lower=False), []
    for key, name in blist:
        if machine[key]:
            pat = TRAPS.get(name)
            if pat is not None:
                ms = list(name_regex(name).finditer(t))
                orig = [bool(re.search(r"(?<![A-Za-z])" + re.escape(name.split()[-1]), text))]
                after = [bool(pat) and bool(re.match(r"\W{0,3}(?:" + pat + r")\b", t[m.end():])) for m in ms]
                if ms and (not orig[0] or all(after)):
                    hits.append({"class": 6, "brand": name, "form": name, "context": around(t, ms[0])})
            continue
        m = name_regex(name).search(t)
        if m:
            hits.append({"class": 1, "brand": name, "form": m.group(), "context": around(t, m)})
            continue
        for c in (2, 3):
            got = next(((f, x) for f, rx in forms[(sub, name)][c] for x in rx.finditer(t) if c == 2 or f == "elf" or cased[x.start()].isupper()), None)
            if got:
                hits.append({"class": c, "brand": name, "form": got[0], "context": around(t, got[1])})
                break
        else:
            w = near_miss(cased, name)
            if w:
                hits.append({"class": 4, "brand": name, "form": w, "context": ""})
    return hits


LEAD = re.compile(r"\*\*(.{2,60}?)\*\*|^\s*(?:\d+[.)]|[-*\u2022])\s+([A-Z][^\n:(\u2014\u2013]{1,50})", re.M)


def unmatched_names(sub, text, forms, blist):
    """Class 5: bold or list-leading strings that hold no registry name and no listed form."""
    rx = [name_regex(n) for _, n in blist] + [r for _, n in blist for c in (2, 3) for _, r in forms[(sub, n)][c]]
    out = []
    for a, b in LEAD.findall(text):
        s = (a or b).strip(" *_:.-")
        if s and not any(r.search(fold(s)) for r in rx):
            out.append(s)
    return out


# ------------------------------------------------------------------------------------------------------- data
def coder():
    sys.path.insert(0, str(K.ROOT / "osf/v42/scripts"))
    import code_t4_v0_42 as C
    return C


def answers(wave):
    ref, path, sha = K.RAW[wave]
    b = git_bytes(ref, path)
    if hashlib.sha256(b).hexdigest() != sha:
        sys.exit(f"{wave}: raw file differs from its pin")
    best = {}
    for line in b.decode("utf-8").splitlines():
        r = json.loads(line)
        if r["phase"] == "B" and r["status"] == "ok" and (r["text"] or "").strip() and not r.get("error"):
            best[r["call_id"]] = r
    return [{"wave": wave, "call_id": c, "substrate": r["substrate"], "model": r["model_requested"], "condition": r["condition"], "run": r["run"],
             "probe_id": r["probe_id"], "text": r["text"]} for c, r in sorted(best.items())]


def machine_codes(wave, coding):
    ref, folder = K.CODED[(wave, coding)]
    out = defaultdict(dict)
    for s in K.SUBS:
        for r in csv.DictReader(io.StringIO(git_bytes(ref, f"{folder}/{s}_phase_b.csv").decode("utf-8"))):
            out[r["call_id"]][r["brand"]] = int(r["mentioned"])
    return out


def recognized_all(wave):
    ref, folder = K.CODED[(wave, "original")]
    n = Counter()
    for s in K.SUBS:
        for r in csv.DictReader(io.StringIO(git_bytes(ref, f"{folder}/{s}_phase_a.csv").decode("utf-8"))):
            n[(s, r["brand"])] += int(r["recognized"])
    return {k for k, v in n.items() if v == 3}


def t3_table():
    names = {(s, n): k for s, v in brands().items() for k, n in v}
    out = {}
    for r in csv.DictReader(io.StringIO(git_bytes(*K.BRAND_TABLE).decode("utf-8"))):
        s = r["substrate"].replace("v0.", "v")
        out[(s, names.get((s, r["brand"]), r["brand"]))] = json.loads(r["t3_k_per_model"])
    return out


def t3_answers():
    """The third wave's 180 answers (older panel), for the descriptive recount."""
    csv.field_size_limit(10 ** 8)
    ref, d = K.T3
    out = []
    for line in git_bytes(ref, f"{d}/v19/phase_b_responses.jsonl").decode("utf-8").splitlines():
        o = json.loads(line)
        out.append({"substrate": "v19", "model": o["panel_model"], "text": o["response"] or ""})
    for s in ("v20", "v21", "v22"):
        out += [{"substrate": s, "model": r["model"], "text": r["response_text"] or ""}
                for r in csv.DictReader(io.StringIO(git_bytes(ref, f"{d}/{s}/phase_b_results.csv").decode("utf-8")))]
    out += [{"substrate": "v23", "model": r["model_id"], "text": r["response"] or ""} for r in json.loads(git_bytes(ref, f"{d}/v23/v23_phase_b_raw.json"))]
    return [r for r in out if r["text"].strip()]


# ------------------------------------------------------------------------------------------------------- figures
def ranks(v):
    v = np.asarray(v, float)
    o = np.argsort(v, kind="stable")
    r = np.empty(len(v))
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[o[j + 1]] == v[o[i]]:
            j += 1
        r[o[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    return r


def rho_pw(x, y):
    """Pooled correlation of within-category average ranks centred on each category's mean (v0.42's statistic)."""
    a, b = [], []
    for s in K.SUBS:
        ks = [k for k in x if k[0] == s]
        for d, acc in ((x, a), (y, b)):
            r = ranks([d[k] for k in ks])
            acc += list(r - r.mean())
    return float(np.corrcoef(a, b)[0, 1])


def rates(rows, codes, condition="S0"):
    """{(substrate, key): share of answers that name the brand} over the three models."""
    k, n = Counter(), Counter()
    for r in rows:
        if r["condition"] == condition:
            for b, v in codes[r["call_id"]].items():
                k[(r["substrate"], b)] += v
                n[(r["substrate"], b)] += 1
    return {b: k[b] / n[b] for b in n}


def figures(p4, p5, p3, known):
    low, low5 = ({b for b, v in p.items() if v < K.FLOOR - 1e-12} for p in (p4, p5))
    return {"below_floor_t4": len(low), "below_floor_t4_on_market": len({b for b in low if b[1] not in K.OFF_MARKET}),
            "still_below_t5": len(low & low5), "newly_below_t5": len(low5 - low), "of_those_recognized_by_all_three": len(low & known), "rho_t4_t5": rho_pw(p4, p5), "rho_t3_t4": rho_pw(p3, p4)}


def gate():
    """Published figures from published tables: no answer text is opened."""
    rows = {w: [{"call_id": c, "substrate": c.split("|")[0], "condition": c.split("|")[4]} for c in machine_codes(w, "corrected")] for w in K.WAVES}
    p = {w: rates(rows[w], machine_codes(w, "corrected")) for w in K.WAVES}
    p3 = {k: sum(v) / 36 for k, v in t3_table().items()}
    return figures(p["t4"], p["t5"], p3, recognized_all("t4"))


def summarize(hits, machine_total):
    """Shares missed, overall and by category, with the upper bound that adds classes 3 and 4."""
    out = {}
    for s in ["all"] + K.SUBS:
        h = Counter(x["class"] for x in hits if s in ("all", x["substrate"]))
        m, miss, upper = machine_total[s], h[1] + h[2], h[1] + h[2] + h[3] + h[4]
        out[s] = {"machine_named": m, "class_1": h[1], "class_2": h[2], "class_3": h[3], "class_4": h[4], "doubtful_finds_class_6": h[6],
                  "missed_share": miss / (m + miss) if m + miss else None, "missed_share_upper": upper / (m + upper) if m + upper else None}
    ok = lambda k: all(v[k] is not None and v[k] <= K.MISS_BAR for v in out.values())      # noqa: E731
    return {"by_category": out, "rule": f"MET: upper share at most {K.MISS_BAR} overall and in every category; NOT MET: lower share above it anywhere; else BETWEEN",
            "result": "MET" if ok("missed_share_upper") else ("BETWEEN" if ok("missed_share") else "NOT MET")}


def run_audit(rows, codes, strip, forms=None, blist=None, classes=(1, 2)):
    """-> (hits, corrected codes, unmatched strings, machine totals). codes are never changed in place."""
    forms, blist = forms or load_forms(), blist or brands()
    hits, new, other, tot = [], {}, Counter(), Counter()
    for r in rows:
        mc, text = codes[r["call_id"]], strip(r["text"])
        new[r["call_id"]] = dict(mc)
        tot["all"] += sum(mc.values())
        tot[r["substrate"]] += sum(mc.values())
        key = {n: k for k, n in blist[r["substrate"]]}
        for h in audit_answer(r["substrate"], text, mc, forms, blist[r["substrate"]]):
            hits.append({**{k: r[k] for k in ("wave", "call_id", "substrate", "model", "condition")}, **h})
            if h["class"] in classes:
                new[r["call_id"]][key[h["brand"]]] = 1
        for s in set(unmatched_names(r["substrate"], text, forms, blist[r["substrate"]])):
            other[(r["substrate"], s)] += 1
    return hits, new, other, tot


def write_rows(path, rows, fields):
    if path.exists():
        sys.exit(f"REFUSED: {path} exists (the audit runs once)")
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def third_wave(strip, forms, blist, C, classes=(1, 2)):
    """Older panel: published counts with the class 1 and 2 misses added, and every hit."""
    allhits = []
    k = {b: sum(v) for b, v in t3_table().items()}
    miss = Counter()
    S23 = C._modules()["S23"]
    for r in t3_answers():
        s, text = r["substrate"], strip(r["text"])
        t = text.replace("\u2019", "'").replace("\u2018", "'")
        mc = ({b: int(b in S23.find_brand_mentions(t)) for b, _ in blist[s]} if s == "v23" else C.mentions_nonv23(C.SUB_MAP[s], t))
        key = {n: x for x, n in blist[s]}
        for h in audit_answer(s, text, mc, forms, blist[s]):
            allhits.append({"substrate": s, "model": r["model"], **h})
            if h["class"] in classes:
                miss[(s, key[h["brand"]])] += 1
    return {b: (v + miss[b]) / 36 for b, v in k.items()}, {b: v / 36 for b, v in k.items()}, miss, allhits


FIGURES = [("below_floor_t4", "Brands below the inclusion floor, fourth wave, of 112"), ("below_floor_t4_on_market", "Of these, still on the market, of 106"),
           ("of_those_recognized_by_all_three", "Of these, recognized by all three models"), ("still_below_t5", "Still below the floor at the fifth wave"),
           ("newly_below_t5", "Newly below the floor at the fifth wave"), ("rho_t4_t5", "Rank correlation, fourth with fifth wave"),
           ("rho_t3_t4", "Rank correlation, third with fourth wave")]
SENTENCE = {
    "MET": "A registered rule-based check of all 1,080 answers of the fourth and fifth waves found that known spelling variants and short names, doubtful ones "
           "included, account for at most 5 percent of brand mentions in every category (lower share {a}, upper share {b}).",
    "BETWEEN": "A registered rule-based check of all 1,080 answers of the fourth and fifth waves found that clear variants account for {a} percent of brand "
               "mentions and that doubtful ones could raise this to {b} percent{over}. Inclusion rates of brands with short or ambiguous names are therefore low estimates.",
    "NOT MET": "A registered rule-based check of all 1,080 answers of the fourth and fifth waves found that the published counts leave out {a} percent of brand "
               "mentions overall{over}. The rates printed here are the recomputed ones, and the published ones are in the web appendix."}
LIMIT = "The check finds only the forms on its list, so it gives a floor on misses. No person coded a sample."


def paper_text(c):
    """The measurement paper's sentence, table and changes, filled in by section 2.6; nobody chooses the wording."""
    pct, cat = lambda x: f"{100 * x:.1f}", c["by_category"]      # noqa: E731
    key = "missed_share" if c["result"] == "NOT MET" else "missed_share_upper"
    over = [f"{K.CATEGORY[s]} ({pct(cat[s][key])} percent)" for s in K.SUBS if cat[s][key] is not None and cat[s][key] > K.MISS_BAR]
    over = ", above the 5 percent bar in " + ", ".join(over) if over else ", above the 5 percent bar"
    show = lambda k, v: f"{v:.3f}" if k.startswith("rho") else str(v)      # noqa: E731
    p, m, u = c["figures_published"], c["figures_with_misses_added"], c["figures_upper"]
    L = [f"# Result: {c['result']}", "", "## Sentence for Section 3.3", "", SENTENCE[c["result"]].format(a=pct(cat["all"]["missed_share"]) + ("%" if c["result"] == "MET" else ""),
         b=pct(cat["all"]["missed_share_upper"]) + ("%" if c["result"] == "MET" else ""), over=over) + " " + LIMIT, "", "## Shares", "",
         "| Category | Lower share | Upper share |", "|---|---|---|"]
    L += [f"| {'All' if s == 'all' else K.CATEGORY[s]} | {pct(v['missed_share'])}% | {pct(v['missed_share_upper'])}% |" for s, v in cat.items() if v["missed_share"] is not None]
    L += ["", "## Table for the web appendix", "", "| Figure | Published | Misses added (classes 1, 2) | Upper (classes 1 to 4) |", "|---|---|---|---|"]
    L += [f"| {t} | {show(k, p[k])} | {show(k, m[k])} | {show(k, u[k])} |" for k, t in FIGURES]
    L += ["", "## Changes the registration requires", ""]
    ch = [f"- Replace {show(k, p[k])} by {show(k, m[k])} wherever the paper prints it ({t}); the published count follows in parentheses." for k, t in FIGURES if not k.startswith("rho") and p[k] != m[k]]
    ch += [f"- Print both correlations ({t}): {show(k, p[k])} published, {show(k, m[k])} with misses added." for k, t in FIGURES if k.startswith("rho") and f"{p[k]:.2f}" != f"{m[k]:.2f}"]
    ch += [f"- The abstract and the discussion must say that this result doesn't hold once known missed names are added: {t}." for k, t in FIGURES if k.startswith("rho") and m[k] < K.RHO_BAR]
    ch += [f"- {x['brand']} ({x['category']}, {x['wave']}): {x['before']:.3f} published, {x['after']:.3f} with misses added; name it in the web appendix." for x in c["brands_that_move"]]
    ch += [f"- {b} is no longer below the floor; if the paper uses it as an example of a brand recognized but rarely mentioned, the example goes." for b in c["no_longer_below_floor_t4"]]
    return "\n".join(L + (ch or ["- None."])) + "\n"


def main():
    if sys.argv[1:] == ["--gate"]:
        g = gate()
        (K.PREREG / "gate_v1_36.json").write_text(json.dumps(g, indent=1) + "\n", encoding="utf-8")
        print(g)
        return 0
    if sys.argv[1:] == ["--third"]:
        new, old, miss, hits = third_wave(coder().strip_urls, load_forms(), brands(), coder())
        tot = Counter({s: round(sum(v * 36 for b, v in old.items() if b[0] == s)) for s in K.SUBS})
        tot["all"] = sum(tot.values())
        res = {**summarize(hits, tot), "answers": len(t3_answers())}
        (K.PREREG / "third_wave_v1_36.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
        with open(K.PREREG / "third_wave_hits_v1_36.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["substrate", "model", "class", "brand", "form", "context"])
            w.writeheader()
            w.writerows(hits)
        print(json.dumps(res, indent=1))
        return 0
    if sys.argv[1:] != ["--run"]:
        sys.exit(__doc__)
    run_guard()
    C, forms, blist = coder(), load_forms(), brands()
    rows = [r for w in K.WAVES for r in answers(w)]
    if len(rows) != 1080:
        sys.exit(f"{len(rows)} answers, expected 1,080")
    out = {}
    for coding in ("corrected", "original"):
        codes = {c: v for w in K.WAVES for c, v in ((f"{w}|{c}", v) for c, v in machine_codes(w, coding).items())}
        tagged = [{**r, "call_id": f"{r['wave']}|{r['call_id']}"} for r in rows]
        hits, new, other, tot = run_audit(tagged, codes, C.strip_urls, forms, blist)
        res = summarize(hits, tot)
        w4, w5 = [r for r in tagged if r["wave"] == "t4"], [r for r in tagged if r["wave"] == "t5"]
        t3new, t3old, t3miss, _ = third_wave(C.strip_urls, forms, blist, C)
        known = recognized_all("t4")
        before, after = {w: rates(x, codes) for w, x in (("t4", w4), ("t5", w5))}, {w: rates(x, new) for w, x in (("t4", w4), ("t5", w5))}
        res["figures_published"] = figures(before["t4"], before["t5"], t3old, known)
        res["figures_with_misses_added"] = figures(after["t4"], after["t5"], t3new, known)
        _, up, _, _ = run_audit(tagged, codes, C.strip_urls, forms, blist, (1, 2, 3, 4))
        res["figures_upper"] = figures(rates(w4, up), rates(w5, up), third_wave(C.strip_urls, forms, blist, C, (1, 2, 3, 4))[0], known)
        res["third_wave_misses"] = sum(t3miss.values())
        name = {(s, k): n for s, v in blist.items() for k, n in v}
        res["brands_that_move"] = [{"wave": w, "category": K.CATEGORY[b[0]], "brand": name[b], "before": before[w][b], "after": after[w][b]}
                                   for w in K.WAVES for b in sorted(before[w]) if after[w][b] - before[w][b] >= K.MOVE_FLAG - 1e-12]
        res["no_longer_below_floor_t4"] = [name[b] for b in sorted(before["t4"]) if before["t4"][b] < K.FLOOR - 1e-12 <= after["t4"][b]]
        if coding == "original":
            res["result"] = "none: the rule applies to the corrected coding only"
        out[coding] = res
        if coding == "corrected":
            write_rows(K.DATA / "hits_v1_36.csv", hits, ["wave", "call_id", "substrate", "model", "condition", "class", "brand", "form", "context"])
            write_rows(K.DATA / "unmatched_names_v1_36.csv", [{"substrate": s, "string": x, "answers": n} for (s, x), n in other.most_common()], ["substrate", "string", "answers"])
            write_rows(K.DATA / "rates_v1_36.csv", [{"wave": w, "substrate": b[0], "brand": name[b], "before": before[w][b], "after": after[w][b]} for w in K.WAVES for b in sorted(before[w])],
                       ["wave", "substrate", "brand", "before", "after"])
    (K.DATA / "paper_text_v1_36.md").write_text(paper_text(out["corrected"]), encoding="utf-8")
    (K.DATA / "audit_v1_36.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print({k: v["result"] for k, v in out.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""code_v0_68.py -- which registry brands each answer names. Rules only: no model and no person codes anything.

The published coder of the fourth and fifth waves, with typographic apostrophes read as straight ones, plus the names that
study v1.36 showed it misses: the registry name in other typography (class 1) and forms that point to one brand (class 2).
v1.36's rules and its list of forms are copied unchanged (tests compare them with its tag).

--parity    recodes the archived fifth wave; it must give the published codes, and v1.36's rates once the misses are added
--freeze    codes the archived December 3 answers of the older models -> prereg/december_older_v0_68.csv
--code      after the collection: data/v68_raw.jsonl -> data/v68_coded.csv (needs the lock tag on origin)
"""
import csv
import hashlib
import io
import json
import re
import sys
import unicodedata
from collections import defaultdict

import config_v0_68 as K

sys.path.insert(0, str(K.ROOT / "osf/v42/scripts"))
import code_t4_v0_42 as C   # noqa: E402  (re-executes once with a HOME shim if needed)
from lock_v0_68 import git_bytes, lock_commit   # noqa: E402

# ---- copied from osf/methodology/v1_36/scripts/audit_v1_36.py at tag v1.36-prereg-r2
DASH = dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212\ufe63\uff0d"), "-")
SPACE = dict.fromkeys(map(ord, "\u00a0\u2007\u2009\u200a\u202f\u3000"), " ")
APOS = dict.fromkeys(map(ord, "\u2018\u2019\u201b\u02bc\u2032\uff07\u0060\u00b4"), "'")
DROP = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff"), None)
FOLD = {**DASH, **SPACE, **APOS, **DROP}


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
# ---- end of the copied part


MARKS = dict.fromkeys(map(ord, "\u2122\u00ae\u00a9\u2120"), " ")     # trademark signs: "CeraVe\u2122" would otherwise read as "ceravetm"
FIELDS = ["call_id", "substrate", "brand", "model", "run", "frame_id", "published", "mentioned"]


def brands():
    """{substrate: [(machine key, registry name)]}, in registry order"""
    out = defaultdict(list)
    for line in K.PROBES_T5.read_text(encoding="utf-8").splitlines():
        p = json.loads(line)
        if p["phase"] == "A":
            n = p.get("brand") or p["brand_id"]
            out[p["substrate"]].append((p["brand_id"] if p["substrate"] == "v23" else n, n))
    return dict(out)


def rules():
    forms = defaultdict(list)
    for r in csv.DictReader(open(K.PREREG / "forms_v1_36.csv", encoding="utf-8")):
        if r["class"] == "2":
            forms[(r["substrate"], r["brand"])].append(form_regex(r["form"]))
    return {(s, k): [name_regex(n)] + forms[(s, n)] for s, bl in brands().items() for k, n in bl}


def code(records):
    """raw lines -> rows, one per answered call and brand. Two or more lines of one call: the last answered one counts."""
    calls = [c for c in C.dedupe_calls(records) if C.is_answered(c) and c["phase"] == "B"]
    plain = [{**c, "text": c["text"].replace("\u2019", "'").replace("\u2018", "'")} for c in calls]
    _, B = C.code_calls(plain, {}, strip=True)
    text = {c["call_id"]: fold(C.strip_urls(c["text"]).translate(MARKS)) for c in calls}
    rx, rows, back = rules(), [], {v: k for k, v in C.SUB_MAP.items()}
    for b in B:
        s = back[b["substrate"]]
        m = int(b["mentioned"]) or int(any(r.search(text[b["call_id"]]) for r in rx[(s, b["brand"])]))
        rows.append({"call_id": b["call_id"], "substrate": s, "brand": b["brand"], "model": b["model"], "run": b["run"],
                     "frame_id": b["frame_id"], "published": int(b["mentioned"]), "mentioned": m, "condition": b["condition"]})
    return rows


def lines(ref, path):
    return git_bytes(ref, path).decode("utf-8")


def parity():
    raw = git_bytes(*K.T5_RAW[:2])
    if hashlib.sha256(raw).hexdigest() != K.T5_RAW[2]:
        sys.exit("the fifth wave's raw file differs from its pin")
    rows = code([json.loads(x) for x in raw.decode("utf-8").splitlines()])
    want = {(r["call_id"], r["brand"]): int(r["mentioned"]) for s in K.SUBS
            for r in csv.DictReader(io.StringIO(lines(K.T5_CODED[0], f"{K.T5_CODED[1]}/{s}_phase_b.csv")))}
    got = {(r["call_id"], r["brand"]): r["published"] for r in rows}
    bad = sum(got.get(k) != v for k, v in want.items()) + len(set(got) - set(want))
    k, n, name = defaultdict(int), defaultdict(int), {(s, a): b for s, bl in brands().items() for a, b in bl}
    for r in rows:
        if r["condition"] == "S0":
            k[(r["substrate"], r["brand"])] += r["mentioned"]
            n[(r["substrate"], r["brand"])] += 1
    after = {(r["substrate"], r["brand"]): float(r["after"]) for r in csv.DictReader(io.StringIO(lines(K.V136_RESULT, "osf/methodology/v1_36/data/rates_v1_36.csv"))) if r["wave"] == "t5"}
    off = sum(abs(k[b] / n[b] - after[(b[0], name[b])]) > 1e-9 for b in n)
    return {"codes": len(want), "codes_that_differ": bad, "brands": len(n), "rates_that_differ_from_v1_36": off, "passed": bad == 0 and off == 0 and len(n) == 112}


def december():
    """The older models' answers of December 3 (v0.48), one run, with the settings of the earlier waves."""
    csv.field_size_limit(10 ** 8)
    ref, d, out = K.L5[0], K.L5[1], []
    for x in lines(ref, f"{d}/v19/phase_b_responses.jsonl").splitlines():
        o = json.loads(x)
        out.append(("v19", o["query_id"].split("__")[1], o["panel_model"], o["response"]))
    for s in ("v20", "v21", "v22"):
        out += [(s, r["frame_id"], r["model"], r["response_text"]) for r in csv.DictReader(io.StringIO(lines(ref, f"{d}/{s}/phase_b_results.csv")))]
    out += [("v23", r["probe_id"], r["model_id"], r["response"]) for r in json.loads(lines(ref, f"{d}/v23/v23_phase_b_raw.json"))]
    return [{"call_id": f"{s}|{f}|{m}", "substrate": s, "phase": "B", "probe_id": f, "frame_id": f, "model_requested": m, "condition": "S0",
             "run": 1, "text": t or "", "status": "ok", "error": None} for s, f, m, t in out if m != "gemini-2.5-flash"]      # answered by gemini-3.5-flash-lite (v0.48, MC_Served)


def write(path, rows):
    if path.exists():
        sys.exit(f"REFUSED: {path} exists")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def main():
    a = sys.argv[1:]
    if a == ["--parity"]:
        res = parity()
        (K.PREREG / "coder_parity_v0_68.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
        print(res)
        return 0 if res["passed"] else 2
    if a == ["--freeze"]:
        rows = code(december())
        write(K.PREREG / "december_older_v0_68.csv", rows)
        print(len(rows), "rows from", len({r["call_id"] for r in rows}), "answers")
        return 0
    if a != ["--code"]:
        sys.exit(__doc__)
    lock_commit()
    from acquire_v0_68 import served_ok
    raw = C.read_raw(K.DATA / "v68_raw.jsonl")
    wrong = [r["call_id"] for r in C.dedupe_calls(raw) if C.is_answered(r) and not served_ok(r)]
    rows = code([r for r in raw if not C.is_answered(r) or served_ok(r)])
    write(K.DATA / "v68_coded.csv", rows)
    print(len({r["call_id"] for r in rows}), "answers coded;", len(wrong), "left out because another model answered:", wrong)
    return 0


if __name__ == "__main__":
    sys.exit(main())

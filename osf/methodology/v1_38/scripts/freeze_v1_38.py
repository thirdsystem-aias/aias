#!/usr/bin/env python3
"""freeze_v1_38.py -- writes the inputs that exist before v0.68's first answer. No answer of v0.68 is read, no model is called.

--freeze   prereg/brands_v1_38.csv   34 brands: standing (v0.70's lists), past rate (fourth and fifth waves), group, tie
           prereg/names_v1_38.csv    every accepted spelling, and whether each of the two coders counts it
           prereg/lines_v1_38.csv    up to three past answer lines a brand that were counted for it, and up to three list lines
--check    exit 1 if a file differs from what the archive gives now

Standing: v0.70's rule, the mean over a model's lists of (51 - place) / 50, 0 when the brand isn't listed; then the mean of three
models. Past rate: the answers of both waves, search off, coded by v0.68's locked coder. It must give v1.36's corrected rates.
"""
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter, defaultdict

import config_v1_38 as K

sys.dont_write_bytecode = True
sys.path.insert(0, str(K.ROOT / "osf/v68/scripts"))
import code_v0_68 as C68   # noqa: E402
from lock_v0_68 import git_bytes   # noqa: E402

FILES = {n: K.PREREG / f"{n}_v1_38.csv" for n in ("brands", "names", "lines")}


def table(ref, path):
    return list(csv.DictReader(io.StringIO(git_bytes(ref, path).decode("utf-8"))))


def listed():
    """v0.70's rarely and never named brands in the four categories, by (substrate, v0.68 key)."""
    want = {(s, k): n for s, bl in C68.brands().items() for k, n in bl}
    out = {}
    for r in table(K.V70[0], K.V70[2]):
        s = "v" + r["category"][3:]
        if s in K.CATEGORY and r["group"] in ("rarely", "never"):
            if want.get((s, r["unit"])) != r["brand"]:
                sys.exit(f"MISMATCH: {s} {r['unit']} is {r['brand']} in v0.70 and {want.get((s, r['unit']))} in v0.68")
            out[(s, r["unit"])] = r
    if Counter(s for s, _ in out) != Counter(K.N_BRANDS):
        sys.exit("MISMATCH: the number of brands by category differs from the plan")
    return out


def standing():
    """A function (substrate, key) -> [standing by model], and the names as the lists wrote them."""
    L, names = defaultdict(list), defaultdict(Counter)
    for r in table(K.V70[0], K.V70[1]):
        s = "v" + r["category"][3:]
        if s in K.CATEGORY and r["task"] != "sort":
            L[(s, r["model"], r["task"], r["run"])].append((int(r["position"]), r["key"]))
            names[(s, r["key"])][r["name"]] += 1
    tot, n = defaultdict(float), Counter()
    for (s, m, _, _), v in L.items():
        if len(v) >= K.MIN_NAMES:
            n[(s, m)] += 1
            for i, k in v:
                if i <= K.DEPTH:
                    tot[(s, k, m)] += (K.DEPTH + 1 - i) / K.DEPTH
    return lambda s, k: [tot[(s, k, m)] / n[(s, m)] for m in K.BENCH_MODELS], names


def past(keys):
    """counts[(substrate, key, wave, model)], answers[(substrate, wave, model)], the coded rows with a mention, and the texts"""
    cnt, ans, hits, text = Counter(), defaultdict(set), defaultdict(list), {}
    for w, (ref, path, sha) in K.WAVES.items():
        b = git_bytes(ref, path)
        if hashlib.sha256(b).hexdigest() != sha:
            sys.exit(f"{path} differs from its pin")
        raw = [json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()]
        text.update({(w, r["call_id"]): r["text"] for r in raw if C68.C.is_answered(r)})
        for r in C68.code(raw):
            if r["condition"] == "S0" and (r["substrate"], r["brand"]) in keys:
                ans[(r["substrate"], w, r["model"])].add(r["call_id"])
                if r["mentioned"]:
                    cnt[(r["substrate"], r["brand"], w, r["model"])] += 1
                    hits[(r["substrate"], r["brand"])].append((w, r["model"], r["frame_id"], r["run"], r["call_id"]))
    return cnt, {k: len(v) for k, v in ans.items()}, hits, text


def counted(s, key, spelling):
    """Does v0.68's locked coder count this spelling for this brand?"""
    rec = {"call_id": "x", "substrate": s, "phase": "B", "probe_id": "x", "frame_id": "x", "model_requested": "x", "condition": "S0", "run": 1,
           "text": f"1. **{spelling}** is one of the options.", "status": "ok", "error": None}
    return {r["brand"]: r["mentioned"] for r in C68.code([rec])}[key]


def build():
    bs = listed()
    st, list_names = standing()
    cnt, ans, hits, text = past(bs)
    v136 = {(r["wave"], r["substrate"], r["brand"]): float(r["after"]) for r in table(*K.V136)}
    out, names, lines = [], [], []
    acc = defaultdict(list)
    for r in table(K.V70[0], K.V70[3]):
        acc[("v" + r["category"][3:], r["unit"])].append(r["name"])
    forms = list(csv.DictReader(open(C68.K.PREREG / "forms_v1_36.csv", encoding="utf-8")))
    rx = C68.rules()
    on = {(r["category"], r["brand"]): int(r["models_with_it_on_the_bench"]) for r in table(K.V70[0], K.V70[4])}
    for (s, k), r in bs.items():
        for w in K.WAVES:
            got = sum(cnt[(s, k, w, m)] for m in K.PAST_MODELS) / sum(ans[(s, w, m)] for m in K.PAST_MODELS)
            if abs(got - v136[(w, s, r["brand"])]) > 1e-9:
                sys.exit(f"MISMATCH: {r['brand']} {w}: {got} here, {v136[(w, s, r['brand'])]} in v1.36")
        x = st(s, k)
        n = [sum(cnt[(s, k, w, m)] for w in K.WAVES) for m in K.PAST_MODELS]
        d = [sum(ans[(s, w, m)] for w in K.WAVES) for m in K.PAST_MODELS]
        out.append({"substrate": s, "category": K.CATEGORY[s], "key": k, "brand": r["brand"], "group": r["group"], "on_the_bench": int(on[(K.CATEGORY[s], r["brand"])] >= 2), "tie": K.TIED.get((s, r["brand"]), ""),
                    "standing": round(sum(x) / 3, 9), **{f"standing_{q}": round(v, 9) for q, v in zip(K.SEATS, x)},
                    "past_rate": round(sum(a / b for a, b in zip(n, d)) / 3, 9), **{f"past_named_{q}": v for q, v in zip(K.SEATS, n)}, **{f"past_answers_{q}": v for q, v in zip(K.SEATS, d)}, "name_note": K.NAME_NOTES.get((s, r["brand"]), "")})
        if abs(float(r["naming_rate"]) - out[-1]["past_rate"]) > 1e-6:
            sys.exit(f"MISMATCH: past rate of {r['brand']}")
        seen, in70 = {}, {y.lower() for y in acc[(s, k)]}
        for a in acc[(s, k)] + [f["form"] for f in forms if (f["substrate"], f["brand"]) == (s, r["brand"])]:
            seen.setdefault(a.lower(), a)
        for a in seen.values():
            names.append({"substrate": s, "key": k, "brand": r["brand"], "spelling": a, "counted_in_v0_70_lists": int(a.lower() in in70), "counted_in_v0_68_answers": counted(s, k, a),
                          "times_written_in_v0_70_lists": sum(v for y, v in list_names[(s, k)].items() if C68.fold(y) == C68.fold(a))})
        pick, used = [], set()
        for h in sorted(hits[(s, k)], key=lambda h: hashlib.sha256((h[0] + h[4]).encode()).hexdigest()):      # an order nobody chose; different questions first
            pick.append((h[2] in used, h))
            used.add(h[2])
        for _, (w, m, q, run, cid) in sorted(pick, key=lambda z: z[0])[:3]:
            low = lambda y: C68.fold(y.translate(C68.MARKS))      # noqa: E731
            ln = next((y for y in C68.C.strip_urls(text[(w, cid)]).splitlines() if any(z.search(low(y)) for z in rx[(s, k)])), "")
            ln = re.sub(r"\s+", " ", ln).strip()
            at = min((z.search(low(ln)).start() for z in rx[(s, k)] if z.search(low(ln))), default=0)
            a = max(0, at - 60)
            lines.append({"substrate": s, "key": k, "brand": r["brand"], "source": "past answer", "wave": w, "model": m, "question": q, "run": run, "line": ln[a:a + 200]})
        for y, v in list_names[(s, k)].most_common(3):
            lines.append({"substrate": s, "key": k, "brand": r["brand"], "source": "v0.70 list", "wave": "", "model": "", "question": "", "run": "", "line": f"{y} ({v} lists)"})
    return {"brands": out, "names": names, "lines": lines}


def text_of(rows):
    f = io.StringIO()
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()


if __name__ == "__main__":
    if sys.argv[1:] not in (["--freeze"], ["--check"]):
        sys.exit(__doc__)
    b = {n: text_of(r) for n, r in build().items()}
    if sys.argv[1:] == ["--freeze"]:
        K.PREREG.mkdir(parents=True, exist_ok=True)
        for n, t in b.items():
            FILES[n].write_text(t, encoding="utf-8")
            print(FILES[n].name, t.count("\n") - 1, "rows")
    else:
        bad = [n for n, t in b.items() if not FILES[n].exists() or FILES[n].read_text(encoding="utf-8") != t]
        print("inputs as frozen" if not bad else f"DIFFERS: {bad}")
        sys.exit(1 if bad else 0)

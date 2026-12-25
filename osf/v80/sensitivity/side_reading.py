#!/usr/bin/env python3
"""side_reading.py -- a side reading beside the locked readers of v0.75, v1.44, v0.79, v0.80 and v0.81. No verdict comes from it.
The locked reader stays as it is. This rewrites only the forms it can miss, reads the rewritten answer with the same locked reader, and
counts the answers whose brands change. With --compare it also runs the study's own tests on both readings. No model is called, and no answer is shown.
The count is saved and printed before any test runs, so an error in a test can't swallow it. With --compare the labels of the locked reading must be
those of the study's own result file; if they aren't, that is printed and the exit code is 1. An older output with another count is never replaced.

  python -B side_reading.py STUDY --raw FILE [FILE ...] --out FILE.json [--joins FILE] [--compare] [--root WORKTREE]
STUDY: v75, v144, v79, v80 or v81. Run it after the study's own --code (and after its --run for --compare). v81 takes v0.80's raw file and its own.
  python -B side_reading.py STUDY --demo      made-up answers only: a check of this script

Rewritten: "Chase's offer" -> "Chase offer", only after an accepted name of the category, and only if the longer form isn't an accepted name itself
(McDonald's stays); "Target\u2014why" -> "Target \u2014 why"; a raised number after a letter goes; "[Chase](address)" and "[Chase]" -> "Chase"; a picture after a bullet goes."""
import argparse
import csv
import json
import os
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
MARK = "['\u2018\u2019\u201b\u02bc\u2032\u0060\u00b4]"
FOLDER = {"v75": "osf/v75", "v144": "osf/methodology/v1_44", "v79": "osf/v79", "v80": "osf/v80", "v81": "osf/v81"}


def flat(s):
    s = unicodedata.normalize("NFKD", re.sub(MARK, "'", s))
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if not unicodedata.combining(c)).lower())


def rewriter(names):
    """names: the accepted names of one category."""
    known = {flat(n) for n in names}

    def one(n):
        w = [re.escape(x) for x in re.split(r"[\s\-\u2010\u2011]+", unicodedata.normalize("NFC", n)) if x]
        return re.sub("['\u2019]", lambda m: MARK, r"[\s\-\u2010\u2011\u00a0]+".join(w))
    ok = {n for n in names if flat(n) + "s" not in known}
    ok |= {"".join(c for c in unicodedata.normalize("NFKD", n) if not unicodedata.combining(c)) for n in ok}
    rx = re.compile(r"(?<![A-Za-z0-9])(" + "|".join(one(n) for n in sorted(ok, key=len, reverse=True)) + r")([*_]{0,3})" + MARK + r"s(?![A-Za-z0-9])", re.I)

    def fix(t):
        t = unicodedata.normalize("NFC", t or "")
        t = re.sub(r"(?<=[A-Za-z.)*_])[\u00b9\u00b2\u00b3\u2070-\u2079]+", "", t)
        t = re.sub(r"\[([^\]\n]+)\]\([^)\s]*\)", r"\1", t)
        t = re.sub(r"(?m)^(\s*(?:[-*\u2022]\s+|\d{1,2}[.)]\s*)?)\[([^\]\n]+)\]\s*$", r"\1\2", t)
        t = re.sub(r"(?m)^(\s*[-*\u2022]\s+)[\U0001f000-\U0001faff\u2600-\u27bf\ufe0f]+\s*", r"\1", t)
        t = rx.sub(r"\1\2", t)
        return re.sub(r"(?<=[^\s\d])([\u2013\u2014])(?=\S)", r" \1 ", t)
    return fix


class Study:
    def __init__(s, key, root):
        s.key, s.root = key, Path(root)
        os.environ["AIAS_ROOT"] = str(s.root)
        sys.path.insert(0, str(s.root / FOLDER[key] / "scripts"))
        pre = s.root / FOLDER[key] / "prereg"
        J = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]      # noqa: E731
        if key == "v75":
            import config_v0_75 as K, score_v0_75 as S
            s.probes, s.code, names = J(pre / "probes_v0_75.jsonl"), lambda raw: S.code(raw, s.probes), S.read(pre / "names_v0_75.csv")
            s.tests = lambda rows, _: {h: {"label": x["verdict"]} for h, x in S.score(rows, S.read(pre / "brands_v0_75.csv"), s.probes, S.other_questions(), full=False)[0].items() if h in S.HYPOTHESES}
        elif key == "v144":
            import config_v1_44 as K, reader_v1_44 as S
            pats, s.probes, names = S.patterns(), J(pre / "probes_v1_44.jsonl"), S.read(pre / "names_v1_44.csv")
            where = {p["probe_id"]: p for p in s.probes}

            def code(raw):
                best = {r["call_id"]: r for r in raw if r.get("status") == "ok" and (r.get("text") or "").strip() and not r.get("error")}
                return [{"call_id": c, "category": where[r["probe_id"]]["substrate"], "model": r["model_requested"], "named": "|".join(S.named(r["text"], where[r["probe_id"]]["substrate"], pats))} for c, r in sorted(best.items()) if S.served_ok(r)], []
            s.code, s.tests = code, None
        elif key == "v79":
            import config_v0_79 as K, reader_v0_79 as RD, score_v0_79 as S
            s.probes, names = J(pre / "probes_v0_79.jsonl"), RD.table("names_v0_79.csv")
            s.code = lambda raw: RD.code_rows(raw, s.probes)

            def tests(rows, demo):
                B = S.brands()
                v = S.analyse(rows, {**B, "searched": B["known"][::-1]} if demo else S.with_searches(B), full=False)
                return {t: {"label": x, "intervals": v["tests"][t]["intervals"]} for t, x in v["verdicts"].items()}
            s.tests = tests
        else:
            sys.path.insert(0, str(s.root / "osf/v80/scripts"))
            import config_v0_80 as K, names_v0_80 as N, score_v0_80 as S      # noqa: F401
            s.probes = J(s.root / "osf/v80/prereg/probes_v0_80.jsonl")
            names = [{"category": r["category"], "name": r["name"]} for r in csv.DictReader(open(s.root / "osf/v80/prereg/names_v0_80.csv", encoding="utf-8"))]
            back = {v: k for k, v in K.BRIDGE.items()}
            names += [{"category": back[r["category"]], "name": r["name"]} for r in csv.DictReader(open(s.root / "osf/v75/prereg/names_v0_75.csv", encoding="utf-8")) if r["category"] in back]
            if key == "v80":
                s.code = lambda raw: S.code_rows(raw, s.probes)

                def tests80(rows, _):
                    v, table, _ = S.score(S.joined(rows, s.joins), S.marks(), S.spellings(rows, s.joins))
                    tops = defaultdict(list)
                    for t in table:
                        if t["level_at_the_top"]:
                            tops[t["category"]].append(t["brand"] + (" (named most)" if t["named_most"] else ""))
                    return {**{k: {x: y for x, y in t.items() if x in ("label", "same_first", "share", "held", "low", "high")} for k, t in (v["tests"] or {}).items() if "label" in t}, "TOPS": dict(tops)}
                s.tests = tests80
            else:
                import score_v0_81 as S81
                s.code = S81.code
                s.tests = lambda rows, _: {"H_Further": {k: v for k, v in S81.score(S.joined(rows, s.joins))[0]["H_Further"].items() if k in ("label", "gap", "low", "high")}}
        s.K, s.joins = K, {}
        s.models = list(getattr(K, "MODELS", None) or [m["model_id"] for m in K.PANEL]) + (["deepseek-flash"] if key == "v81" else [])
        s.names = defaultdict(list)
        for r in names:
            s.names[r["category"]].append(r["name"])
        s.fix = {c: rewriter(v) for c, v in s.names.items()}
        s.cat = {p["probe_id"]: p["substrate"] for p in s.probes}

    brands = staticmethod(lambda r: [b for b in str(r.get("named", r.get("brands", r.get("codes", "")))).split("|") if b and b != "NONE"])

    def official(s):
        """The labels in the study's own result file."""
        p = s.root / FOLDER[s.key] / "data" / f"{s.key}_verdicts.json"
        if not p.exists():
            sys.exit(f"REFUSED: {p.name} isn't there. The labels are compared after the study's own result")
        v = json.loads(p.read_text(encoding="utf-8"))
        if s.key == "v80":
            return {k: t["label"] for k, t in (v["tests"] or {}).items() if "label" in t}
        return v["verdicts"] if s.key == "v79" else {"H_Further": v["H_Further"]["label"]} if s.key == "v81" else {h: x["verdict"] for h, x in v.items() if h.startswith("H_") and isinstance(x, dict) and "verdict" in x}

    def compare(s, demo=False):
        """After run(): the study's own tests on both readings."""
        if not s.tests:
            return {"labels": "not worked out here; the count says if that is worth doing"}
        L, B = s.tests(s.a, demo), s.tests(s.b, demo)
        tl, tb = L.pop("TOPS", {}), B.pop("TOPS", {})
        change = [h for h in sorted(set(L) | set(B)) if L.get(h, {}).get("label") != B.get(h, {}).get("label")]
        out = {"labels": {"locked_reader": {h: x["label"] for h, x in L.items()}, "side_reading": {h: x["label"] for h, x in B.items()}}, "labels_that_change": change, "figures": {"locked_reader": L, "side_reading": B}}
        if s.key == "v80":
            out["tops_that_change"] = {c: {"locked_reader": tl.get(c), "side_reading": tb.get(c)} for c in sorted(set(tl) | set(tb)) if tl.get(c) != tb.get(c)}
        if not demo:
            out["locked_labels_are_those_of_the_study"] = out["labels"]["locked_reader"] == s.official()
        return out

    def run(s, raw):
        a, _ = s.code(raw)
        b, _ = s.code([{**r, "text": s.fix[s.cat[r["probe_id"]]](r.get("text"))} for r in raw])
        s.a, s.b = a, b
        key = lambda r: r.get("call_id") or (r["question"], r["ai"], r["run"])      # noqa: E731
        idx, gain, lose, by, n = {key(r): r for r in b}, Counter(), Counter(), Counter(), 0
        for r in a:
            x, y = Counter(s.brands(r)), Counter(s.brands(idx[key(r)]))
            if x != y:
                n += 1
                by[r.get("model") or r.get("ai")] += 1
                gain.update({f"{r['category']}: {k}": v for k, v in (y - x).items() if not k.startswith("~") and k != "OTHER"})
                lose.update({f"{r['category']}: {k}": v for k, v in (x - y).items() if not k.startswith("~") and k != "OTHER"})
        out = {"note": "A side reading. No verdict. The locked reader, its codes and its labels stay.", "study": s.key, "answers_read": len(a), "answers_whose_brands_change": n, "by_model": dict(by), "answers_read_by_model": dict(Counter(r.get("model") or r.get("ai") for r in a)),
               "brands_found_only_here": dict(gain.most_common()), "brands_found_only_by_the_locked_reader": dict(lose.most_common())}
        if s.key in ("v80", "v81"):
            out["of_these_in_the_48_questions"] = sum(Counter(s.brands(r)) != Counter(s.brands(idx[key(r)])) for r in a if r["set"] in s.K.SETS)
        return out

    def demo(s, share=0.0, seed=468):
        """Made-up answers to every question: accepted names by a made-up fame, a share of them in a form that a reader can miss. -> raw rows"""
        g, out = random.Random(seed), []
        forms = ["{}'s range", "{}\u2019s range", "{}\u2014easy to find", "{}\u00b9", "[{}](https://www.example.com/a)"]
        for p in s.probes:
            ns = s.names[p["substrate"]]
            for m in s.models:
                for r in ((1, 2) if m == "deepseek-flash" else p.get("runs") or [1]):
                    w = [1 / (i + 2) for i in range(len(ns))]
                    if m == "deepseek-flash":
                        w = [x if i % 3 else x / 4 for i, x in enumerate(w)]
                    pick = list(dict.fromkeys(g.choices(ns, w, k=9)))[:5]
                    ls = [g.choice(forms).format(x) if g.random() < share else x for x in pick]
                    text = " ".join(f"I like {x} for this." for x in ls) if s.key in ("v75", "v144") or p["frame_id"] in ("six", "six5") else "\n".join(f"{i}. {x}" for i, x in enumerate(ls, 1))
                    out.append({"call_id": f"{p['probe_id']}|{m}|{r}", "probe_id": p["probe_id"], "model_requested": m, "served_model": m, "status": "ok", "text": text, "run": r, "finish_reason": "stop"})
        return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("study", choices=FOLDER)
    p.add_argument("--raw", nargs="+")
    p.add_argument("--out")
    p.add_argument("--joins")
    p.add_argument("--root", default=".")
    p.add_argument("--compare", action="store_true")
    p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    s = Study(a.study, Path(a.root).resolve())
    if a.demo:
        for share in (0.0, 0.02, 0.3):
            print("made-up answers,", share, "of the names in a form a reader can miss:", json.dumps({k: v if not k.startswith("brands_") else sum(v.values()) for k, v in {**s.run(s.demo(share)), **s.compare(True)}.items() if k not in ("note", "figures")}))
        return
    if not a.raw or not a.out:
        p.error("--raw and --out are needed")
    if a.joins:
        s.joins = {(r["category"], "~" + r["name"].lstrip("~")): r["brand"] for r in csv.DictReader(open(a.joins, encoding="utf-8"))}
    out = s.run([json.loads(x) for f in a.raw for x in Path(f).read_text(encoding="utf-8").splitlines() if x.strip()])
    show = lambda x: json.dumps(x, indent=1, ensure_ascii=False)      # noqa: E731
    print(show(out), flush=True)
    p = Path(a.out)
    if p.exists():
        old = json.loads(p.read_text(encoding="utf-8"))
        if any(old.get(k) != v for k, v in out.items()):
            sys.exit(f"STOP: {p.name} is there with another count. Both have to be explained. It isn't replaced")
    else:
        p.write_text(show(out) + "\n", encoding="utf-8")
    if a.compare:
        more = s.compare()
        print(show(more), flush=True)
        p.write_text(show({**out, **more}) + "\n", encoding="utf-8")
        if s.tests:
            print("A LABEL CHANGES: " + ", ".join(more["labels_that_change"]) if more["labels_that_change"] else "No label changes.")
            if not more["locked_labels_are_those_of_the_study"]:
                sys.exit("STOP: the labels of the locked reading aren't those of the study's own result")


if __name__ == "__main__":
    main()

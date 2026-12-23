#!/usr/bin/env python3
"""score_v1_38.py -- joins v0.68's coded answers to the frozen brand table and scores the hypothesis once. No model is called.

--ready   says which condition of a run is missing; reads no code and prints no result
--run     data/v138_verdicts.json and data/v138_brands.csv; refuses twice

A run needs: the tag v1.38-prereg-r1 on origin and no locked file changed since; the anchor file; v0.68's tag
v0.68-acquisition-locked on origin; v0.68's coded file on its branch at origin. The raw answers at that tag are coded again with
v0.68's locked coder, and the run stops if one code differs from the coded file, or if a brand of the table can't be joined.
"""
import csv
import hashlib
import io
import json
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime

import numpy as np

import config_v1_38 as K
import stats_v1_38 as T
from lock_v1_38 import git, lock_commit, on_origin

OUT, TABLE, ANCHOR_FILE = K.DATA / "v138_verdicts.json", K.DATA / "v138_brands.csv", K.ANCHOR / "osf_anchor_v1_38.json"


def brands():
    return list(csv.DictReader(open(K.PREREG / "brands_v1_38.csv", encoding="utf-8")))


def show(commit, path, what):
    r = subprocess.run(["git", "-C", str(K.ROOT), "show", f"{commit}:{path}"], capture_output=True)
    if r.returncode:
        sys.exit(f"REFUSED: {what} is missing ({path} at {commit[:8]}; fetch branch {K.V68_BRANCH} and its tags first if they are on origin)")
    return r.stdout


def guard():
    """Everything that has to be true before an answer is read -> (this lock's commit, v0.68's acquisition commit, its branch head, the anchor)"""
    if OUT.exists() or TABLE.exists():
        sys.exit("REFUSED: already run once")
    commit = lock_commit()
    if not ANCHOR_FILE.exists():
        sys.exit("REFUSED: the anchor file is missing")
    anchor = json.loads(ANCHOR_FILE.read_text(encoding="utf-8"))
    if anchor.get("commit") != commit:
        sys.exit("REFUSED: the anchor file doesn't name the tag's commit")
    if not (on_origin(K.V68_LOCK) or "").startswith(K.V68_LOCK_COMMIT):
        sys.exit(f"REFUSED: {K.V68_LOCK} isn't on origin at the commit this study was written for")
    acq = on_origin(K.V68_ACQ)
    if acq is None:
        sys.exit(f"REFUSED: tag {K.V68_ACQ} is not on origin")
    r = git("ls-remote", "origin", "refs/heads/" + K.V68_BRANCH)
    if r.returncode or not r.stdout.strip():
        sys.exit(f"REFUSED: branch {K.V68_BRANCH} is not on origin")
    return commit, acq, r.stdout.split()[0], anchor


def recode(raw):
    """v0.68's own coding step, by its locked code."""
    sys.path.insert(0, str(K.ROOT / "osf/v68/scripts"))
    import code_v0_68 as C68
    from acquire_v0_68 import served_ok
    return C68.code([r for r in raw if not C68.C.is_answered(r) or served_ok(r)])


def same_codes(coded, again):
    key = lambda r: (r["call_id"], r["substrate"], r["brand"], r["model"], str(r["run"]), r["frame_id"])      # noqa: E731
    a, b = ({key(r): (int(r["published"]), int(r["mentioned"])) for r in x} for x in (coded, again))
    return len(a) == len(coded) and a == b


def join(table, coded, models, column="mentioned"):
    """-> naming rate [brands x models], answers [{(substrate, model): n}]. Stops on any name that doesn't match."""
    want = {(b["substrate"], b["key"]) for b in table}
    if len(want) != len(table) or Counter(s for s, _ in want) != Counter(K.N_BRANDS):
        sys.exit("STOP: the frozen brand table isn't the planned one")
    calls, hit, seen = defaultdict(set), Counter(), Counter()
    for r in coded:
        if r["substrate"] in K.CATEGORY and r["model"] in models:
            calls[(r["substrate"], r["model"])].add(r["call_id"])
            if (r["substrate"], r["brand"]) in want:
                seen[(r["substrate"], r["brand"], r["model"])] += 1
                hit[(r["substrate"], r["brand"], r["model"])] += int(r[column])
    for b in table:
        for m in models:
            n = len(calls[(b["substrate"], m)])
            if seen[(b["substrate"], b["key"], m)] != n:
                sys.exit(f"STOP: name mismatch: {b['brand']} ({b['substrate']}, key {b['key']}) has {seen[(b['substrate'], b['key'], m)]} coded answers of {m} and the category has {n}")
            if n > K.QUESTIONS * K.RUNS:
                sys.exit(f"STOP: {m} has {n} answers in {b['substrate']}, more than were planned")
    N = np.array([[hit[(b["substrate"], b["key"], m)] / max(1, len(calls[(b["substrate"], m)])) for m in models] for b in table])
    return N, {k: len(v) for k, v in calls.items() if v}


def arrays(table):
    f = lambda c: np.array([[float(b[c + q]) for q in K.SEATS] for b in table])      # noqa: E731
    return f("standing_"), f("past_named_") / f("past_answers_"), np.array([b["substrate"] for b in table])


def score(table, coded, draws=K.DRAWS):
    S, P, g = arrays(table)
    N, n = join(table, coded, K.NEW_MODELS)
    full = K.QUESTIONS * K.RUNS
    thin = sorted({s for s in K.CATEGORY for m in K.NEW_MODELS if n.get((s, m), 0) < K.MIN_ANSWERED * full})
    res = {"answers": {f"{K.CATEGORY[s]}, {m}": n.get((s, m), 0) for s in K.CATEGORY for m in K.NEW_MODELS}, "categories_left_out": [K.CATEGORY[s] for s in thin]}
    keep = ~np.isin(g, thin)
    if keep.sum() < K.MIN_BRANDS:
        res["H_Bench_Next"] = {"brands": int(keep.sum()), "verdict": "UNDETERMINED", "why": "too few brands in categories where every newest model gave 90% of its answers"}
        return res, []
    t, S, P, N, g = [b for b, k in zip(table, keep) if k], S[keep], P[keep], N[keep], g[keep]
    s, p, new = S.mean(1), P.mean(1), N.mean(1)
    res["H_Bench_Next"] = T.test(S, P, N, g, draws)
    est = lambda i, y=new: {"brands": int(i.sum()), "partial_r": T.partial(s[i], y[i], p[i], g[i])}      # noqa: E731
    all_, tie, note = np.ones(len(t), bool), np.array([bool(b["tie"]) for b in t]), np.array([bool(b["name_note"]) for b in t])
    never, on = np.array([b["group"] == "never" for b in t]), np.array([b["on_the_bench"] == "1" for b in t])
    D = {"without_the_past_rate": T.plain(s, new, g), "standing_with_past_rate": T.plain(s, p, g), "past_rate_with_new_rate": T.plain(p, new, g),
         "each_model_against_its_own_standing": {m: T.partial(S[:, i], N[:, i], P[:, i], g) for i, m in enumerate(K.NEW_MODELS)},
         "without_brands_with_a_declared_tie": est(~tie), "without_brands_with_a_name_note": est(~note),
         "never_named_brands_only_plain": {"brands": int(never.sum()), "r": T.plain(s[never], new[never], g[never])},
         "one_answer_in_six": {k: {"brands": int(i.sum()), "reached": int((new[i] >= K.ONE_IN_SIX - 1e-9).sum())} for k, i in (("on the bench", on), ("off the bench", ~on))},
         "named_at_all": {k: {"brands": int(i.sum()), "named": int((new[i] > 0).sum())} for k, i in (("never named before, on the bench", never & on), ("never named before, off the bench", never & ~on))},
         "by_category": {K.CATEGORY[c]: est(g == c) for c in np.unique(g)}}
    pub, _ = join(table, coded, K.NEW_MODELS, "published")
    D["with_the_published_coder"] = est(all_, pub[keep].mean(1))
    have = [m for m in K.OLD_MODELS if all((c, m) in n2 for c in np.unique(g))] if (n2 := join(table, coded, K.OLD_MODELS)[1]) else []
    if have:
        old, _ = join(table, coded, have)
        D["older_models_of_v0_68"] = {"models": have, **est(all_, old[keep].mean(1))}
    res["described_without_a_verdict"] = D
    rows = [{"category": b["category"], "brand": b["brand"], "declared_tie": b["tie"], "group": b["group"], "on_the_bench": b["on_the_bench"], "standing": round(float(s[i]), 4), "past_rate": round(float(p[i]), 4),
             "new_rate": round(float(new[i]), 4), **{f"new_rate_{q}": round(float(N[i, j]), 4) for j, q in enumerate(K.SEATS)}, "name_note": b["name_note"]} for i, b in enumerate(t)]
    return res, rows


def timing(anchor, raw):
    """This lock was public before v0.68's first request: the anchor is written only once the tag is on origin."""
    first = min(datetime.fromisoformat(r["started_utc"].replace("Z", "+00:00")) for r in raw if r.get("started_utc"))
    lock = datetime.fromisoformat(anchor["written_utc"])
    return {"anchor_written_utc": lock.isoformat(), "first_request_of_v0_68_utc": first.isoformat(), "locked_before_the_first_answer": lock < first}


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    return None if isinstance(o, float) and not np.isfinite(o) else o


def main():
    a = sys.argv[1:]
    if a not in (["--run"], ["--ready"]):
        sys.exit(__doc__)
    commit, acq, head, anchor = guard()
    raw_b, coded_b = show(acq, K.V68_RAW, "v0.68's raw file"), show(head, K.V68_CODED, "v0.68's coded file")
    if a == ["--ready"]:
        print("ready: every condition is met; nothing was scored")
        return
    raw = [json.loads(x) for x in raw_b.decode("utf-8").splitlines() if x.strip()]
    coded = list(csv.DictReader(io.StringIO(coded_b.decode("utf-8"))))
    if not same_codes(coded, recode(raw)):
        sys.exit("STOP: v0.68's coded file isn't what its locked coder gives on the tagged answers")
    res, rows = score(brands(), coded)
    when = timing(anchor, raw)
    if not when["locked_before_the_first_answer"]:
        res["H_Bench_Next"] = {**res["H_Bench_Next"], "verdict": "NONE", "why": "the lock wasn't public before v0.68's first request, so the result is a description"}
    out = {"study": "v1.38", "commit": commit, "v0_68_acquisition_commit": acq, "v0_68_coded_commit": head, "v0_68_coded_sha256": hashlib.sha256(coded_b).hexdigest(), "timing": when, **res}
    K.DATA.mkdir(exist_ok=True)
    if rows:
        with open(TABLE, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    OUT.write_text(json.dumps(clean(out), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("H_Bench_Next:", res["H_Bench_Next"]["verdict"], res["H_Bench_Next"].get("partial_r"), res["H_Bench_Next"].get("p_one_sided"))


if __name__ == "__main__":
    main()

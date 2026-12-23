#!/usr/bin/env python3
"""score_v1_39.py -- joins v0.68's coded answers to the frozen archive table and scores both hypotheses once. No model is called.

--ready   says which condition of a run is missing; reads no code and prints no result
--run     data/v139_verdicts.json and data/v139_brands.csv; refuses twice

A run needs: the tag v1.39-prereg-r1 on origin and no locked file changed since; the anchor file; v0.68's tag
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
from scipy.stats import rankdata

import config_v1_39 as K
import stats_v1_39 as T
from freeze_v1_39 import archive
from lock_v1_39 import git, lock_commit, on_origin

OUT, TABLE, ANCHOR_FILE = K.DATA / "v139_verdicts.json", K.DATA / "v139_brands.csv", K.ANCHOR / "osf_anchor_v1_39.json"


def brands():
    return list(csv.DictReader(open(K.PREREG / "brands_v1_39.csv", encoding="utf-8")))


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
    """-> naming rate [brands x models], answers {(substrate, model): n}. Stops on any name that doesn't match."""
    calls, hit, seen, reg = defaultdict(set), Counter(), Counter(), {(b["substrate"], b["key"]) for b in table}
    if len(reg) != K.N_REGISTRY:
        sys.exit("STOP: the frozen brand table isn't the planned one")
    for r in coded:
        if r["model"] in models:
            k = (r["substrate"], r["brand"], r["model"])
            if k[:2] not in reg:
                sys.exit(f"STOP: name mismatch: {k[:2]} is in v0.68's codes and not in the brand table")
            calls[(r["substrate"], r["model"])].add(r["call_id"])
            seen[k] += 1
            hit[k] += int(r[column])
    for b in table:
        for m in models:
            n = len(calls[(b["substrate"], m)])
            if seen[(b["substrate"], b["key"], m)] != n:
                sys.exit(f"STOP: name mismatch: {b['brand']} ({b['substrate']}, key {b['key']}) has {seen[(b['substrate'], b['key'], m)]} coded answers of {m} and the category has {n}")
            if n > K.QUESTIONS * K.RUNS:
                sys.exit(f"STOP: {m} has {n} answers in {b['substrate']}, more than were planned")
    N = np.array([[hit[(b["substrate"], b["key"], m)] / max(1, len(calls[(b["substrate"], m)])) for m in models] for b in table])
    return N, {k: len(v) for k, v in calls.items() if v}


def seats(n):
    """The older models that count: GPT-4o mini takes OpenAI's seat if GPT-4o has under 90% of its 360 answers. None: an empty seat."""
    full = K.QUESTIONS * K.RUNS * len(K.CATEGORY)
    good = lambda m: sum(n.get((s, m), 0) for s in K.CATEGORY) >= K.MIN_ANSWERED * full      # noqa: E731
    openai = next((m for m in (K.OLD[1], K.STAND_IN) if good(m)), None)
    old = [K.OLD[0], openai, K.OLD[2]]
    return old if openai and all(good(m) for m in (K.OLD[0], K.OLD[2], *K.NEW)) else None


def score(table, coded, draws=K.DRAWS):
    N, n = join(table, coded, K.OLD + [K.STAND_IN] + K.NEW)
    col = {m: i for i, m in enumerate(K.OLD + [K.STAND_IN] + K.NEW)}
    old, res = seats(n), {"answers": {f"{K.CATEGORY[s]}, {m}": n.get((s, m), 0) for s in K.CATEGORY for m in col}}
    none = {"verdict": "UNDETERMINED"}
    if old is None:
        return {**res, "H_Jump_Travels": {**none, "why": "a seat is empty"}, "H_Own_Jump_Helps": {**none, "why": "a seat is empty"}}, []
    thin = sorted({s for s in K.CATEGORY for m in old + K.NEW if n.get((s, m), 0) < K.MIN_ANSWERED * K.QUESTIONS * K.RUNS})
    res.update(older_models=old, categories_left_out=[K.CATEGORY[s] for s in thin])
    keep = [i for i, b in enumerate(table) if b["in_the_test"] == "1" and b["substrate"] not in thin]
    if len(keep) < K.MIN_BRANDS:
        return {**res, "H_Jump_Travels": {**none, "why": "too few brands"}, "H_Own_Jump_Helps": {**none, "why": "too few brands"}}, []
    t, g = [table[i] for i in keep], np.array([table[i]["substrate"] for i in keep])
    o1, n1 = archive(t, old[1])
    pick = lambda M, ms: M[np.ix_(keep, [col[m] for m in ms])]      # noqa: E731
    o2, n2 = pick(N, old), pick(N, K.NEW)
    res.update(T.test(o1, n1, o2, n2, g, draws))
    a, b, _, _ = T.jumps(o1, n1, o2, n2)
    est = lambda i: {"brands": int(i.sum()), "r": T.corr(a[i], b[i], g[i]), "gain": T.gain(a[i], b[i], g[i])}      # noqa: E731
    rank = lambda v: np.concatenate([rankdata(np.round(v[g == c], 9)) for c in np.unique(g)])      # noqa: E731
    order = np.concatenate([np.where(g == c)[0] for c in np.unique(g)])
    edge = ((o1.mean(1) < .05) & (n1.mean(1) < .05)) | ((o1.mean(1) > .95) & (n1.mean(1) > .95))
    far = np.ones(len(t), bool)
    far[np.argsort(-np.abs(T.centre(a, g)), kind="stable")[:10]] = False
    tie = np.array([b_["tie"] == "1" for b_ in t])
    miss = []
    for c in np.unique(g):                                  # a straight line learned on the archive, and the best line for v0.68 itself
        i, x1, x2 = g == c, o1.mean(1), o2.mean(1)
        fit = lambda x, y, z: np.polyval(np.polyfit(x, y, 1), z)      # noqa: E731
        miss.append(np.c_[np.abs(n2.mean(1)[i] - fit(x1[i], n1.mean(1)[i], x2[i])), np.abs(n2.mean(1)[i] - fit(x2[i], n2.mean(1)[i], x2[i]))])
    base = res["H_Own_Jump_Helps"]["miss_with_the_category_mean"]
    pub, _ = join(table, coded, list(col), "published")
    pa, pb, _, _ = T.jumps(o1, n1, pick(pub, old), pick(pub, K.NEW))
    res["described_without_a_verdict"] = {
        "rank_correlation": T.corr(rank(a), rank(b), g[order]), "by_category": {K.CATEGORY[c]: est(g == c) for c in np.unique(g)},
        "each_seat": {q: T.corr(n1[:, i] - o1[:, i], n2[:, i] - o2[:, i], g) for i, q in enumerate(K.SEATS)},
        "without_brands_with_a_declared_tie": est(~tie), "without_brands_near_0_or_100_on_both_sides_of_the_archive": est(~edge), "without_the_ten_largest_archived_jumps": est(far),
        "with_the_published_coder_for_v0_68": T.corr(pa, pb, g),
        "miss_with_the_archived_newest_rate_as_it_is": float(np.abs(n2.mean(1) - n1.mean(1)).mean()),
        "mean_absolute_change_since_the_archive": {"older_models": float(np.abs(o2.mean(1) - o1.mean(1)).mean()), "newest_models": float(np.abs(n2.mean(1) - n1.mean(1)).mean()),
                                                   "each_seat": {q: [float(np.abs(o2[:, i] - o1[:, i]).mean()), float(np.abs(n2[:, i] - n1[:, i]).mean())] for i, q in enumerate(K.SEATS)}},
        "mean_jump": {"archive": float(a.mean()), "v0_68": float(b.mean())}, "spread_of_jumps": {"archive": float(T.centre(a, g).std()), "v0_68": float(T.centre(b, g).std())},
        "same_direction_among_the_ten_largest": int(np.sum(np.sign(T.centre(a, g)[~far]) == np.sign(T.centre(b, g)[~far]))),
        "gain_of_a_line_from_the_archive": float(1 - np.concatenate(miss)[:, 0].mean() / base) if base else None, "gain_of_the_best_line_for_v0_68_itself": float(1 - np.concatenate(miss)[:, 1].mean() / base) if base else None}
    rows = [{"category": x["category"], "brand": x["brand"], "declared_tie": x["tie"], "archive_older": round(float(o1[i].mean()), 4), "archive_newest": round(float(n1[i].mean()), 4), "archive_jump": round(float(a[i]), 4),
             "v0_68_older": round(float(o2[i].mean()), 4), "v0_68_newest": round(float(n2[i].mean()), 4), "v0_68_jump": round(float(b[i]), 4)} for i, x in enumerate(t)]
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
        for h in ("H_Jump_Travels", "H_Own_Jump_Helps"):
            res[h] = {**res[h], "verdict": "NONE", "why": "the lock wasn't public before v0.68's first request, so the result is a description"}
    out = {"study": "v1.39", "commit": commit, "v0_68_acquisition_commit": acq, "v0_68_coded_commit": head, "v0_68_coded_sha256": hashlib.sha256(coded_b).hexdigest(), "timing": when, **res}
    K.DATA.mkdir(exist_ok=True)
    if rows:
        with open(TABLE, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    OUT.write_text(json.dumps(clean(out), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("H_Jump_Travels:", res["H_Jump_Travels"]["verdict"], res["H_Jump_Travels"].get("r"))
    print("H_Own_Jump_Helps:", res["H_Own_Jump_Helps"]["verdict"], res["H_Own_Jump_Helps"].get("gain"))


if __name__ == "__main__":
    main()

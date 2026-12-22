#!/usr/bin/env python3
"""sample_ia.py -- Part B: draws the coding samples and writes the blind coding sheets. No model is called.

Refuses before the lock. Both draws are seeded from the lock commit's SHA, unknown until the lock, so no one can work out
the samples from this file beforehand.

--names          60 strata (wave x category x model x search condition), 2 answers each -> sheet for coder 1, sheet for
                 coder 2 (30 of the 120), and a private key with the machine codes
--practice       ten practice answers from the third wave (older models), outside the sampled waves
--recognition    after Part A is coded: 90 open spirits answers for the check of the recognition judge
--adjudicate C1  after coder 1 has finished: every cell where coder 1 and the machine differ, mixed with as many cells
                 where they agree; the sheet does not say which is which
"""
import csv
import hashlib
import json
import random
import subprocess
import sys
from collections import defaultdict

import config_ia as K
from sheet_ia import write_sheet

KEYDIR = K.DATA / "key_do_not_open_before_coding"


def git_bytes(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], cwd=K.ROOT, capture_output=True, check=True).stdout


def lock_commit():
    r = subprocess.run(["git", "ls-remote", "--tags", "origin", K.PREREG_TAG + "*"], cwd=K.ROOT, capture_output=True, text=True)
    sha = {ln.split("\t")[1]: ln.split("\t")[0] for ln in r.stdout.splitlines()}
    t = "refs/tags/" + K.PREREG_TAG
    if r.returncode or t not in sha:
        sys.exit(f"REFUSED: tag {K.PREREG_TAG} is not on origin; nothing is drawn or coded before the lock")
    return sha.get(t + "^{}", sha[t])


def lock_seed(commit, purpose):
    return int(hashlib.sha256(f"{commit}|{purpose}".encode()).hexdigest()[:16], 16)


def frame():
    """The 1,080 archived inclusion answers of the fourth and fifth waves."""
    out = []
    for w in K.WAVES:
        ref, path, sha = K.RAW_PINS[w]
        b = git_bytes(ref, path)
        if hashlib.sha256(b).hexdigest() != sha:
            sys.exit(f"{w}: raw file differs from its pin")
        best = {}
        for line in b.decode("utf-8").splitlines():
            r = json.loads(line)
            if r["phase"] == "B" and r["status"] == "ok" and (r["text"] or "").strip() and not r.get("error"):
                best[r["call_id"]] = r
        out += [{"wave": w, "call_id": c, "substrate": r["substrate"], "model": r["model_requested"],
                 "condition": r["condition"], "text": r["text"]} for c, r in sorted(best.items())]
    return out


def stratum(r):
    return (r["wave"], r["substrate"], r["model"], r["condition"])


def draw(rows, commit):
    """-> (sample in random order with ids N001.., ids of coder 2's subset: one answer per category x model x condition)."""
    rng = random.Random(lock_seed(commit, "names"))
    by = defaultdict(list)
    for r in rows:
        by[stratum(r)].append(r)
    got = []
    for k in sorted(by):
        if len(by[k]) < K.PER_STRATUM:
            raise ValueError(f"stratum {k} has {len(by[k])} answers")
        got += [dict(r) for r in rng.sample(by[k], K.PER_STRATUM)]
    rng.shuffle(got)
    for i, r in enumerate(got):
        r["sample_id"] = f"N{i + 1:03d}"
    cells = defaultdict(list)
    for r in got:
        cells[(r["substrate"], r["model"], r["condition"])].append(r["sample_id"])
    return got, sorted(rng.choice(sorted(v)) for _, v in sorted(cells.items()))


def brand_lists():
    """{substrate: [(machine key, name shown to the coder)]}, alphabetical so that order says nothing about tier."""
    out = defaultdict(list)
    for line in K.PROBES_T5.read_text(encoding="utf-8").splitlines():
        p = json.loads(line)
        if p["phase"] == "A":
            name = p.get("brand") or p["brand_id"]
            out[p["substrate"]].append((p["brand_id"] if p["substrate"] == "v23" else name, name))
    return {s: sorted(v, key=lambda t: t[1].lower()) for s, v in out.items()}


def machine_codes(coding):
    out = {}
    for w in K.WAVES:
        ref, folder = K.CODED[(w, coding)]
        for s in K.SUBS:
            for r in csv.DictReader(git_bytes(ref, f"{folder}/{s}_phase_b.csv").decode("utf-8").splitlines()):
                out[(w, r["call_id"], r["brand"])] = int(r["mentioned"])
    return out


def key_rows(sample, codes):
    """One row per sampled answer x registry brand with the machine codes (corrected and original)."""
    bl, rows = brand_lists(), []
    for r in sample:
        for mk, name in bl[r["substrate"]]:
            k = (r["wave"], r["call_id"], mk)
            rows.append({"sample_id": r["sample_id"], "wave": r["wave"], "substrate": r["substrate"], "model": r["model"],
                         "condition": r["condition"], "call_id": r["call_id"], "brand": name,
                         "machine": codes["corrected"][k], "machine_original": codes["original"][k]})
    return rows


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        sys.exit(f"REFUSED: {path} exists")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def adjudication_items(key, coder1, commit):
    """Cells where coder 1 (any form) and the corrected machine code differ, plus as many agreeing cells named by both or
    neither, drawn from the same answers where possible."""
    rng = random.Random(lock_seed(commit, "adjudicate"))
    c1 = {(r["sample_id"], r["brand"]): r["form"] for r in coder1}
    diff = [k for k in key if int(k["machine"]) != int(c1[(k["sample_id"], k["brand"])] != "0")]
    ids = {k["sample_id"] for k in diff}
    same = [k for k in key if int(k["machine"]) == int(c1[(k["sample_id"], k["brand"])] != "0")]
    near = [k for k in same if k["sample_id"] in ids] or same
    pos, neg = [k for k in near if int(k["machine"])], [k for k in near if not int(k["machine"])]
    half = len(diff) // 2
    decoys = rng.sample(pos, min(half, len(pos))) + rng.sample(neg, min(len(diff) - half, len(neg)))
    items = diff + decoys
    rng.shuffle(items)
    return items, len(diff), len(decoys)


def draw_recognition(coded, commit):
    """15 invented and 15 real names' answers per model (real: 5 obscure and 10 registry; 15 registry without the arm)."""
    rng = random.Random(lock_seed(commit, "recognition"))
    out = []
    for m in K.MODELS:
        rows = sorted((r for r in coded if r["phase"] == "AO" and r["model"] == m and r["label"] != "R_ERR"),
                      key=lambda r: r["probe_id"])
        arm = lambda a: [r for r in rows if r["arm"] == a]   # noqa: E731
        obs = rng.sample(arm("obscure"), min(5, len(arm("obscure"))))
        out += rng.sample(arm("invented"), 15) + obs + rng.sample(arm("registry"), 15 - len(obs))
    rng.shuffle(out)
    return [{**r, "sample_id": f"R{i + 1:03d}"} for i, r in enumerate(out)]


def practice():
    """Ten third-wave answers (skincare, cosmetics, cars): training only, never scored."""
    rng, items = random.Random(K.SEED_ORDER), []
    for s, n in (("v20", 4), ("v21", 3), ("v22", 3)):
        csv.field_size_limit(10 ** 8)
        rows = [r for r in csv.DictReader(git_bytes("v0.45-scored", f"osf/v41/data/{s}/phase_b_results.csv").decode("utf-8").splitlines(True))
                if (r["response_text"] or "").strip()]
        items += [{"id": f"P{len(items) + i + 1:02d}", "category": K.CATEGORY[s], "text": r["response_text"],
                   "brands": [n_ for _, n_ in brand_lists()[s]]} for i, r in enumerate(rng.sample(rows, n))]
    return items


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("--names", "--practice", "--recognition", "--adjudicate"):
        sys.exit(__doc__)
    commit = lock_commit()
    bl = {s: [n for _, n in v] for s, v in brand_lists().items()}
    if a[0] == "--practice":
        write_sheet(K.DATA / "sheet_practice.html", "names", "practice", practice())
    elif a[0] == "--names":
        rows, second = draw(frame(), commit)
        write_csv(KEYDIR / "names_key.csv", key_rows(rows, {c: machine_codes(c) for c in ("corrected", "original")}))
        items = [{"id": r["sample_id"], "category": K.CATEGORY[r["substrate"]], "text": r["text"], "brands": bl[r["substrate"]]}
                 for r in rows]
        write_sheet(K.DATA / "sheet_names_coder1.html", "names", "coder1", items)
        write_sheet(K.DATA / "sheet_names_coder2.html", "names", "coder2", [i for i in items if i["id"] in second])
    elif a[0] == "--recognition":
        coded = list(csv.DictReader(open(K.DATA / "ia_coded.csv", encoding="utf-8")))
        s = draw_recognition(coded, commit)
        text = {}
        for line in (K.DATA / "ia_raw.jsonl").read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if r["status"] == "ok":
                text[(r["probe_id"], r["model_requested"])] = r["text"]
        write_csv(KEYDIR / "recognition_key.csv", s)
        write_sheet(K.DATA / "sheet_recognition_coder1.html", "recognition", "coder1",
                    [{"id": r["sample_id"], "category": "premium spirits", "text": text[(r["probe_id"], r["model"])],
                      "brands": [r["brand"]]} for r in s])
    else:
        key = list(csv.DictReader(open(KEYDIR / "names_key.csv", encoding="utf-8")))
        items, nd, nc = adjudication_items(key, list(csv.DictReader(open(a[1], encoding="utf-8"))), commit)
        text = {(r["wave"], r["call_id"]): r["text"] for r in frame()}
        write_sheet(K.DATA / "sheet_names_adjudication.html", "names", "adjudicator",
                    [{"id": f"{k['sample_id']}", "category": K.CATEGORY[k["substrate"]], "text": text[(k["wave"], k["call_id"])],
                      "brands": [k["brand"]]} for k in items])
        print(nd, "differences,", nc, "decoys")
    print("sheets written to", K.DATA)


if __name__ == "__main__":
    main()

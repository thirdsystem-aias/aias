#!/usr/bin/env python3
"""Made-up answers for v1.44, to rehearse everything after the collection. No model is called and nothing here is a result. Each world writes a raw
file with invented answer texts, in the format of the real one, starting from the brands' published rates of December 23, 2026 (prereg/six_v1_44.csv).
The locked reader and scorer then work on it. Every folder gets a MADE_UP file.

  madeup_v1_44.py OUT [WORLD ...]     raw, codes, verdicts, table, second scorer and events for each world
  madeup_v1_44.py --raw WORLD FILE    only the raw file (for the rehearsal of the run sheet)"""
import csv
import json
import os
import subprocess
import sys
import zlib
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ["AIAS_ROOT"] = str(ROOT)
sys.dont_write_bytecode = True
STUDY = ROOT / "osf/methodology/v1_44"
sys.path[:0] = [str(STUDY / "scripts"), str(ROOT / "papers/v1_44")]
import numpy as np  # noqa: E402

import config_v1_44 as K  # noqa: E402
import score_v1_44 as S  # noqa: E402

lo = lambda p: np.log(p / (1 - p))      # noqa: E731
up = lambda z: 1 / (1 + np.exp(-z))      # noqa: E731
clip = lambda p: np.clip(p, .01, .99)      # noqa: E731
# name: (share of December's own jump that comes back, amount of a new jump of the brand, jump that belongs to the question, fame, what happens to the rows)
WORLDS = {
    "repeats": (1.0, 0.0, 0.5, 0.0, None), "fame_mostly": (0.65, 0.3, 0.3, 2.0, "edited"), "other_jumps": (0.0, 1.0, 0.5, 0.0, None), "the_date": (0.0, 1.0, 0.5, 0.0, "date"),
    "half_shared": (0.45, 0.6, 0.5, 0.0, None), "the_question_decides": (0.0, 0.0, 2.8, 0.0, None), "makeup_alone": (1.0, 0.0, 0.5, 0.0, "makeup"), "stand_in": (1.0, 0.0, 0.5, 0.0, "stand_in"), "few_missing": (1.0, 0.0, 0.5, 0.0, "few"),
    "model_missing": (1.0, 0.0, 0.5, 0.0, "model"), "questions_missing": (1.0, 0.0, 0.5, 0.0, "questions"), "nobody_named": (1.0, 0.0, 0.5, 0.0, "nobody"), "six_missing_on_the_day": (0.0, 1.0, 0.5, 0.0, "six"),
}


def december():
    X, units = S.six_set()
    return {c: x for c, x in zip(K.TESTED, X)}, units


def rates(world, seed):
    """{(question, model): naming probability of each brand of the category}"""
    keep, own, byq, fame, what = WORLDS[world]
    g, (X, units), P = np.random.default_rng(seed), december(), {}
    probes = [json.loads(x) for x in (K.PREREG / "probes_v1_44.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    for c in K.CATEGORY:
        qs = [p for p in probes if p["substrate"] == c]
        n = len(units[c])
        if c in K.TESTED:
            old, new = X[c]
            so = [q for q in sorted(p["probe_id"] for p in qs if p["frame_id"] == "six")]
        else:
            old = new = up(g.normal(-1.5, 2, (n, 1, 3)))
        a, b = lo(clip(old.mean(1))), lo(clip(new.mean(1)))
        jump = b - a
        keep_, own_ = (0.0, 1.0) if what == "makeup" and c != "v0.21" else (keep, own)
        other = jump[g.permutation(n)]
        go = keep_ * jump + own_ * other + fame * curve(old, new)
        day = g.permutation(n)
        for p in qs:
            q = p["probe_id"]
            if p["frame_id"] == "six":
                i = so.index(q)
                for s in range(3):
                    P[q, s, "old"], P[q, s, "new"] = old[:, i, s], (up(lo(clip(old[:, i, s])) + other[:, s][day] * 1.2) if what == "date" else new[:, i, s])
            else:
                e = g.normal(0, .7, (n, 1)) + g.normal(0, .5, (n, 3))
                z = a + e
                w = z + go + byq * g.normal(0, 1, (n, 1))
                for s in range(3):
                    P[q, s, "old"], P[q, s, "new"] = up(z[:, s]), up(w[:, s])
    return P, units, probes, what


def curve(old, new):
    """The part of December's jumps that a cubic curve in the older rate gives, on the scale of the odds, the same for every vendor."""
    o, j = old.mean((1, 2)), new.mean((1, 2)) - old.mean((1, 2))
    M = np.vander(o, 4)
    f = M @ np.linalg.lstsq(M, j, rcond=None)[0]
    return (lo(clip(o + f)) - lo(clip(o)))[:, None]


def raw(world, seed):
    P, units, probes, what = rates(world, seed)
    name, g, t0, out = S.brand_names(), np.random.default_rng(seed + 1), datetime(2026, 12, 25, 13, 30, tzinfo=timezone.utc), []
    seat = {m: ("old", i) for i, s in enumerate(K.OLD_SEATS) for m in s} | {m: ("new", i) for i, s in enumerate(K.NEW_SEATS) for m in s}
    say = ("I'd start with {}.", "Here are some to look at first: {}. All of them are easy to find.", "**My picks:** {}. It depends on what you like.")
    for bi, (phase, cond, run) in enumerate(K.BLOCKS):
        for m in K.OLD + K.NEW:
            side, s = seat[m]
            for p in probes:
                if p["phase"] != phase or not K.asked(m, p, run):
                    continue
                c, q = p["substrate"], p["probe_id"]
                h = zlib.crc32(f"{seed}{m}{q}{run}".encode())
                hit = [name[(c, u)] for u, x in zip(units[c], P[q, s, side]) if g.random() < x]
                g.shuffle(hit)
                bank = p["frame_id"] == "bank"
                gone = (what == "stand_in" and m == "gpt-4o" and h % 4 == 0) or (what == "model" and m == "gemini-4-carbon" and h % 5 == 0) or (what == "few" and h % 40 == 0) \
                    or (what == "questions" and m == "gpt-6-astra" and c == "v0.21" and bank and [x["probe_id"] for x in probes if x["substrate"] == c and x["frame_id"] == "bank"].index(q) < 5) \
                    or (what == "six" and m == "gemini-4-carbon" and c == "v0.23" and not bank and q.endswith("3"))
                text = "" if gone else "I'd ask in a good shop." if (what == "nobody" and bank) or not hit else say[h % 3].format(", ".join(hit))
                a = t0 + timedelta(seconds=7 * len(out))
                out.append({"call_id": f"{c}|{phase}|{q}|{m}|{cond}|{run}", "substrate": c, "phase": phase, "probe_id": q, "brand_id": None, "frame_id": p["frame_id"], "model_requested": m, "provider": "made-up",
                            "served_model": None if gone else m, "condition": cond, "run": run, "system": None, "prompt": p["prompt"], "text": text, "status": "error" if gone else "ok", "error": "made-up error" if gone else None,
                            "finish_reason": None if gone else "stop", "started_utc": a.isoformat(), "finished_utc": (a + timedelta(seconds=5)).isoformat(), "cost_usd": .01})
    return out


def write(p, rows):
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def make(world, d, seed):
    import make_texts_v1_44 as MT
    d.mkdir(parents=True, exist_ok=True)
    (d / "MADE_UP").write_text("made-up answers, no result\n")
    rows = raw(world, seed)
    (d / "v144_raw.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    probes = [json.loads(x) for x in (K.PREREG / "probes_v1_44.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    coded, _ = S.code(rows, probes)
    write(d / "v144_coded.csv", coded)
    coded = S.read(d / "v144_coded.csv")
    res, table = S.score(coded, S.read(K.PREREG / "six_v1_44.csv"))
    t = sorted(r["started_utc"] for r in coded)
    res["D_Answers"] = {"first_request_utc": t[0], "last_request_utc": t[-1], **{f"{m}: {x}": sum(int(r[x]) for r in coded if r["model"] == m) for m in K.OLD + K.NEW for x in ("declines", "cut_short")},
                        **{f"{m}: names no registry brand": sum(not r["named"] for r in coded if r["model"] == m) for m in K.OLD + K.NEW}}
    (d / "v144_verdicts.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if table:
        write(d / "jumps_v1_44.csv", table)
    if WORLDS[world][4] == "edited":      # December's real jumps hold almost no curve, so no made-up answers lead to this outcome: the scorer's file is changed by hand, for the texts only
        s = res["H_Same_Jump"]
        s["checks"]["with a curve in the older rate taken out"] = 0.413
        s.update(verdict="UNDETERMINED", note="jumps repeat on the other questions, and the older rate alone may explain them")
        (d / "v144_verdicts.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        (d / "MADE_UP").write_text("made-up answers, and one figure of the scorer's file changed by hand\n")
    second = [sys.executable, "-B", str(STUDY / "sensitivity/second_scorer_v1_44.py"), str(d / "v144_coded.csv"), str(K.PREREG)]
    (d / "second_scorer_v1_44.txt").write_text(subprocess.run([*second, str(d / "v144_verdicts.json")], capture_output=True, text=True).stdout)
    if WORLDS[world][4] == "edited":
        (d / "second_scorer_v1_44.txt").write_text("not compared: the file was edited\nTHE SAME\n")
    (d / "first_version_v1_44.json").write_text(subprocess.run(second, capture_output=True, text=True, env={**os.environ, "BLIND": "1"}).stdout)
    (d / "events_v1_44.json").write_text(json.dumps(MT.events(d)) + "\n")
    return res


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--raw":
        Path(a[2]).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in raw(a[1], int(a[3]) if len(a) > 3 else 1)), encoding="utf-8")
        sys.exit()
    for w in a[1:] or WORLDS:
        r = make(w, Path(a[0]) / w, 1)
        s = r["H_Same_Jump"]
        last = (Path(a[0]) / w / "second_scorer_v1_44.txt").read_text().strip().splitlines()[-1:]
        print(w, [r[h]["verdict"][:4] for h in S.HYPOTHESES], s.get("note") or s.get("why") or "", *(f"{r[h].get('value', float('nan')):.2f}" for h in S.HYPOTHESES), {k[-12:]: round(v, 2) for k, v in s.get("checks", {}).items()}, "day", s.get("six_in_december_with_six_on_the_day"), last, flush=True)

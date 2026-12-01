#!/usr/bin/env python3
"""v1.22 C11 re-audit (pass 3): checks after the run. Read-only except --out; stdlib only; no network.

Hard checks (exit 1 if any fails): records exist; one line per unit; the unit set equals brand_domains_v1_13.csv
(112 units); window_pass3.json exists with pass 3, the prereg commit d62c711 and audit_v1_13.py's pinned SHA-256;
raw/ is git-ignored. Reported beside (no verdict): the smallest gap between recorded page hops to one host
(the record's "utc" is taken AFTER each response, so it cannot prove the >= 10 s rule between request starts, which
audit_v1_13's Limiter enforces; pass 1's deposited records show 8.743 s by the same measure); P1 outcomes against pass 1 (deposited v1.13 records), the five
phantom units, Wikidata status counts (a QID tie needs an adjudication before --sdri: runbook step 3), requests,
retries and duration against pass 1 (863 requests, 07:15-08:25 UTC, window_pass1.json).

Usage: post_check_reaudit.py [--dir DIR] [--pipeline WT] [--out FILE]
  DIR defaults to <pipeline>/osf/methodology/v1_22/data/reaudit
"""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

PREREG_COMMIT = "d62c711b2818b5922e1ba94a33a4d24bd809ad1f"
AUDIT_SHA = "37ed8830a3c62fd5d4985542a8db8100ffa789374af949037ef630486885ab3a"


def load(p):
    return [json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]


def p1_outcomes(recs):
    return dict(Counter(str(((r.get("pages") or {}).get("P1") or {}).get("outcome")) for r in recs))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--pipeline", default=str(Path.home() / "aias/_worktrees/v1.22-pipeline"))
    ap.add_argument("--dir")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    pipe = Path(a.pipeline)
    d = Path(a.dir) if a.dir else pipe / "osf/methodology/v1_22/data/reaudit"
    rec_p, win_p = d / "v1_22_reaudit_records_pass3.jsonl", d / "window_pass3.json"
    v113 = pipe / "osf/methodology/v1_13"
    hard, info = [], {}

    def add(name, ok, detail):
        hard.append({"check": name, "ok": bool(ok), "detail": detail})

    add("records_exist", rec_p.exists(), str(rec_p))
    recs = load(rec_p) if rec_p.exists() else []
    with open(v113 / "registries/brand_domains_v1_13.csv", encoding="utf-8") as f:
        units = {(r["substrate"], r["brand_id"]) for r in csv.DictReader(f)}
    got = [(r.get("substrate"), r.get("brand_id")) for r in recs]
    add("one_record_per_unit", len(got) == len(set(got)) == len(units) and set(got) == units,
        {"records": len(got), "distinct": len(set(got)), "units_expected": len(units),
         "missing": sorted(map("|".join, units - set(got)))[:10], "extra": sorted(map("|".join, set(got) - units))[:10]})
    win = json.loads(win_p.read_text(encoding="utf-8")) if win_p.exists() else {}
    add("window_pass3_written", win_p.exists() and win.get("pass") == 3, str(win_p))
    add("window_prereg_commit", win.get("prereg_commit") == PREREG_COMMIT, win.get("prereg_commit"))
    add("window_audit_sha256", win.get("audit_v1_13_sha256") == AUDIT_SHA, win.get("audit_v1_13_sha256"))
    hops = defaultdict(list)
    for r in recs:
        for pg in (r.get("pages") or {}).values():
            for h in (pg or {}).get("chain") or []:
                if h.get("utc") and h.get("url"):
                    hops[urlsplit(h["url"]).netloc.lower()].append(datetime.fromisoformat(h["utc"]))
    worst = None
    for host, ts in hops.items():
        ts.sort()
        for x, y in zip(ts, ts[1:]):
            g = (y - x).total_seconds()
            if worst is None or g < worst[0]:
                worst = (g, host)
    info["min_recorded_hop_gap_same_host"] = {
        "min_gap_s": round(worst[0], 3) if worst else None, "host": worst[1] if worst else None, "hosts": len(hops),
        "note": "times recorded after each response; request-start spacing (>= 10 s/host) is enforced by the Limiter"}
    ign = subprocess.run(["git", "check-ignore", "-q", str(d / "raw" / "x.html")], cwd=str(pipe))
    add("raw_html_git_ignored", ign.returncode == 0 or not (d / "raw").exists(), str(d / "raw"))
    p1 = v113 / "audit/v1_13_audit_records.jsonl"
    w1 = v113 / "audit/window_pass1.json"
    info["p1_outcomes_pass3"] = p1_outcomes(recs)
    info["p1_outcomes_pass1"] = p1_outcomes(load(p1)) if p1.exists() else None
    info["phantom_units"] = {"count": sum(1 for r in recs if r.get("phantom")),
                             "with_P1": sum(1 for r in recs if r.get("phantom") and ((r.get("pages") or {}).get("P1")))}
    info["kg_status"] = dict(Counter(str((r.get("kg") or {}).get("status")) for r in recs))
    info["kg_ties_need_adjudication"] = sorted(f"{r['substrate']}|{r['brand_id']}" for r in recs
                                               if (r.get("kg") or {}).get("status") == "tie")
    if win:
        try:
            dur = (datetime.fromisoformat(win["end_utc"]) - datetime.fromisoformat(win["start_utc"])).total_seconds()
        except (KeyError, ValueError):
            dur = None
        info["pass3_window"] = {k: win.get(k) for k in ("start_utc", "end_utc", "requests", "retries")}
        info["pass3_duration_min"] = round(dur / 60, 1) if dur is not None else None
    info["pass1_window"] = json.loads(w1.read_text(encoding="utf-8")) if w1.exists() else None
    info["records_sha256"] = hashlib.sha256(rec_p.read_bytes()).hexdigest() if rec_p.exists() else None
    info["next"] = ("runbook step 3 (offline): python3 reaudit_pass3_v1_22.py --sdri <records> --out "
                    "<dir>/v1_22_sdri_t5.csv  (refuses on an unadjudicated QID tie)")
    out = {"ok": all(c["ok"] for c in hard), "dir": str(d), "hard_checks": hard, "reported": info}
    text = json.dumps(out, indent=2, default=str)
    if a.out:
        Path(a.out).write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())

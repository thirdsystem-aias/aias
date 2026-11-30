#!/usr/bin/env python3
"""v1.22 C11: the t5 brand-site re-audit (Part II pass 3) and its SDRI table (written 2026-11-29; nothing fetched).

v1.22 section 6 / C11: "Part II pass 3 (protocol unchanged; robots.txt; >= 10 s per host)", right after t5's last
call when no paid job runs on the Mac (est. Dec 3-5); it feeds only S-SDRI-t5 (score_v1_22 --sdri-t5) and D44.
v1.13's audit_v1_13.py cannot be used as is: --collect accepts only --pass 1 / 2, writes into v1.13's own audit
folder (pass 1 would overwrite Paper A's deposited records) and its guard checks v1.13's audit tag and blackout.
This wrapper imports audit_v1_13 UNCHANGED (audit_unit, units_from_domains, sdri_rows, write_csv, its fetcher,
clock, robots and rate rules, User-Agent) and only changes where records go and what the guard checks.

Modes
  --collect          the real pass 3 (NOT RUN by the rehearsal lane). Pass 1's protocol in full (P1 home page, up to
                     two linked pages P2/P3, Wikidata), records to osf/methodology/v1_22/data/reaudit/. Refuses unless:
                     tag v1.22-prereg-r1 is on origin and the anchor names its commit; the records file does not exist;
                     no paid collection process (acquire_*.py / *collect*) is running; then git ls-remote (network)
                     only after the local checks pass.
  --sdri RECORDS     offline: SDRI csv in v1_13_sdri.csv's schema (audit_v1_13.SDRI_FIELDS) from pass-3 records;
                     QID ties use v1.13's adjudication file (header only at v1.13: no tie) and refuse when a tie has
                     no adjudication (the runner adjudicates and logs it in DEVIATIONS first, as v1.13 did).
  --dry-run          offline: audit_v1_13's own fixture dry run (no network) -- proves the imported collector runs.
Output of --sdri is the --sdri-t5 input of score_v1_22.py --stage 1.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE = HERE.parents[1]
REPO = PHASE.parents[2]
V113 = REPO / "osf/methodology/v1_13"
sys.path.insert(0, str(V113 / "scripts"))
import audit_v1_13 as AU  # noqa: E402  (imported unchanged)

S13 = AU.S
PREREG_TAG = "v1.22-prereg-r1"
ANCHOR = PHASE / "anchor" / "osf_anchor_v1_22.json"
REAUDIT_DIR = PHASE / "data" / "reaudit"
RECORDS = REAUDIT_DIR / "v1_22_reaudit_records_pass3.jsonl"
SDRI_OUT = REAUDIT_DIR / "v1_22_sdri_t5.csv"
ADJ_V113 = V113 / "audit" / "qid_adjudication_v1_13.csv"
ADJ_V122 = REAUDIT_DIR / "qid_adjudication_v1_22_pass3.csv"
PAID_PATTERNS = ("acquire_", "--collect", "code_t5_v0_45.py --judge", "code_t5_v0_45.py --parity")


class Refused(SystemExit):
    pass


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _git(*args):
    return subprocess.run(["git", *args], cwd=str(REPO), capture_output=True, text=True)


def running_paid(ps_text=None):
    if ps_text is None:
        ps_text = subprocess.run(["ps", "-axo", "command"], capture_output=True, text=True).stdout
    me = " ".join(sys.argv)
    return [l for l in ps_text.splitlines() if any(p in l for p in PAID_PATTERNS) and "reaudit_pass3" not in l
            and l.strip() != me]


def collect_guard(ps_text=None, records=RECORDS):
    why = []
    commit = _git("rev-list", "-n", "1", PREREG_TAG).stdout.strip()
    if not commit:
        why.append(f"tag {PREREG_TAG} missing")
    anchor = json.loads(ANCHOR.read_text(encoding="utf-8")) if ANCHOR.exists() else {}
    if commit and anchor.get("commit") != commit:
        why.append("anchor does not name the tag's commit")
    if Path(records).exists():
        why.append(f"{Path(records).name} exists (pass 3 runs once)")
    busy = running_paid(ps_text)
    if busy:
        why.append(f"a paid collection is running ({busy[:2]})")
    if S13.unresolved_units(S13.load_brand_domains()):
        why.append("brand_domains_v1_13.csv has UNRESOLVED rows")
    if why:
        raise Refused("REFUSED: " + "; ".join(why))
    remote = _git("ls-remote", "--tags", "origin", PREREG_TAG)
    if remote.returncode != 0 or PREREG_TAG not in remote.stdout:
        raise Refused(f"REFUSED: tag {PREREG_TAG} is not on origin")
    return commit


def collect():
    commit = collect_guard()
    classes = S13.load_classes()
    p31_words, desc_words = AU.load_type_words()
    REAUDIT_DIR.mkdir(parents=True, exist_ok=True)
    raw = REAUDIT_DIR / "raw"
    raw.mkdir(exist_ok=True)
    (raw / ".gitignore").write_text("*\n", encoding="utf-8")        # raw HTML is never committed or deposited
    ctx = AU.Ctx(AU.UrllibFetcher(), AU.RealClock(), classes["multi_suffix"])
    start = datetime.now(timezone.utc).isoformat()
    with open(RECORDS, "w", encoding="utf-8") as f:
        for u in AU.units_from_domains():
            f.write(json.dumps(AU.audit_unit(u, ctx, p31_words, desc_words, raw_dir=raw, pages_only_p1=False),
                               default=sorted) + "\n")
            f.flush()
    (REAUDIT_DIR / "window_pass3.json").write_text(json.dumps(
        {"pass": 3, "prereg_commit": commit, "start_utc": start, "end_utc": datetime.now(timezone.utc).isoformat(),
         "requests": ctx.requests, "retries": ctx.retries, "user_agent": AU.USER_AGENT,
         "audit_v1_13_sha256": sha(AU.__file__)}, indent=2), encoding="utf-8")
    return 0


def read_adjudications(*paths):
    adj = {}
    for p in paths:
        if p and Path(p).exists():
            for r in S13.read_csv(p):
                adj[f"{r['substrate']}|{r['brand_id']}"] = r["decision"].strip()
    return adj


def compute_sdri(records_path, out_csv, adjudication_paths=(ADJ_V113, ADJ_V122)):
    classes = S13.load_classes()
    recs = [json.loads(l) for l in Path(records_path).read_text(encoding="utf-8").splitlines() if l.strip()]
    adj = read_adjudications(*adjudication_paths)
    ties = [f"{r['substrate']}|{r['brand_id']}" for r in recs
            if (r.get("kg") or {}).get("status") == "tie" and f"{r['substrate']}|{r['brand_id']}" not in adj]
    if ties:
        raise Refused(f"REFUSED: QID ties without adjudication {ties}; write them to {ADJ_V122.name} (logged) first")
    units = S13.load_brand_domains()
    rows = AU.sdri_rows(recs, adj, classes["multi_suffix"], lambda r: units[(r["substrate"], r["brand_id"])]["domains"])
    Path(out_csv).parent.mkdir(parents=True, exist_ok=True)
    AU.write_csv(out_csv, rows, AU.SDRI_FIELDS)
    rec = {"records": str(records_path), "records_sha256": sha(records_path), "rows": len(rows),
           "rated_SDRI": sum(1 for r in rows if r.get("SDRI") not in (None, "")), "out": str(out_csv),
           "out_sha256": sha(out_csv), "audit_v1_13_sha256": sha(AU.__file__)}
    Path(str(out_csv) + ".record.json").write_text(json.dumps(rec, indent=2), encoding="utf-8")
    return rec


def main(argv=None):
    ap = argparse.ArgumentParser(description="v1.22 C11 re-audit (pass 3)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--collect", action="store_true")
    g.add_argument("--sdri", metavar="RECORDS")
    g.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default=str(SDRI_OUT))
    a = ap.parse_args(argv)
    if a.collect:
        return collect()
    if a.dry_run:
        return AU.dry_run(record_path=None)
    print(json.dumps(compute_sdri(a.sdri, a.out)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

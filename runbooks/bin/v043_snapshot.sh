#!/usr/bin/env bash
# v0.43 predictive validity: monthly Google Trends snapshot (1st of each month, Jan-May 2027) and the three
# Stage 2 outcome pulls (from Wed 2027-03-10, >= 24 h apart). Runbook: runbooks/RB-02_v043_snapshots.md.
# Calls the locked acquire_trends_v0_43.py on branch v0.43 (tag v0.43-prereg-r1). SerpAPI free plan, no model.
#   runbooks/bin/v043_snapshot.sh snapshot --dry-run
#   runbooks/bin/v043_snapshot.sh stage2 --n 1 --go
. "$(dirname "$0")/_lib.sh"
usage() { say "usage: v043_snapshot.sh snapshot|stage2 [--n 1|2|3] (--dry-run|--go) [--when YYYY-MM-DD (dry run only)]"; usage_common; }
parse_mode "$@"
set -- ${ARGS[@]+"${ARGS[@]}"}
KIND="${1:-}"; shift || true
N=""; WHEN=""
while [ $# -gt 0 ]; do case "$1" in --n) N="$2"; shift 2 ;; --when) WHEN="$2"; shift 2 ;; *) usage; exit 64 ;; esac; done
case "$KIND" in snapshot) ;; stage2) case "$N" in 1|2|3) ;; *) usage; exit 64 ;; esac ;; *) usage; exit 64 ;; esac
start_log "v043_${KIND}${N}"

W="$(need_wt v0.43)" || exit 2
cd "$W" || exit 2
A=osf/v43/scripts/acquire_trends_v0_43.py

say "1. Lock, anchor, scripts"
git rev-parse -q --verify refs/tags/v0.43-prereg-r1 >/dev/null && ok "tag v0.43-prereg-r1 present locally" || bad "tag v0.43-prereg-r1 missing (git fetch --tags)"
[ -f osf/v43/anchor/osf_anchor_v0_43.json ] && ok "anchor file present" || bad "anchor osf/v43/anchor/osf_anchor_v0_43.json missing"
[ -z "$(git status --porcelain -- osf/v43/scripts osf/v43/registries | grep -v __pycache__)" ] && ok "locked scripts and registries unchanged" || bad "local changes in osf/v43/scripts or registries"

say "2. Offline tests (mock data, keys removed)"
if offline "$PY" osf/v43/scripts/tests/run_all_v0_43.py > /tmp/v43_tests.$$ 2>&1; then ok "tests: $(grep -v '^[[:space:]]*$' /tmp/v43_tests.$$ | tail -2 | tr '\n' ' ')"; else bad "tests failed: /tmp/v43_tests.$$"; fi

say "3. Date rules"
T=$(today); DAY=${T#*-*-}
if [ "$KIND" = snapshot ]; then
  STEP="snapshot_$T"
  if [ "$DAY" = "01" ]; then ok "today is the 1st ($T)"; elif [ "$MODE" = go ]; then warn "today $T is not the 1st: the pre-registration (s4.5) says the first day of each month; run anyway only per runbook F3"; else warn "today $T is not the 1st (fine for a dry run)"; fi
  [ -d "osf/v43/data/trends_raw/$STEP" ] && bad "a snapshot for $T already exists" || ok "no snapshot yet for $T"
else
  STEP="stage2_$N"
  if [[ "$T" < "2027-03-10" ]]; then if [ "$MODE" = go ]; then bad "Stage 2 pulls not before 2027-03-10"; else warn "Stage 2 not before 2027-03-10 (fine for a dry run)"; fi; else ok "on/after 2027-03-10"; fi
  [ "$N" = 1 ] || { [ -d "osf/v43/data/trends_raw/stage2_$((N-1))" ] && ok "stage2_$((N-1)) exists" || bad "stage2_$((N-1)) missing: run pull $((N-1)) first (>= 24 h earlier)"; }
fi
OTH="$(other_paid_running)"; [ -z "$OTH" ] && ok "no paid collection running" || warn "another collection is running: $OTH (run this after it)"
[ -n "${SERPAPI_KEY:-}" ] && ok "env SERPAPI_KEY is set (value not shown)" || { [ "$MODE" = go ] && bad "env SERPAPI_KEY not set" || warn "env SERPAPI_KEY not set"; }

if [ "$MODE" = dry ]; then
  say "4. Rehearsal on mock data in a temp copy (nothing sent, the worktree untouched)"
  TMP="$(mktemp -d /tmp/v43dry.XXXXXX)"; mkdir -p "$TMP/osf/v43" "$TMP/mock"
  cp -R osf/v43/registries osf/v43/anchor osf/v43/scripts "$TMP/osf/v43/"
  offline "$PY" - "$TMP" <<'PYEOF'
import json, sys, os
t = sys.argv[1]
terms = json.load(open(os.path.join(t, "osf/v43/registries/terms_v0_43.json")))["chosen"]
sim = {"seed": 7, "noise": 0.05, "terms": {v["term"]: {"base": 40 + (i % 50), "trend": 0.002} for i, v in enumerate(terms.values())}}
json.dump(sim, open(os.path.join(t, "mock/_sim.json"), "w"))
print(f"   mock world: {len(sim['terms'])} terms")
PYEOF
  if [ "$KIND" = snapshot ]; then D="${WHEN:-2027-01-01}"; CMD=(snapshot); OUT="snapshot_$D"
  else D="${WHEN:-2027-03-10}"; CMD=(stage2-pull --n 1); OUT="stage2_1"; fi
  offline "$PY" "$TMP/osf/v43/scripts/acquire_trends_v0_43.py" "${CMD[@]}" --root "$TMP" --mock "$TMP/mock" \
     --tag-check present --now "${D}T15:00:00Z" --sleep 0; RC=$?
  NF=$(ls "$TMP/osf/v43/data/trends_raw/$OUT" 2>/dev/null | wc -l | tr -d ' ')
  [ $RC -eq 0 ] && ok "rehearsal ${CMD[*]} as of $D: exit 0, $NF files in data/trends_raw/$OUT (temp copy $TMP)" || bad "rehearsal exit $RC"
  summary; say "Dry run only: no SerpAPI request, no commit, no upload."; exit 0
fi

# ------------------------------------------------------------------ real run
[ "${FAILS:-0}" -eq 0 ] || die "a check failed; nothing sent"
if [ "$KIND" = snapshot ]; then CMD=(snapshot); else CMD=(stage2-pull --n "$N"); fi
confirm_go "v0.43 ${CMD[*]}: 28 (snapshot) or 28 per pull SerpAPI requests on the free plan"
caffeinate -i "$PY" "$A" "${CMD[@]}"; RC=$?
case $RC in 0) ok "done" ;; 2) die "REFUSED by a guard (exit 2); nothing sent. Runbook F1." 2 ;; 3) say "FAILED mid-way (exit 3). Runbook F2." ;; *) say "exit $RC. Runbook F4." ;; esac
OUTDIR=$(ls -d osf/v43/data/trends_raw/${STEP}* 2>/dev/null | tail -1)
[ -n "$OUTDIR" ] && ok "output: $OUTDIR ($(ls "$OUTDIR" | wc -l | tr -d ' ') files)" || bad "no output folder found"
git add osf/v43/data/trends_raw && git commit -q -m "v0.43 ${STEP} run-time records (exit ${RC})" && ok committed || bad "commit failed"
git push -q origin v0.43 && ok "pushed v0.43" || bad "push failed"
if [[ "$T" < "2027-02-19" ]] && [ -n "$OUTDIR" ]; then
  confirm_go "deposit $OUTDIR to OSF ec6wh v43/data/trends_raw/$(basename "$OUTDIR") (before ec6wh turns read-only)"
  "$PY" "$(osf_deposit_path)" "$OUTDIR" "v43/data/trends_raw/$(basename "$OUTDIR")" --dry-run --receipt "$LOG_DIR/${STEP}_osf_dry.json" --sums "$LOG_DIR/${STEP}.SHA256SUMS" \
   && "$PY" "$(osf_deposit_path)" "$OUTDIR" "v43/data/trends_raw/$(basename "$OUTDIR")" --receipt "$LOG_DIR/${STEP}_osf_receipt.json" --sums "$LOG_DIR/${STEP}.SHA256SUMS" \
   && ok "on OSF, verified" || bad "OSF deposit incomplete; re-run (runbook F5)"
else say "After Feb 18: the snapshot stays in git and goes to Zenodo with the v0.43 Stage 2 record (RB-03)."; fi
summary; exit $RC

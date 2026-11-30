#!/usr/bin/env bash
# Arm A (SEO outcome pulls, DataForSEO): pull 2 (Mon 2027-01-04) or pull 3 (Mon 2027-03-01).
# Runbook: runbooks/RB-01_arm_a_pulls.md.  Calls the locked scripts on branch arma-seo-prereg (tag arm-a-prereg-r1).
#   runbooks/bin/arm_a_pull.sh --pull 2 --dry-run
#   runbooks/bin/arm_a_pull.sh --pull 2 --go
. "$(dirname "$0")/_lib.sh"
usage() { say "usage: arm_a_pull.sh --pull 2|3 (--dry-run|--go)"; usage_common; }
parse_mode "$@"
set -- ${ARGS[@]+"${ARGS[@]}"}
PULL=""
while [ $# -gt 0 ]; do case "$1" in --pull) PULL="$2"; shift 2 ;; *) usage; exit 64 ;; esac; done
case "$PULL" in 2|3) ;; *) usage; exit 64 ;; esac
start_log "arm_a_pull${PULL}"

BR=arma-seo-prereg
W="$(need_wt $BR)" || exit 2
cd "$W" || exit 2
S=osf/arm_a/scripts

say "1. Branch, lock tag and anchor"
git -C "$W" merge-base --is-ancestor 2205e8a HEAD && ok "branch $BR contains the lock anchor commit 2205e8a" || bad "branch $BR does not contain 2205e8a"
git -C "$W" rev-parse -q --verify refs/tags/arm-a-prereg-r1 >/dev/null && ok "tag arm-a-prereg-r1 present" || bad "tag arm-a-prereg-r1 missing locally (git fetch --tags)"
[ -f osf/arm_a/anchor/osf_anchor_arm_a.json ] && ok "lock anchor file present" || bad "lock anchor osf/arm_a/anchor/osf_anchor_arm_a.json missing"
[ -z "$(git status --porcelain -- osf/arm_a/scripts osf/arm_a/registries)" ] && ok "locked scripts and registries unchanged" || bad "local changes in osf/arm_a/scripts or registries (never edit after the lock)"

say "2. Offline tests (no network, keys removed)"
if offline "$PY" osf/arm_a/tests/run_all_arm_a.py > /tmp/arm_a_tests.$$ 2>&1; then ok "tests: $(grep -v '^[[:space:]]*$' /tmp/arm_a_tests.$$ | tail -2 | tr '\n' ' ')"; else bad "tests failed: see /tmp/arm_a_tests.$$"; fi

say "3. Cost plan for pull $PULL (no request)"
offline "$PY" $S/pull_arm_a.py --pull "$PULL" --plan
SPENT=$(offline "$PY" -c "import sys; sys.path.insert(0,'$S'); import pull_arm_a as p; print(f'{p.spent():.4f}')")
say "   spent so far (sum of manifest cost fields, all pulls): \$$SPENT   per-pull limit \$13.00   hard stop \$48.00"
PREV=$((PULL-1))
[ -f "osf/arm_a/data/raw/pull${PREV}/manifest_pull${PREV}.csv" ] && ok "pull $PREV manifest exists" || bad "pull $PREV manifest missing (pull $PREV must have run first)"
[ -f "osf/arm_a/data/raw/pull${PULL}/manifest_pull${PULL}.csv" ] && bad "pull $PULL already has a manifest: it ran already (a pull runs whole or not at all)" || ok "pull $PULL not yet run"

say "4. Date window and machine"
WIN=$(offline "$PY" -c "import sys; sys.path.insert(0,'$S'); import params_arm_a as P; s=P.PULLS[$PULL]; print(s['planned'], s['latest'])")
set -- $WIN; PLANNED=$1; LATEST=$2; T=$(today)
if [[ "$T" < "$PLANNED" ]]; then
  if [ "$MODE" = go ]; then bad "today $T is before the planned day $PLANNED"; else warn "today $T is before the planned day $PLANNED (fine for a dry run)"; fi
elif [[ "$T" > "$LATEST" ]]; then bad "today $T is after the last allowed day $LATEST: do not pull; see runbook, failure F3"
else ok "today $T inside the window $PLANNED .. $LATEST"; fi
OTH="$(other_paid_running)"; [ -z "$OTH" ] && ok "no other paid collection running" || bad "another paid collection is running: $OTH"
if [ "$MODE" = go ]; then need_env DATAFORSEO_LOGIN DATAFORSEO_PASSWORD
else for v in DATAFORSEO_LOGIN DATAFORSEO_PASSWORD; do [ -n "${!v:-}" ] && ok "env $v is set in your shell (not passed to the dry run)" || warn "env $v not set in this shell"; done; fi

if [ "$MODE" = dry ]; then summary; say "Dry run only: no DataForSEO request, no commit, no upload."; exit 0; fi

# ------------------------------------------------------------------ real run
[ "${FAILS:-0}" -eq 0 ] || die "a check failed; nothing sent (runbook, failures)"
confirm_go "pull $PULL: about 76 DataForSEO requests, the cost printed above, from this Mac"
caffeinate -i "$PY" $S/pull_arm_a.py --pull "$PULL" --collect; RC=$?
case $RC in
  0) ok "pull $PULL complete" ;;
  2) die "REFUSED before any request (exit 2). Nothing was spent. Runbook, failure F1." 2 ;;
  3) say "STOPPED by a limit or check (exit 3). Data so far is kept. Runbook, failure F2."; ;;
  *) say "unexpected exit $RC. Runbook, failure F4." ;;
esac
SP=$(offline "$PY" -c "import sys; sys.path.insert(0,'$S'); import pull_arm_a as p; print(f'{p.spent($PULL):.4f} {p.spent():.4f}')")
say "spent this pull / all pulls: $SP"
git add "osf/arm_a/data/raw/pull${PULL}" && git commit -q -m "arm A pull ${PULL} raw responses and manifest (exit ${RC})" && ok "committed" || bad "commit failed"
git push -q origin "$BR" && ok "pushed $BR" || bad "push failed (retry: git -C $W push origin $BR)"
if [ "$PULL" = 2 ]; then
  confirm_go "deposit pull 2 to OSF ec6wh arm_a/data/raw/pull2 (dry run first)"
  "$PY" "$(osf_deposit_path)" "osf/arm_a/data/raw/pull2" "arm_a/data/raw/pull2" --dry-run \
    --receipt "$LOG_DIR/arm_a_pull2_osf_dry.json" --sums "$LOG_DIR/arm_a_pull2.SHA256SUMS" || die "OSF dry run failed; deposit later with runbooks/bin/ec6wh_final.sh"
  "$PY" "$(osf_deposit_path)" "osf/arm_a/data/raw/pull2" "arm_a/data/raw/pull2" \
    --receipt "$LOG_DIR/arm_a_pull2_osf_receipt.json" --sums "$LOG_DIR/arm_a_pull2.SHA256SUMS" && ok "on OSF, verified" || bad "OSF deposit incomplete; re-run the same command"
else
  say "Pull 3 is after Feb 19: it goes to Zenodo with the arm A data record (runbook RB-03), not to ec6wh."
fi
summary
exit $RC

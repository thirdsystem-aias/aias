#!/usr/bin/env bash
# t6 three-month wave (provisional v0.47; collection Fri 2027-02-12 06:00 UTC to Mon 2027-02-15 05:59 UTC).
# Runbook: runbooks/RB-05_t6_wave.md. Calls the forked t5 scripts: before the lock on branch t6-prep-r2
# (osf/t6_draft/scripts), after the lock on branch v0.47 (osf/v47/scripts).
#   runbooks/bin/t6.sh check   --dry-run            # tests + call matrix + cost estimate, nothing sent
#   runbooks/bin/t6.sh collect --go                 # the collection (resumable: run the same command again)
#   runbooks/bin/t6.sh collect --go --approve-80 "Pablo, <date time>: ok past 80"
#   runbooks/bin/t6.sh collect --go --approve-projection "Pablo, <date time>: ok"
#   runbooks/bin/t6.sh seal    --go                 # commit raw data, tag v0.47-acquisition-locked, push
. "$(dirname "$0")/_lib.sh"
usage() { say "usage: t6.sh check|collect|seal (--dry-run|--go) [--ref BRANCH] [--approve-80 NOTE] [--approve-projection NOTE]"; usage_common; }
parse_mode "$@"
set -- ${ARGS[@]+"${ARGS[@]}"}
ACT="${1:-}"; shift || true
REF=""; A80=""; APJ=""
while [ $# -gt 0 ]; do case "$1" in --ref) REF="$2"; shift 2 ;; --approve-80) A80="$2"; shift 2 ;; --approve-projection) APJ="$2"; shift 2 ;; *) usage; exit 64 ;; esac; done
case "$ACT" in check|collect|seal) ;; *) usage; exit 64 ;; esac
start_log "t6_${ACT}"

LOCKED=0
git -C "$AIAS" rev-parse -q --verify refs/heads/v0.47 >/dev/null && LOCKED=1
REF="${REF:-$([ $LOCKED = 1 ] && echo v0.47 || echo t6-prep-r2)}"
say "1. Where t6 stands (branch used: $REF)"
git -C "$AIAS" rev-parse -q --verify refs/tags/v0.45-acquisition-locked >/dev/null && ok "t5 collected (tag v0.45-acquisition-locked)" || warn "t5 not sealed yet (tag v0.45-acquisition-locked missing): t6 r2 cannot be filled"
git -C "$AIAS" rev-parse -q --verify refs/tags/v0.47-prereg-r1 >/dev/null && ok "t6 LOCKED (tag v0.47-prereg-r1)" || warn "t6 not locked (no tag v0.47-prereg-r1): collection will refuse"
T=$(today)
for d in "2027-02-05 vendor re-check (models, prices)" "2027-02-10 lock at the latest (24 h rule)" "2027-02-11 availability record" "2027-02-12 window opens 06:00 UTC" "2027-02-15 window closes 05:59 UTC"; do say "   ${d%% *}  ${d#* }"; done

if [ "$ACT" = check ] || [ "$MODE" = dry ]; then
  say "2. Offline tests and dry run in a throw-away clone of $REF (keys removed)"
  C="$(scratch_checkout "$REF")" || exit 2
  SD=osf/v47/scripts; [ -d "$C/$SD" ] || SD=osf/t6_draft/scripts
  (cd "$C" && offline "$PY" $SD/tests/run_all_v0_47.py > /tmp/t6_tests.$$ 2>&1) && ok "tests: $(grep RESULT /tmp/t6_tests.$$)" || bad "tests failed: /tmp/t6_tests.$$"
  (cd "$C" && AIAS_ROOT="$C" offline "$PY" $SD/acquire_v0_47.py --dry-run) ; RC=$?
  [ $RC -eq 0 ] && ok "acquire --dry-run exit 0 (nothing sent)" || bad "acquire --dry-run exit $RC"
  grep -q -E "^MODELS_REVERIFIED = True" "$C/$SD/acquire_v0_47.py" && ok "MODELS_REVERIFIED = True" || warn "MODELS_REVERIFIED is not True: --collect refuses until the Feb ~5 vendor re-check is written into the locked revision"
  [ -f "$C/osf/v47/data/t6_availability_v0_47.json" ] && ok "availability record present" || warn "availability record osf/v47/data/t6_availability_v0_47.json missing (made 2027-02-11)"
  rm -rf "$(dirname "$C")"
  [ "$MODE" = dry ] && { summary; say "Dry run only: no model call, no commit, no upload."; exit 0; }
  summary; exit 0
fi

# ------------------------------------------------------------------ real steps (branch v0.47 only)
[ $LOCKED = 1 ] || die "branch v0.47 does not exist: t6 is not locked. Nothing to collect (runbook F1)."
W="$(need_wt v0.47)" || exit 2
cd "$W" || exit 2
case "$ACT" in
  collect)
    OTH="$(other_paid_running)"; [ -z "$OTH" ] || die "another paid collection is running: $OTH"
    [ -n "${GOOGLE_API_KEY:-}${GEMINI_API_KEY:-}" ] && ok "env GOOGLE_API_KEY or GEMINI_API_KEY set" || bad "env GOOGLE_API_KEY / GEMINI_API_KEY not set"
    need_env ANTHROPIC_API_KEY OPENAI_API_KEY
    [ "${FAILS:-0}" -eq 0 ] || die "a check failed; nothing sent"
    X=(); [ -n "$A80" ] && X=(--approve-past-80 "$A80"); [ -n "$APJ" ] && X=(--approve-projection "$APJ")
    confirm_go "t6 collection: up to 1,056 paid calls; pause at \$80, hard stop at \$100 (budget guard)"
    caffeinate -i "$PY" osf/v47/scripts/acquire_v0_47.py --collect ${X[@]+"${X[@]}"}; RC=$?
    case $RC in
      0) ok "collection complete. Next: runbooks/bin/t6.sh seal --go" ;;
      5) say "PAUSED (\$80 or projection rule, exit 5). Pablo decides: re-run with --approve-80 or --approve-projection and a dated note, or stop. Runbook F3." ;;
      6) say "STOPPED (\$100 hard stop or window closed, exit 6). Do not re-run. Runbook F4." ;;
      *) say "exit $RC: refused or crashed. Re-running the same command resumes (append-only). Runbook F2." ;;
    esac; exit $RC ;;
  seal)
    confirm_go "commit osf/v47/data, tag v0.47-acquisition-locked, push branch and tag"
    git add osf/v47/data && git commit -q -m "t6 (v0.47) acquisition data" && ok committed || warn "nothing to commit"
    git tag v0.47-acquisition-locked && git push -q origin v0.47 v0.47-acquisition-locked && ok "tag pushed" || bad "tag/push failed"
    say "Outputs go to Zenodo (RB-03), linked to the t6 registration; not to ec6wh (read-only from Feb 19)."
    summary ;;
esac

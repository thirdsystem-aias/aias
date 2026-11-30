#!/usr/bin/env bash
# The January move: a new study's pre-registration to OSF Registries, its outputs to Zenodo, linked both ways.
# Runbook: runbooks/RB-03_january_move.md. Calls scripts/january_move/*.py on branch january-move (0d47d5a).
#   runbooks/bin/january_move.sh plan     --manifest M                      --dry-run
#   runbooks/bin/january_move.sh register --manifest M --attach PREREG.pdf  --go   (private draft, deletable)
#   runbooks/bin/january_move.sh submit   --id DRAFT_ID                     --go   (PUBLIC, irreversible)
#   runbooks/bin/january_move.sh zenodo   --manifest M                      --go   (draft, reserved DOI)
#   runbooks/bin/january_move.sh publish  --id DEPOSITION_ID                --go   (PUBLIC, irreversible)
#   runbooks/bin/january_move.sh link     --registration GUID --doi 10.5281/zenodo.N --type data|analytic_code|papers --go
. "$(dirname "$0")/_lib.sh"
usage() { say "usage: january_move.sh plan|register|submit|zenodo|publish|link [options] (--dry-run|--go)"; usage_common; }
parse_mode "$@"
set -- ${ARGS[@]+"${ARGS[@]}"}
ACT="${1:-}"; shift || true
MAN=""; ATT=""; ID=""; REG=""; DOI=""; TYP=""
while [ $# -gt 0 ]; do case "$1" in
  --manifest) MAN="$2"; shift 2 ;; --attach) ATT="$2"; shift 2 ;; --id) ID="$2"; shift 2 ;;
  --registration) REG="$2"; shift 2 ;; --doi) DOI="$2"; shift 2 ;; --type) TYP="$2"; shift 2 ;;
  *) usage; exit 64 ;; esac; done
case "$ACT" in plan|register|submit|zenodo|publish|link) ;; *) usage; exit 64 ;; esac
start_log "january_move_${ACT}"

W="$(need_wt january-move)" || exit 2
J="$W/scripts/january_move"
MAN="${MAN:-$J/examples/test_manifest.json}"
RCPT="$LOG_DIR/jm_${ACT}_$(date -u +%Y%m%dT%H%M%SZ).json"

say "1. Scripts and offline tests"
git -C "$W" merge-base --is-ancestor 0d47d5a HEAD && ok "january-move contains 0d47d5a" || bad "january-move does not contain 0d47d5a"
if offline "$PY" -m unittest discover -s "$J/tests" > /tmp/jm_tests.$$ 2>&1; then ok "tests: $(grep -E '^(Ran|OK)' /tmp/jm_tests.$$ | tr '\n' ' ')"; else bad "tests failed: /tmp/jm_tests.$$"; fi
case "$ACT" in plan|register|zenodo) [ -f "$MAN" ] && ok "manifest $MAN" || bad "manifest not found: $MAN" ;; esac

say "2. Plan (both scripts, dry run, keys removed)"
if [ -f "$MAN" ]; then
  (cd "$J" && offline "$PY" osf_registration.py plan --manifest "$MAN") && ok "OSF registration plan printed" || bad "OSF plan failed"
  (cd "$J" && offline "$PY" zenodo_deposit.py plan --manifest "$MAN") && ok "Zenodo plan printed" || bad "Zenodo plan failed"
fi
T=$(today)
[[ "$T" < "2027-01-01" ]] && [ "$ACT" = submit ] && warn "before 2027-01-01: a 2026 lock still goes to ec6wh (CLAUDE.md, Deposit convention rule 2)"

if [ "$MODE" = dry ]; then summary; say "Dry run only: no OSF or Zenodo call."; exit 0; fi

# ------------------------------------------------------------------ real steps (each asks for GO)
[ "${FAILS:-0}" -eq 0 ] || die "a check failed; nothing sent"
cd "$J" || exit 2
case "$ACT" in
  plan) say "plan has no real step"; ;;
  register) [ -f "$ATT" ] || die "--attach PRE_REGISTRATION.pdf required"
    need_env OSF_TOKEN; confirm_go "create a PRIVATE OSF draft registration (deletable) from $MAN"
    "$PY" osf_registration.py create-draft --manifest "$MAN" --attach "$ATT" --execute --receipt "$RCPT" ;;
  submit) [ -n "$ID" ] || die "--id DRAFT_ID required"
    need_env OSF_TOKEN; confirm_go "SUBMIT draft $ID: it becomes a PUBLIC registration with a DOI. Irreversible. Pablo's go for this study recorded?"
    "$PY" osf_registration.py submit --id "$ID" --execute --confirm-public "$ID" --receipt "$RCPT" ;;
  zenodo) confirm_go "create a Zenodo DRAFT (reserved DOI, deletable) from $MAN"
    "$PY" zenodo_deposit.py create --manifest "$MAN" --execute --receipt "$RCPT" ;;
  publish) [ -n "$ID" ] || die "--id DEPOSITION_ID required"
    confirm_go "PUBLISH Zenodo deposition $ID. Irreversible (files can never change). Pablo's go recorded?"
    "$PY" zenodo_deposit.py publish --id "$ID" --execute --confirm-publish "$ID" --receipt "$RCPT" ;;
  link) [ -n "$REG" ] && [ -n "$DOI" ] && [ -n "$TYP" ] || die "--registration, --doi and --type required"
    need_env OSF_TOKEN; confirm_go "add resource $DOI ($TYP) to registration $REG"
    "$PY" osf_registration.py add-resource --registration "$REG" --doi "$DOI" --type "$TYP" --execute --receipt "$RCPT" ;;
esac
RC=$?
[ $RC -eq 0 ] && ok "done; receipt $RCPT" || bad "exit $RC; receipt (if any) $RCPT; runbook failures"
summary

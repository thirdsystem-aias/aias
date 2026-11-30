#!/usr/bin/env bash
# Keepa month (licensed Amazon sales rank, March 2027). Pablo's spend; needs his go. Runbook: RB-06_keepa_month.md.
# Today NO Keepa script, amendment or price exists in the repo: this wrapper checks the preconditions and refuses
# to collect until they exist. It never browses Amazon (CLAUDE.md, "Amazon data").
#   runbooks/bin/keepa_month.sh --dry-run
#   runbooks/bin/keepa_month.sh --go --go-note "Pablo, <date time>: go, budget \$X"
. "$(dirname "$0")/_lib.sh"
usage() { say "usage: keepa_month.sh (--dry-run|--go) [--go-note TEXT]"; usage_common; }
parse_mode "$@"
set -- ${ARGS[@]+"${ARGS[@]}"}
NOTE=""
while [ $# -gt 0 ]; do case "$1" in --go-note) NOTE="$2"; shift 2 ;; *) usage; exit 64 ;; esac; done
start_log "keepa_month"
SCRIPT=osf/v43/scripts/acquire_keepa_v0_43.py        # expected name (keeps the acquire_ form the paid-collection guard sees)

W="$(wt_for v0.43)"
[ -n "$W" ] && ok "v0.43 worktree: $W" || bad "no v0.43 worktree"
say "1. Decision and budget"
if [ -n "$NOTE" ]; then ok "go note given: $NOTE"; else warn "no --go-note: Pablo's go (spend and account) is required before any Keepa step"; fi
say "   cost: NOT FIXED. No locked pre-registration or run log prices it. Cap: the \$100-per-paper rule (CLAUDE.md, Collection budget)."
say "2. Pre-registration amendment (v0.43, dated, deposited BEFORE the Keepa pull; AIAS 4.0 pre-reg s8)"
AM=$(ls "$W"/osf/v43/prereg/amendments/*[Kk]eepa* 2>/dev/null | head -1)
[ -n "$AM" ] && ok "amendment file: $AM" || bad "no Keepa amendment in osf/v43/prereg/amendments/ (hypotheses, outcome, product mapping, categories, cost)"
T=$(today)
[[ "$T" < "2027-02-19" ]] && say "   it can still go to ec6wh v43/prereg/amendments until 2027-02-18; after that: OSF Registries (RB-03), linked to v0.43" \
                         || say "   after 2027-02-18 it must go to OSF Registries (RB-03), linked to the v0.43 pre-registration"
say "3. Account and script"
[ -n "${KEEPA_API_KEY:-}" ] && ok "env KEEPA_API_KEY set (value not shown)" || bad "env KEEPA_API_KEY not set (Pablo buys the Keepa month, then stores the key like the others)"
[ -n "$W" ] && [ -f "$W/$SCRIPT" ] && ok "collection script $SCRIPT present" || bad "collection script $SCRIPT does not exist: it has to be built and tested (a Claude or developer run) before March"
OTH="$(other_paid_running)"; [ -z "$OTH" ] && ok "no paid collection running" || warn "paid collection running: $OTH"

if [ "$MODE" = dry ]; then summary; say "Dry run only: nothing bought, nothing requested."; exit 0; fi
[ -n "$NOTE" ] || die "--go-note with Pablo's go is required"
[ "${FAILS:-0}" -eq 0 ] || die "preconditions missing; nothing requested (runbook F1)"
cd "$W" || exit 2
"$PY" "$SCRIPT" --dry-run || die "Keepa script dry run failed"
confirm_go "Keepa collection under the amendment, Pablo's go: $NOTE"
caffeinate -i "$PY" "$SCRIPT" --collect; RC=$?
git add osf/v43/data && git commit -q -m "v0.43 Keepa month records (exit $RC)" && git push -q origin v0.43
summary; exit $RC

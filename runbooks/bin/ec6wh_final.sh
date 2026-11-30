#!/usr/bin/env bash
# Everything that must reach OSF ec6wh before it turns read-only (Fri 2027-02-19). Runbook: RB-04_ec6wh_before_feb19.md.
# Reads runbooks/ec6wh_final_list.tsv. Deposits only git-TRACKED files of each folder (never drafts, caches or
# untracked staging), through osf_deposit.py (plan, upload missing, verify by SHA-256; never deletes or overwrites).
#   runbooks/bin/ec6wh_final.sh --dry-run                 # offline: what exists locally, what is still missing
#   runbooks/bin/ec6wh_final.sh --go --verify             # read-only OSF listing: match / missing per row
#   runbooks/bin/ec6wh_final.sh --go --only t5-v045,arma-pull2   # deposit those rows (asks GO per row)
. "$(dirname "$0")/_lib.sh"
usage() { say "usage: ec6wh_final.sh (--dry-run|--go) [--verify] [--only id1,id2]"; usage_common; }
parse_mode "$@"
set -- ${ARGS[@]+"${ARGS[@]}"}
ONLY=""; VERIFY=0
while [ $# -gt 0 ]; do case "$1" in --only) ONLY=",$2,"; shift 2 ;; --verify) VERIFY=1; shift ;; *) usage; exit 64 ;; esac; done
start_log "ec6wh_final"
LIST="$RB_DIR/ec6wh_final_list.tsv"
T=$(today)
DEP="$(osf_deposit_path)"
[ -f "$DEP" ] && ok "osf_deposit.py: $DEP" || bad "osf_deposit.py not found ($OSF_DEPOSIT or $OSF_DEPOSIT_VENDORED)"
if [[ "$T" > "2027-02-18" ]]; then say "ec6wh is read-only from 2027-02-19: nothing more can be deposited there. Use RB-03 (Zenodo)."; fi
[ "$MODE" = go ] && need_env OSF_TOKEN

stage() {   # stage WT LOCAL -> prints a temp dir holding only the tracked files of LOCAL (relative layout kept)
  local wt="$1" loc="$2" st; st="$(mktemp -d /tmp/ec6wh_stage.XXXXXX)"
  "$PY" - "$wt" "$loc" "$st" <<'PYEOF'
import os, shutil, subprocess, sys
wt, loc, st = sys.argv[1:4]
files = subprocess.run(["git", "-C", wt, "ls-files", "--", loc], capture_output=True, text=True).stdout.split("\n")
n = 0
for f in filter(None, files):
    if "__pycache__" in f or f.endswith(".DS_Store") or "/_osf_stage_draft/" in f:
        continue
    rel = os.path.basename(f) if os.path.isfile(os.path.join(wt, loc)) else os.path.relpath(f, loc)
    os.makedirs(os.path.dirname(os.path.join(st, rel)) or st, exist_ok=True)
    shutil.copy2(os.path.join(wt, f), os.path.join(st, rel)); n += 1
print(st, n)
PYEOF
}

say "id | branch | local | files tracked / untracked | remote | due | status"
while IFS=$'\t' read -r ID BR LOC REM DUE WHAT; do
  case "$ID" in ''|\#*) continue ;; esac
  [ -z "$ONLY" ] || case "$ONLY" in *",$ID,"*) ;; *) continue ;; esac
  W="$(wt_for "$BR")"
  if [ -z "$W" ]; then
    if git -C "$AIAS" rev-parse -q --verify "refs/heads/$BR" >/dev/null; then warn "$ID: branch $BR has no worktree (git -C ~/aias worktree add ~/aias/_worktrees/$BR $BR)"
    else warn "$ID: branch $BR does not exist yet"; fi; continue; fi
  if [ ! -e "$W/$LOC" ]; then
    if [[ "$T" > "$DUE" ]] || [[ "$T" > "2027-02-07" ]]; then bad "$ID: $LOC missing in $BR, due $DUE ($WHAT)"
    else say "  [NOT YET] $ID: $LOC not produced yet; due $DUE | $WHAT"; fi; continue; fi
  NT=$(git -C "$W" ls-files -- "$LOC" | grep -v -c -E "__pycache__|\.DS_Store|/_osf_stage_draft/")
  NU=$(git -C "$W" ls-files --others --exclude-standard -- "$LOC" | wc -l | tr -d ' ')
  [ "$NU" -gt 0 ] && warn "$ID: $NU untracked file(s) under $LOC are NOT deposited (commit them first if they belong)"
  ok "$ID | $BR | $LOC | $NT tracked / $NU untracked | ec6wh:$REM | due $DUE"
  if [ "$MODE" = dry ]; then read -r ST N < <(stage "$W" "$LOC"); say "     rehearsal: staged $N tracked file(s) in $ST (local only)"; rm -rf "$ST"; fi
  if [ "$MODE" = go ]; then
    read -r ST N < <(stage "$W" "$LOC")
    say "     staged $N file(s) in $ST"
    "$PY" "$DEP" "$ST" "$REM" --dry-run --receipt "$LOG_DIR/${ID}_plan.json" --sums "$LOG_DIR/${ID}.SHA256SUMS" < /dev/null; RC=$?
    if [ $VERIFY -eq 1 ]; then [ $RC -eq 0 ] && ok "$ID planned (see match/upload counts above)" || bad "$ID plan exit $RC"; continue; fi
    [ $RC -eq 3 ] && { bad "$ID: files differ on OSF; not overwritten (runbook F2)"; continue; }
    confirm_go "upload the missing files of $ID to ec6wh:$REM" < /dev/tty
    "$PY" "$DEP" "$ST" "$REM" --receipt "$LOG_DIR/${ID}_receipt.json" --sums "$LOG_DIR/${ID}.SHA256SUMS" < /dev/null && ok "$ID verified on OSF" || bad "$ID deposit exit $? (re-run the same command; runbook F3)"
  fi
done < "$LIST"
summary

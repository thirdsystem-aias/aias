#!/bin/zsh
# v1.22 C11 re-audit (Part II pass 3): guarded start. Written Tue 2026-12-01 (branch v1.22-reaudit-kit). NOT ARMED.
#
#   zsh start_reaudit.sh                 check once; start pass 3 only if every refusal check passes, else exit 3
#   zsh start_reaudit.sh --wait          poll every REAUDIT_POLL_S (600) until eligible, then start; gives up after
#                                        REAUDIT_NOT_AFTER (the "armed" form -- not used by the prep lane)
#   zsh start_reaudit.sh --stub 'CMD'    rehearsal: run CMD (in place of the collector) after the same checks
#
# Launch it detached, e.g.  nohup zsh start_reaudit.sh > ~/aias/_worktrees/_runner_tmp/v122_reaudit/start.out 2>&1 &
# Real command (runbook step 1, v1.22-pipeline rehearsal/RUNBOOK_v1.22.md l.41-47; protocol "nice -n 10"):
#   cd <pipeline>/osf/methodology/v1_22/postlock/scripts && nice -n 10 python3 -u reaudit_pass3_v1_22.py --collect
# caffeinate runs as a separate process (-w PID) so its command line does not contain the collector's.
setopt no_unset pipe_fail
KIT=${0:A:h}
PIPE=${REAUDIT_PIPELINE:-$HOME/aias/_worktrees/v1.22-pipeline}
LOGDIR=${REAUDIT_LOG_DIR:-$HOME/aias/_worktrees/_runner_tmp/v122_reaudit}
STATUS=$LOGDIR/status.json
POLL=${REAUDIT_POLL_S:-600}
MODE=once; STUB=""
while (( $# )); do
  case $1 in
    --wait) MODE=wait ;;
    --stub) STUB=$2; shift ;;
    *) print -u2 "unknown arg $1"; exit 2 ;;
  esac; shift
done
mkdir -p $LOGDIR
TS=$(date -u +%Y%m%dT%H%M%SZ)
RUNLOG=$LOGDIR/run_$TS.log
log() { print "$(date -u +%FT%TZ) $*" | tee -a $RUNLOG }
status() {  # status <state> [key=value ...]
  python3 - "$STATUS" "$@" <<'PY'
import json, sys, datetime, os
path, state, kv = sys.argv[1], sys.argv[2], sys.argv[3:]
try:
    st = json.load(open(path))
except Exception:
    st = {}
st.update({"state": state, "updated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()})
for x in kv:
    k, _, v = x.partition("=")
    st[k] = v
st.setdefault("history", []).append([st["updated_utc"], state])
tmp = path + ".tmp"
json.dump(st, open(tmp, "w"), indent=2)
os.replace(tmp, path)
PY
}
if ! mkdir $LOGDIR/.lock 2>/dev/null; then
  print -u2 "REFUSED: another start_reaudit.sh holds $LOGDIR/.lock (remove it only if no such process runs)"; exit 4
fi
trap 'rmdir $LOGDIR/.lock 2>/dev/null' EXIT
[[ -f $STATUS ]] && mv $STATUS $LOGDIR/status_prev_$TS.json
status checking mode=$MODE stub=${STUB:-none} run_log=$RUNLOG pipeline=$PIPE
log "start_reaudit.sh mode=$MODE stub=${STUB:-none} pipeline=$PIPE"
while true; do
  PF=$LOGDIR/preflight_$(date -u +%Y%m%dT%H%M%SZ).json
  REAUDIT_PIPELINE=$PIPE python3 $KIT/reaudit_preflight.py > $PF; rc=$?
  REF=$(python3 -c 'import json,sys; print(",".join(json.load(open(sys.argv[1]))["refusals"]))' $PF 2>/dev/null)
  if (( rc == 0 )); then log "preflight eligible ($PF)"; break; fi
  log "preflight REFUSED: $REF ($PF)"
  if [[ $MODE == once ]] || print -r -- "$REF" | grep -q -E "clock_not_after|records_absent|pinned|manifest|prereg_tag"; then
    status refused refusals=$REF preflight=$PF; exit 3
  fi
  status waiting refusals=$REF preflight=$PF
  sleep $POLL
done
cd $PIPE/osf/methodology/v1_22/postlock/scripts || { status failed reason=no_scripts_dir; exit 5 }
COLLOG=$LOGDIR/collect_$TS.log
if [[ -n $STUB ]]; then
  nice -n 10 zsh -c "$STUB" > $COLLOG 2>&1 &
else
  nice -n 10 python3 -u reaudit_pass3_v1_22.py --collect > $COLLOG 2>&1 &
fi
PID=$!
(nohup caffeinate -dimsu -w $PID > /dev/null 2>&1 &)
status running pid=$PID collect_log=$COLLOG started_utc=$(date -u +%FT%TZ) preflight=$PF
log "collector started pid=$PID log=$COLLOG"
wait $PID; RC=$?
log "collector exited rc=$RC"
if (( RC != 0 )); then
  status failed rc=$RC ended_utc=$(date -u +%FT%TZ) note="see RESTART_RESUME.md; collector log $COLLOG"
  exit 6
fi
PC=$LOGDIR/postcheck_$TS.json
PCARGS=(--pipeline $PIPE --out $PC); [[ -n ${REAUDIT_CHECK_DIR:-} ]] && PCARGS+=(--dir $REAUDIT_CHECK_DIR)
python3 $KIT/post_check_reaudit.py $PCARGS > $LOGDIR/postcheck_$TS.out 2>&1; PRC=$?
if (( PRC == 0 )); then
  status finished_checks_ok rc=0 ended_utc=$(date -u +%FT%TZ) postcheck=$PC
  log "post-check OK ($PC)"
else
  status finished_checks_failed rc=0 ended_utc=$(date -u +%FT%TZ) postcheck=$PC
  log "post-check FAILED ($PC)"; exit 7
fi

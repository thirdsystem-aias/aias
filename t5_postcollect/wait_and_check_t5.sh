#!/bin/zsh
# wait_and_check_t5.sh -- AIAS v0.45 (t5) post-collection chain. Waits for the collection to finish, then runs every
# precondition of the data lock (datalock_t5.sh --check-only: no process, no open batch, files, answered count,
# manifest, coder pin, J1 winner, key name, locked tests, BUDGET_EVENTS) and STOPS. It never tags, pushes, codes or
# scores: the locked order (prereg 4.6 items 4-5; LOCK_STEPS 12 before 13) puts the paid judge coding AFTER the
# acquisition tag is on origin, and that push is Pablo's gate (RUNBOOK_t5 step 2). Read-only for the repository
# (it runs git fetch; writes only under RUNTMP).
#
# Finished = the arm kit's status file says "state": "finished" (written after the window opened), OR the collection
# log's last invocation ended with "result: done|stop" (acquire_v0_45.py collect(), line 942), no acquire --collect
# process runs, and the log has been quiet for QUIET_MIN minutes (room for the re-run pass, LOCK_STEPS 11).
# "result: pause" = Pablo's OK needed: logged and notified once, then it keeps waiting.
#
# launch (once; single instance):
#   cd ~/aias/_worktrees/t5-postcollect && nohup caffeinate -i zsh t5_postcollect/wait_and_check_t5.sh \
#     > ~/aias/_worktrees/_runner_tmp/t5_postcollect_chain.out 2>&1 &
# result: RUNTMP/t5_postcollect_status.json ("result": "pass" | "refused" + reason) and the log RUNTMP/t5_postcollect_*.log
setopt pipefail no_nomatch
WT=${WT:-$HOME/aias/_worktrees/v0.45}
RUNTMP=${RUNTMP:-$HOME/aias/_worktrees/_runner_tmp}
KIT_STATUS=${KIT_STATUS:-$RUNTMP/t5_arm/status.json}
POLL=${POLL:-120}
QUIET_MIN=${QUIET_MIN:-10}
GIVE_UP_UTC=${GIVE_UP_UTC:-2026-12-07T12:00:00Z}
PC=${0:A:h}
CLOG=$RUNTMP/t5_postcollect_chain.log
PIDF=$RUNTMP/t5_postcollect_chain.pid
mkdir -p $RUNTMP
say() { print -r -- "$(date -u +%FT%TZ) $*" >> $CLOG }
notify() { osascript -e "display notification \"$1\" with title \"AIAS t5\"" >/dev/null 2>&1 }
if [[ -f $PIDF ]] && kill -0 $(cat $PIDF) 2>/dev/null; then print "already running: pid $(cat $PIDF)"; exit 1; fi
print $$ > $PIDF
trap 'rm -f $PIDF' EXIT
say "start pid $$; WT=$WT KIT_STATUS=$KIT_STATUS POLL=${POLL}s QUIET_MIN=$QUIET_MIN give-up $GIVE_UP_UTC"
LOGF=$WT/osf/v45/data/collect_v0_45.log
paused_told=0
kit_told=0

kit_state() {  # finished | <other> | none | stale:<x>
  [[ -f $KIT_STATUS ]] || { print none; return }
  python3 -c 'import json,os,sys,datetime as d
p=sys.argv[1]
try: s=json.load(open(p)).get("state")
except Exception as e: print("unreadable"); sys.exit()
w=d.datetime(2026,12,3,6,tzinfo=d.timezone.utc).timestamp()
print(s if os.path.getmtime(p)>=w or os.environ.get("REHEARSAL")=="1" else "stale:"+str(s))' $KIT_STATUS
}
while true; do
  now=$(date -u +%FT%TZ)
  [[ $now > $GIVE_UP_UTC ]] && { say "GIVE UP: no finished collection by $GIVE_UP_UTC"; notify "t5 chain gave up: collection not finished"; exit 4 }
  ks=$(kit_state)
  ls_=$( [[ -f $LOGF ]] && python3 $PC/budget_events_t5.py --log $LOGF --state || print none )
  procs=$(pgrep -fl "acquire_v[0-9][0-9_.]*\.py.*--collect")
  age=$( [[ -f $LOGF ]] && print $(( ($(date +%s) - $(stat -f %m $LOGF)) / 60 )) || print -1 )
  if [[ $ks == finished ]]; then say "finished per arm kit status ($KIT_STATUS)"; break; fi
  if [[ $ls_ == finished && -z $procs && $age -ge $QUIET_MIN ]]; then
    say "finished per collection log: $(grep -E '^result: ' $LOGF | tail -1 | cut -c1-120); no process; quiet ${age} min"; break
  fi
  if [[ $ls_ == paused && -z $procs && $paused_told == 0 ]]; then
    say "PAUSED: $(grep -E '^result: ' $LOGF | tail -1 | cut -c1-160) -- Pablo's OK needed (LOCK_STEPS 10)"
    notify "t5 collection PAUSED by the budget guard: Pablo's OK needed"; paused_told=1
  fi
  if [[ $ks == halted || $ks == refused || $ks == disarmed ]] && (( kit_told == 0 )); then
    say "ARM KIT $ks ($KIT_STATUS): $(python3 -c 'import json,sys; print(json.load(open(sys.argv[1])).get("reason") or "")' $KIT_STATUS 2>/dev/null | cut -c1-200) -- Pablo OK needed; still waiting"
    notify "t5 arm kit state=$ks (paused/stopped/failed): Pablo OK needed"; kit_told=1
  fi
  [[ $ks != halted && $ks != refused && $ks != disarmed ]] && kit_told=0
  [[ $ls_ != paused ]] && paused_told=0
  say "waiting: kit=$ks log=$ls_ procs=${procs:+yes}${procs:-none} log_age_min=$age"
  sleep $POLL
done
say "running datalock_t5.sh --check-only"
STATUS_OUT=$RUNTMP/t5_postcollect_status.json DATALOCK_LOG=$RUNTMP/t5_postcollect_$(date -u +%Y%m%dT%H%M%SZ).log \
  WT=$WT RUNTMP=$RUNTMP KIT_STATUS=$KIT_STATUS zsh $PC/datalock_t5.sh --check-only < /dev/null >> $CLOG 2>&1
ec=$?
say "check-only exit $ec: $(cat $RUNTMP/t5_postcollect_status.json 2>/dev/null | tr '\n' ' ' | cut -c1-300)"
if (( ec == 0 )); then notify "t5 collection finished; data-lock checks PASS. Next: datalock_t5.sh (GO prompts)"
else notify "t5 collection finished; data-lock checks REFUSED: see t5_postcollect_status.json"; fi
exit $ec

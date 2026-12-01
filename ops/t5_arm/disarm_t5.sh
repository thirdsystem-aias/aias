#!/bin/bash
# disarm_t5.sh -- stop the armed t5 waiter BEFORE the launch (ops/t5_arm/ARM_README.md). Nothing paid is touched.
#   ops/t5_arm/disarm_t5.sh                   before the launch: stop the waiter (status -> disarmed)
#   ops/t5_arm/disarm_t5.sh --monitor-only    after the launch: stop only the kit's monitor; the collection runs on
#   T5_ARM_DRY=1 [T5_ARM_STATE_DIR=...] ops/t5_arm/disarm_t5.sh   the same for a DRY rehearsal
# It never kills the paid collection. To stop that (a deliberate act): kill <collection_pid>; an interrupted run
# resumes with the locked step-10 command (ops/t5_arm/arm_t5.sh --resume), never re-sending an answered call.
set -u
RUNNER_TMP="$HOME/aias/_worktrees/_runner_tmp"
if [ "${T5_ARM_DRY:-0}" = 1 ]; then STATE="${T5_ARM_STATE_DIR:-$RUNNER_TMP/t5_arm_dry}"; else STATE="$RUNNER_TMP/t5_arm"; fi
S="$STATE/status.json"
[ -f "$S" ] || { echo "nothing to disarm: no $S"; exit 1; }
field() { python3 -c 'import json,sys; print(json.load(open(sys.argv[1])).get(sys.argv[2]) or "")' "$S" "$1"; }
STATE_NOW=$(field state); W=$(field arm_pid); C=$(field collection_pid)
case "$STATE_NOW" in
  armed)
    touch "$STATE/DISARM"
    if [ -n "$W" ] && ps -p "$W" -o command= 2>/dev/null | grep -q 'arm_t5.*__wait'; then kill -TERM "$W"; fi
    for i in 1 2 3 4 5 6 7 8 9 10; do [ "$(field state)" = disarmed ] && break; sleep 1; done
    if [ "$(field state)" != disarmed ]; then
      python3 - "$S" <<'PY'
import json, sys, datetime as d
p = sys.argv[1]; s = json.load(open(p)); now = d.datetime.now(d.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
s["state"] = "disarmed"; s["reason"] = "disarm_t5.sh (waiter was not running)"; s["updated_utc"] = now
s.setdefault("history", []).append({"utc": now, "state": "disarmed"}); json.dump(s, open(p, "w"), indent=2)
PY
    fi
    rm -f "$STATE/arm.pid" "$STATE/caffeinate.pid"
    echo "DISARMED (waiter $W stopped; nothing was launched). Re-arm: ops/t5_arm/arm_t5.sh" ;;
  started)
    if [ "${1:-}" = --monitor-only ]; then
      [ -n "$W" ] && ps -p "$W" -o command= 2>/dev/null | grep -q 'arm_t5.*__wait' && kill -TERM "$W"
      echo "monitor stopped; the collection (pid $C) is NOT touched."
    else
      echo "REFUSED: the collection has started (pid $C). disarm only stops the waiter before the launch."
      echo "  stop only the kit's monitor: ops/t5_arm/disarm_t5.sh --monitor-only"
      echo "  stop the paid collection itself (deliberate): kill $C   (resume later: ops/t5_arm/arm_t5.sh --resume)"; exit 2
    fi ;;
  *) echo "nothing to disarm: state is '$STATE_NOW'"; exit 1 ;;
esac

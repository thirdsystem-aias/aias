#!/bin/bash
# status_t5.sh -- read-only status of the armed t5 collection (ops/t5_arm/ARM_README.md). No call, no write.
#   ops/t5_arm/status_t5.sh            the armed job: state, pids alive or not, time to launch, log tail;
#                                      once launched also the locked read-only helper osf/v45/lock/status_v0_45.py
#   T5_ARM_DRY=1 [T5_ARM_STATE_DIR=...] ops/t5_arm/status_t5.sh   the same for a DRY rehearsal
set -u
export PYTHONDONTWRITEBYTECODE=1
RUNNER_TMP="$HOME/aias/_worktrees/_runner_tmp"
if [ "${T5_ARM_DRY:-0}" = 1 ]; then STATE="${T5_ARM_STATE_DIR:-$RUNNER_TMP/t5_arm_dry}"; else STATE="$RUNNER_TMP/t5_arm"; fi
S="$STATE/status.json"
[ -f "$S" ] || { echo "NOT ARMED: no status file $S"; exit 1; }
python3 - "$S" <<'PY'
import json, os, sys, datetime as d
s = json.load(open(sys.argv[1]))
def alive(p):
    try:
        os.kill(int(p), 0); return True
    except Exception:
        return False
now = d.datetime.now(d.timezone.utc)
st = s.get("state")
print(f"state: {st}   (updated {s.get('updated_utc')}, now {now.strftime('%Y-%m-%dT%H:%M:%SZ')})")
for k in ("mode", "dry", "target_utc", "armed_utc", "started_utc", "ended_utc", "arm_pid", "caffeinate_pid",
          "collection_pid", "raw_lines", "result_line", "reason", "last_refusal", "log", "collect_log"):
    if s.get(k) not in (None, ""):
        print(f"  {k}: {s[k]}")
w = s.get("arm_pid"); c = s.get("collection_pid")
wa = alive(w) if w else False
ca = alive(c) if c else False
print(f"  waiter alive: {wa}; collection alive: {ca}")
if st == "armed":
    t = d.datetime.strptime(s["target_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=d.timezone.utc)
    print(f"  launch in {int((t - now).total_seconds())} s")
    if not wa:
        print("  STALE: status says armed but the waiter is not running (Mac restart?). Re-arm: before the window "
              "ops/t5_arm/arm_t5.sh ; inside the window ops/t5_arm/arm_t5.sh --resume")
if st == "started" and not wa and not ca:
    print("  STALE: started, but neither the monitor nor the collection runs (restart or kill?). Inside the window: "
          "ops/t5_arm/arm_t5.sh --resume")
print("  history: " + " -> ".join(f"{h['state']}@{h['utc'][11:19]}" for h in s.get("history", [])))
PY
L=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1])).get("log") or "")' "$S")
[ -n "$L" ] && [ -f "$L" ] && { echo "--- log tail ($L)"; tail -n 12 "$L"; }
case "$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1])).get("state"))' "$S")" in
  started|finished|halted)
    if [ "${T5_ARM_DRY:-0}" != 1 ]; then
      echo "--- locked read-only helper osf/v45/lock/status_v0_45.py"
      (cd "$HOME/aias/_worktrees/v0.45" && env -u ANTHROPIC_API_KEY -u OPENAI_API_KEY -u GOOGLE_API_KEY -u GEMINI_API_KEY \
        python3 osf/v45/lock/status_v0_45.py)
    fi ;;
esac

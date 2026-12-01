#!/bin/bash
# rehearse_t5_arm.sh -- DRY rehearsal of the t5 arm kit (no paid call, no key value read, no locked file touched).
# Every refusal path of arm_t5.sh, the stub launch with each result kind, the pre-launch re-check, --resume, and the
# post-collection check on SYNTHETIC data. Fake files live in _runner_tmp/t5_arm_rehearsal and are removed at the end
# (the logs are kept). The full launch-at-target test and disarm are run by hand (ARM_README.md, "Rehearsal").
#   nohup ops/t5_arm/rehearse_t5_arm.sh > ~/aias/_worktrees/_runner_tmp/t5_arm_rehearsal/rehearse.log 2>&1 &
set -u
export PYTHONDONTWRITEBYTECODE=1
KIT="$(cd "$(dirname "$0")" && pwd)"; ARM="$KIT/arm_t5.sh"
RT="$HOME/aias/_worktrees/_runner_tmp/t5_arm_rehearsal"; F="$RT/fake"; mkdir -p "$F"
PASS=0; FAILN=0
in2m()  { date -u -v+"$1" +%Y-%m-%dT%H:%M:%SZ; }
ago()   { date -u -v-"$1" +%Y-%m-%dT%H:%M:%SZ; }
rec() { # rec FILE fable astra argon read_utc   (true/false/absent)
  python3 - "$@" <<'PY'
import json, sys
f, a, b, c, t = sys.argv[1:6]
m = {}
for mid, v in (("claude-fable-5-2", a), ("gpt-6-astra", b), ("gemini-4-argon", c)):
    if v != "absent":
        m[mid] = {"available": v == "true", "page": "https://example.invalid/fake", "read_utc": t, "status_quoted": "FAKE"}
json.dump({"read_by": "REHEARSAL FAKE (not a real reading)", "models": m}, open(f, "w"), indent=1)
PY
}
rec "$F/ok.json" true true true 2026-12-02T15:00:00Z
rec "$F/astra_false.json" true false true 2026-12-02T15:00:00Z
rec "$F/argon_absent.json" true true absent 2026-12-02T15:00:00Z
rec "$F/early.json" true true true 2026-12-01T08:00:00Z
printf '{"models": {"claude-fable-5-2": ' > "$F/broken.json"

# case NAME EXPECT(refuse|arm) GREP -- env... [-- args]
case_run() {
  local name="$1" expect="$2" pat="$3"; shift 3
  local sd="$RT/state_$name"; rm -rf "$sd"; mkdir -p "$sd"
  local out rc
  out=$(env T5_ARM_DRY=1 T5_ARM_STATE_DIR="$sd" "$@" 2>&1); rc=$?
  printf '%s\n' "$out" > "$sd/case_output.txt"
  local got=no; printf '%s\n' "$out" | grep -qE "$pat" && got=yes
  if { [ "$expect" = refuse ] && [ $rc -eq 2 ] && [ $got = yes ] && [ ! -f "$sd/arm.pid" ]; } || { [ "$expect" = arm ] && [ $rc -eq 0 ] && [ $got = yes ]; }; then
    PASS=$((PASS+1)); echo "PASS $name (rc=$rc): $(printf '%s\n' "$out" | grep -E "$pat" | head -1 | cut -c1-230)"
  else
    FAILN=$((FAILN+1)); echo "FAIL $name (rc=$rc, pattern '$pat' found: $got)"; printf '%s\n' "$out" | tail -8
  fi
}
T=$(in2m 10M)
BASE="T5_ARM_TARGET_UTC=$T T5_ARM_AVAIL=$F/ok.json T5_ARM_SKIP_COMMIT_CHECK=1"
echo "=== rehearsal $(date -u +%FT%TZ) (target for refusal cases $T)"
echo "--- refusal paths (each must exit 2, print the reason, leave no waiter)"
case_run a1_record_missing   refuse 'REFUSE\] \(a\) record missing'          $BASE T5_ARM_AVAIL="$F/none.json" "$ARM"
case_run a2_model_unavailable refuse 'gpt-6-astra: available = False'        $BASE T5_ARM_AVAIL="$F/astra_false.json" "$ARM"
case_run a3_model_absent     refuse 'gemini-4-argon: not in the record'      $BASE T5_ARM_AVAIL="$F/argon_absent.json" "$ARM"
case_run a4_broken_json      refuse 'not valid JSON'                          $BASE T5_ARM_AVAIL="$F/broken.json" "$ARM"
case_run a5_read_not_dec2    refuse 'is not on Wed 2026-12-02'                $BASE T5_ARM_AVAIL="$F/early.json" "$ARM"
U="$KIT/_rehearsal_untracked_record.json"; cp "$F/ok.json" "$U"
case_run a6_not_committed    refuse 'not committed'                           T5_ARM_TARGET_UTC=$T T5_ARM_AVAIL="$U" "$ARM"
rm -f "$U"
case_run b1_wrong_branch     refuse "branch 'v0.44', not v0.45"               $BASE T5_ARM_V45="$HOME/aias/_worktrees/v0.44" "$ARM"
case_run b2_tag_missing      refuse 'local tag v0.45-prereg-NOPE missing'     $BASE T5_ARM_TAG=v0.45-prereg-NOPE "$ARM"
C="$RT/clone_v045"; rm -rf "$C"; git clone -q --shared "$HOME/aias/_worktrees/v0.45" "$C" && git -C "$C" checkout -q v0.45 \
  && printf '\n' >> "$C/osf/v45/prereg/probes_v0_45.jsonl"
case_run b3_locked_file_edited refuse 'locked file\(s\) differ'               $BASE T5_ARM_V45="$C" "$ARM"
rm -rf "$C"
bash -c 'exec -a "python3 -u osf/v99/scripts/acquire_v9_99.py --collect" sleep 120' & FP=$!; sleep 1
case_run c1_other_collection refuse 'another paid collection is running'     $BASE "$ARM"
kill $FP 2>/dev/null; wait $FP 2>/dev/null
bash -c 'exec -a "python3 osf/arm_a/scripts/pull_arm_a.py --pull 1 --collect" sleep 120' & FP=$!; sleep 1
case_run c2_arm_a_pull_running refuse 'pull_arm_a.py --pull 1 --collect'     $BASE "$ARM"
kill $FP 2>/dev/null; wait $FP 2>/dev/null
case_run d1_past_window_start refuse 'is not before the window start'        T5_ARM_TARGET_UTC="$(ago 1M)" T5_ARM_AVAIL="$F/ok.json" T5_ARM_SKIP_COMMIT_CHECK=1 "$ARM"
case_run d2_resume_before_window refuse 'is for inside the window'           $BASE "$ARM" --resume
case_run k1_key_missing      refuse 'NO_SUCH_KEY_FOR_REHEARSAL MISSING'       $BASE T5_ARM_KEYS=NO_SUCH_KEY_FOR_REHEARSAL "$ARM"
sd="$RT/state_r1_raw_exists"; rm -rf "$sd"; mkdir -p "$sd"; echo '{}' > "$sd/dry_t5_raw.jsonl"
out=$(env T5_ARM_DRY=1 T5_ARM_STATE_DIR="$sd" T5_ARM_TARGET_UTC=$T T5_ARM_AVAIL="$F/ok.json" T5_ARM_SKIP_COMMIT_CHECK=1 "$ARM" 2>&1); rc=$?
if [ $rc -eq 2 ] && printf '%s' "$out" | grep -q 't5 raw file exists'; then PASS=$((PASS+1)); echo "PASS r1_raw_exists (rc=2)"; else FAILN=$((FAILN+1)); echo "FAIL r1_raw_exists rc=$rc"; fi
sd="$RT/state_r2_resume_after_stop"; rm -rf "$sd"; mkdir -p "$sd"
echo '{"state": "halted", "result_line": "result: stop {}"}' > "$sd/status.json"
out=$(env T5_ARM_DRY=1 T5_ARM_STATE_DIR="$sd" T5_ARM_TARGET_UTC="$(ago 1M)" T5_ARM_AVAIL="$F/ok.json" T5_ARM_SKIP_COMMIT_CHECK=1 "$ARM" --resume 2>&1); rc=$?
if [ $rc -eq 2 ] && printf '%s' "$out" | grep -q 'collection is over'; then PASS=$((PASS+1)); echo "PASS r2_resume_after_stop (rc=2)"; else FAILN=$((FAILN+1)); echo "FAIL r2_resume_after_stop rc=$rc"; fi
# real mode (no T5_ARM_DRY): a DRY override is refused; and with no override, today the real record is missing
out=$(env -u T5_ARM_DRY T5_ARM_TARGET_UTC=$T "$ARM" 2>&1); rc=$?
if [ $rc -eq 2 ] && printf '%s' "$out" | grep -q 'DRY-rehearsal override'; then PASS=$((PASS+1)); echo "PASS m1_real_mode_rejects_override (rc=2)"; else FAILN=$((FAILN+1)); echo "FAIL m1 rc=$rc"; fi
REAL="$HOME/aias/_worktrees/_runner_tmp/t5_arm"; HAD_REAL=no; [ -d "$REAL" ] && HAD_REAL=yes
out=$(env -u T5_ARM_DRY "$ARM" 2>&1); rc=$?
if [ $rc -eq 2 ] && printf '%s' "$out" | grep -q 'record missing' && [ ! -f "$REAL/arm.pid" ]; then PASS=$((PASS+1)); echo "PASS m2_real_mode_today_refuses: $(printf '%s\n' "$out" | grep 'record missing' | head -1)"; else FAILN=$((FAILN+1)); echo "FAIL m2 rc=$rc"; printf '%s\n' "$out" | tail -5; fi
# keep the real-mode refusal log with the rehearsal, then remove the real state it created (it was not there before)
mkdir -p "$RT/real_mode_refusals"
for l in $(printf '%s\n' "$out" | sed -n 's/.*| log \(.*t5_collection_[0-9TZ]*\.log\)$/\1/p'); do [ -f "$l" ] && mv "$l" "$RT/real_mode_refusals/"; done
[ "$HAD_REAL" = no ] && [ -d "$REAL" ] && { mv "$REAL" "$RT/real_mode_refusals/t5_arm_state_from_m2"; }

echo "--- launches with the stub (no call): result kinds, pre-launch re-check, resume"
run_launch() { # NAME RESULT TARGET_OFFSET [extra args]
  local name="$1" res="$2" off="$3"; shift 3
  local sd="$RT/state_$name"; rm -rf "$sd"; mkdir -p "$sd"
  cp "$F/ok.json" "$sd/avail.json"
  env T5_ARM_DRY=1 T5_ARM_STATE_DIR="$sd" T5_ARM_TARGET_UTC="$off" T5_ARM_AVAIL="$sd/avail.json" T5_ARM_SKIP_COMMIT_CHECK=1 \
      T5_ARM_DRY_RUN_S=8 T5_ARM_DRY_RESULT="$res" "$ARM" "$@" > "$sd/case_output.txt" 2>&1
  echo $?
}
rc_p=$(run_launch l1_pause pause "$(in2m 40S)")
rc_s=$(run_launch l2_stop stop "$(in2m 40S)")
rc_r=$(run_launch l3_refused_by_locked_guard refused "$(in2m 40S)")
rc_n=$(run_launch l4_no_result none "$(in2m 40S)")
rc_x=$(run_launch l5_record_changed_after_arming done "$(in2m 50S)")
rec "$RT/state_l5_record_changed_after_arming/avail.json" true false true 2026-12-02T15:00:00Z   # flip after arming
rc_u=$(run_launch l6_resume done "$(ago 1M)" --resume)
echo "arm exit codes: pause $rc_p stop $rc_s refused $rc_r none $rc_n changed $rc_x resume $rc_u (0 = armed)"
sleep 110
chk() { # NAME expected_state pattern_in_reason_or_result
  local s="$RT/state_$1/status.json"
  local got; got=$(python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d.get("state"), "|", d.get("result_line"), "|", d.get("reason"), "|", "->".join(h["state"] for h in d.get("history",[])))' "$s" 2>/dev/null)
  if printf '%s' "$got" | grep -q "^$2 " && printf '%s' "$got" | grep -qE "$3" && [ ! -f "$RT/state_$1/arm.pid" ]; then PASS=$((PASS+1)); echo "PASS $1: $got"
  else FAILN=$((FAILN+1)); echo "FAIL $1: $got"; tail -5 "$RT/state_$1/case_output.txt"; fi
}
chk l1_pause halted 'exit 5'
chk l2_stop halted 'exit 6'
chk l3_refused_by_locked_guard halted 'REFUSED: DRY STUB'
chk l4_no_result halted 'without a result line'
chk l5_record_changed_after_arming halted 'pre-launch re-check refused'
chk l6_resume finished 'result: done'

echo "--- post-collection check on SYNTHETIC data (make_synthetic_t5.py; AIAS_ROOT = a fake root)"
SY="$RT/synth"; rm -rf "$SY"; mkdir -p "$SY/root/osf/v45/data"
(cd "$HOME/aias/_worktrees/v0.45" && python3 osf/v45/scripts/tests/make_synthetic_t5.py "$SY/gen" > /dev/null 2>&1)
if [ -f "$SY/gen/t5/t5_raw.jsonl" ]; then
  cp "$SY/gen/t5/t5_raw.jsonl" "$SY/root/osf/v45/data/t5_raw.jsonl"
  echo "result: done {'synthetic': True}" > "$SY/root/osf/v45/data/collect_v0_45.log"
  AIAS_ROOT="$SY/root" python3 "$KIT/post_t5_check.py" --out "$SY/postcheck_full.json"; echo "post-check rc=$?"
  head -n 600 "$SY/gen/t5/t5_raw.jsonl" > "$SY/root/osf/v45/data/t5_raw.jsonl"
  AIAS_ROOT="$SY/root" python3 "$KIT/post_t5_check.py" --out "$SY/postcheck_partial.json"; echo "post-check rc=$?"
  echo "result: pause {'synthetic': True}" >> "$SY/root/osf/v45/data/collect_v0_45.log"
  AIAS_ROOT="$SY/root" python3 "$KIT/post_t5_check.py" --out "$SY/postcheck_pause.json" | tail -2; echo "post-check rc=${PIPESTATUS[0]}"
else echo "synthetic generator did not run (numpy?)"; fi
git -C "$HOME/aias/_worktrees/v0.45" status --short --untracked-files=all | head -5
echo "=== RESULT: $PASS passed, $FAILN failed ($(date -u +%FT%TZ))"

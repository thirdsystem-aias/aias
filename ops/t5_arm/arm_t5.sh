#!/bin/bash
# arm_t5.sh -- arm the AIAS v0.45 t5 collection so that it starts on its own at the window start,
# Thu 2026-12-03 06:00 UTC (00:00 US Central), with no Claude runner present.
#
# It never edits a locked file. At the launch time it runs, byte for byte, the locked collection command of
# osf/v45/LOCK_STEPS.md step 10 (as it stands at tag v0.45-prereg-r1 and at HEAD of branch v0.45), then watches the
# collection process until it ends and writes a status JSON. Runbook: ops/t5_arm/ARM_README.md (branch t5-arm-kit).
#
#   ops/t5_arm/arm_t5.sh            checks; if all pass, a background waiter (nohup, new session, caffeinate -is)
#                                   sleeps until 2026-12-03T06:00:10Z and launches the locked command
#   ops/t5_arm/arm_t5.sh --check    the same checks, nothing armed
#   ops/t5_arm/arm_t5.sh --resume   INSIDE the window only (after a Mac restart or an interrupted run): checks, then
#                                   launches the locked command at once (it resumes: never re-sends an answered call)
#
# DRY rehearsal (no paid call: the locked command is replaced by a stub that only echoes it and sleeps):
#   T5_ARM_DRY=1 T5_ARM_TARGET_UTC=2026-12-01T12:00:00Z T5_ARM_AVAIL=/path/fake_record.json ops/t5_arm/arm_t5.sh
#   DRY-only overrides (refused without T5_ARM_DRY=1): T5_ARM_STATE_DIR T5_ARM_TARGET_UTC T5_ARM_AVAIL T5_ARM_V45
#   T5_ARM_TAG T5_ARM_KEYS T5_ARM_SKIP_COMMIT_CHECK T5_ARM_DRY_RUN_S T5_ARM_DRY_RESULT (done|pause|stop|none|refused)
#
# Exit: 0 armed / checks passed; 2 refused (nothing armed, nothing sent).
# Plain bash 3.2 (macOS). Key VALUES are never printed: only names are checked.

set -u
export PYTHONDONTWRITEBYTECODE=1
KIT="$(cd "$(dirname "$0")" && pwd)"
SELF="$KIT/$(basename "$0")"
POSTCHECK="${T5_W_POSTCHECK:-$KIT/post_t5_check.py}"
RUNNER_TMP="$HOME/aias/_worktrees/_runner_tmp"

# ---- locked facts (sources in ARM_README.md) -------------------------------------------------------------------
WINDOW_START_UTC="2026-12-03T06:00:00Z"   # acquire_v0_45.py WINDOW_START; prereg section 4.6
HARD_END_UTC="2026-12-07T05:59:59Z"       # acquire_v0_45.py WINDOW_HARD_END
LAUNCH_UTC="2026-12-03T06:00:10Z"         # window start + 10 s, so the script's own window guard never sees "before"
PREREG_TAG="v0.45-prereg-r1"
PREREG_COMMIT="f827d9d7eff6f756c3a10bfae886d9d624d2f958"   # v0.45-prereg-r1^{} (LOCK_STEPS 3; anchor file)
V45_REAL="/Users/pablou/aias/_worktrees/v0.45"
AVAIL_REL="osf/v45/data/t5_availability_v0_45.json"        # LOCK_STEPS 9; acquire_v0_45.AVAILABILITY_PATH
PANEL_IDS="claude-fable-5-2 gpt-6-astra gemini-4-argon"   # acquire_v0_45.PANEL; prereg section 4.2
# LOCK_STEPS.md step 10 (line 130 at tag v0.45-prereg-r1), verbatim. Checked against the file before every launch.
LOCKED_CMD='cd /Users/pablou/aias/_worktrees/v0.45 && mkdir -p osf/v45/data && (nohup python3 -u osf/v45/scripts/acquire_v0_45.py --collect >> osf/v45/data/collect_v0_45.log 2>&1 & echo $! > /tmp/v45_collect.pid) && P=$(cat /tmp/v45_collect.pid) && (nohup caffeinate -dimsu -w $P > /dev/null 2>&1 &) ; sleep 30; ps -p $P -o pid=,etime=,command=; pgrep -fl caffeinate; tail -6 osf/v45/data/collect_v0_45.log'
# One paid collection at a time: the locked script's own pattern (acquire_v0_45.PAID_COLLECTION) plus the programme's
# other paid jobs (continuity-runbooks runbooks/bin/_lib.sh other_paid_running), incl. arm A's pull_arm_a.py.
PAID_PAT='acquire_v[0-9][0-9_.]*\.py\b.*--collect|pull_arm_a\.py\b.*--collect|run_acquisition_v|ai_checks_v0_|acquire_trends_v0_43'
SECRETS="ANTHROPIC_API_KEY ANTHROPIC_API_KEY_LEGACY OPENAI_API_KEY GOOGLE_API_KEY GEMINI_API_KEY DATAFORSEO_LOGIN \
DATAFORSEO_PASSWORD SERPAPI_KEY OSF_TOKEN ZENODO_TOKEN ZENODO_SANDBOX_TOKEN KEEPA_API_KEY"

# ---- helpers --------------------------------------------------------------------------------------------------------
say()  { printf '%s\n' "$*"; }
utc()  { date -u +%Y-%m-%dT%H:%M:%SZ; }
FAILS=0; WARNS=0
ok()   { say "  [ok]     $*"; }
warn() { say "  [warn]   $*"; WARNS=$((WARNS+1)); }
bad()  { say "  [REFUSE] $*"; FAILS=$((FAILS+1)); LAST_BAD="$*"; }
epoch() { python3 -c 'import sys,datetime as d;print(int(d.datetime.strptime(sys.argv[1],"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=d.timezone.utc).timestamp()))' "$1"; }
offline() { local a=() v; for v in $SECRETS; do a+=(-u "$v"); done; env "${a[@]}" "$@"; }
st() {   # st key=value ... : merge into the status JSON (atomic); "state=" also appends to history
  python3 - "$STATUS" "$@" <<'PY'
import json, os, sys, datetime
p = sys.argv[1]
try:
    d = json.load(open(p))
except Exception:
    d = {}
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
for kv in sys.argv[2:]:
    k, v = kv.split("=", 1)
    if v in ("true", "false", "null") or v.lstrip("-").isdigit():
        v = json.loads(v)
    d[k] = v
    if k == "state":
        d.setdefault("history", []).append({"utc": now, "state": v})
d["updated_utc"] = now
tmp = p + ".tmp"
with open(tmp, "w") as f:
    json.dump(d, f, indent=2)
os.replace(tmp, p)
PY
}
prev_field() { python3 -c 'import json,sys
try: print(json.load(open(sys.argv[1])).get(sys.argv[2]) or "")
except Exception: print("")' "$STATUS" "$1"; }

# ---- mode and paths -------------------------------------------------------------------------------------------------
MODE=arm
case "${1:-}" in
  "") MODE=arm ;; --check) MODE=check ;; --resume) MODE=resume ;; __wait) MODE=wait ;;
  -h|--help) sed -n '2,24p' "$SELF"; exit 0 ;;
  *) say "usage: arm_t5.sh [--check|--resume]"; exit 64 ;;
esac
[ "$MODE" = wait ] && MODE_RUN="${T5_W_MODE:-arm}" || MODE_RUN="$MODE"

DRY="${T5_ARM_DRY:-0}"
OVR="T5_ARM_STATE_DIR T5_ARM_TARGET_UTC T5_ARM_AVAIL T5_ARM_V45 T5_ARM_TAG T5_ARM_KEYS T5_ARM_SKIP_COMMIT_CHECK T5_ARM_DRY_RUN_S T5_ARM_DRY_RESULT"
if [ "$DRY" != 1 ]; then
  for v in $OVR; do
    if [ -n "${!v:-}" ]; then say "REFUSED: $v is a DRY-rehearsal override; unset it (or set T5_ARM_DRY=1 for a rehearsal). Nothing armed."; exit 2; fi
  done
fi
if [ "$DRY" = 1 ]; then
  STATE="${T5_ARM_STATE_DIR:-$RUNNER_TMP/t5_arm_dry}"
  TARGET_UTC="${T5_ARM_TARGET_UTC:-}"
  [ -n "$TARGET_UTC" ] || { say "REFUSED: DRY needs T5_ARM_TARGET_UTC (YYYY-MM-DDTHH:MM:SSZ)"; exit 2; }
  WSTART_UTC="$TARGET_UTC"                       # the fake window start
  V45="${T5_ARM_V45:-$V45_REAL}"
  TAG="${T5_ARM_TAG:-$PREREG_TAG}"
  AVAIL="${T5_ARM_AVAIL:-$V45/$AVAIL_REL}"
  EXTRA_KEYS="${T5_ARM_KEYS:-}"
  CPIDFILE="$STATE/dry_collect.pid"; CLOG="$STATE/dry_collect.log"; RAW="$STATE/dry_t5_raw.jsonl"
  LOGPFX="$STATE/t5_collection_DRY"
else
  STATE="$RUNNER_TMP/t5_arm"
  TARGET_UTC="$LAUNCH_UTC"; WSTART_UTC="$WINDOW_START_UTC"
  V45="$V45_REAL"; TAG="$PREREG_TAG"; AVAIL="$V45_REAL/$AVAIL_REL"; EXTRA_KEYS=""
  CPIDFILE="/tmp/v45_collect.pid"                # written by the locked command itself
  CLOG="$V45_REAL/osf/v45/data/collect_v0_45.log"; RAW="$V45_REAL/osf/v45/data/t5_raw.jsonl"
  LOGPFX="$RUNNER_TMP/t5_collection"
fi
mkdir -p "$STATE" "$RUNNER_TMP"
STATUS="$STATE/status.json"

# ---- checks ---------------------------------------------------------------------------------------------------------
check_time() {
  local now t0 tend; now=$(date -u +%s); t0=$(epoch "$WSTART_UTC"); tend=$(epoch "$HARD_END_UTC")
  if [ "$MODE_RUN" = resume ]; then
    if [ "$now" -lt "$t0" ]; then bad "(d) --resume is for inside the window; the window opens $WSTART_UTC (now $(utc)): use arm_t5.sh"
    elif [ "$now" -ge "$tend" ]; then bad "(d) the window closed at $HARD_END_UTC: no new request (prereg 4.6)"
    else ok "(d) inside the window ($WSTART_UTC .. $HARD_END_UTC); --resume launches now"; fi
  else
    if [ "$now" -lt "$t0" ]; then ok "(d) now $(utc) is before the window start $WSTART_UTC"
    else bad "(d) now $(utc) is not before the window start $WSTART_UTC: arming is over; inside the window use --resume"; fi
  fi
}

check_git() {   # (b) the HEAD / tag checks of LOCK_STEPS 0.3-0.4, 1a, 5 and 10's guard
  local br tc rr head
  if ! git -C "$V45" rev-parse --git-dir >/dev/null 2>&1; then bad "(b) $V45 is not a git worktree"; return; fi
  br=$(git -C "$V45" branch --show-current)
  [ "$br" = v0.45 ] && ok "(b) worktree $V45 on branch v0.45" || bad "(b) worktree $V45 is on branch '$br', not v0.45"
  [ -z "$(git -C "$V45" status --porcelain --untracked-files=no)" ] && ok "(b) no tracked change in the worktree" \
    || bad "(b) tracked changes in $V45 (git status): a locked file may have been edited"
  tc=$(git -C "$V45" rev-parse -q --verify "refs/tags/$TAG^{commit}" 2>/dev/null)
  [ "$tc" = "$PREREG_COMMIT" ] && ok "(b) local tag $TAG -> ${tc:0:12}" || bad "(b) local tag $TAG missing or not $PREREG_COMMIT (got '${tc:-none}')"
  if [ "${1:-}" != offline ]; then
    rr=$(git -C "$V45" ls-remote origin "refs/tags/$TAG*" 2>/dev/null)
    printf '%s\n' "$rr" | grep -qF "$PREREG_COMMIT	refs/tags/$TAG^{}" && ok "(b) tag $TAG on origin, peeled = ${PREREG_COMMIT:0:12}" \
      || bad "(b) tag $TAG not on origin with commit $PREREG_COMMIT (the locked guard would refuse)"
  fi
  git -C "$V45" merge-base --is-ancestor "$PREREG_COMMIT" HEAD 2>/dev/null && ok "(b) HEAD $(git -C "$V45" rev-parse --short HEAD) descends from the lock commit" \
    || bad "(b) HEAD does not contain the lock commit $PREREG_COMMIT"
  grep -qF "$PREREG_COMMIT" "$V45/osf/v45/anchor/osf_anchor_v0_45.json" 2>/dev/null && ok "(b) anchor file names the lock commit" \
    || bad "(b) anchor osf/v45/anchor/osf_anchor_v0_45.json missing or does not name $PREREG_COMMIT"
  # Lock manifest (LOCK_STEPS 1a). DEVIATIONS.md is the one manifested file that is appended to after the lock
  # (Entries 1 and 2): it passes only if its text at the tag is an exact prefix of the current file (append-only).
  local failed others dev
  failed=$( (cd "$V45" && shasum -a 256 -c osf/v45/prereg/LOCK_MANIFEST_v0_45.sha256 2>/dev/null | grep -v ': OK$' | sed 's/: FAILED.*$//') )
  others=$(printf '%s\n' "$failed" | grep -v '^$' | grep -vx 'osf/v45/anchor/DEVIATIONS.md')
  if [ -n "$others" ]; then bad "(b) lock manifest: locked file(s) differ: $(printf '%s' "$others" | tr '\n' ' ')(LOCK_STEPS 1a)"
  else
    dev=$( (cd "$V45" && git show "$PREREG_COMMIT:osf/v45/anchor/DEVIATIONS.md" | python3 -c 'import sys; a=sys.stdin.buffer.read(); b=open("osf/v45/anchor/DEVIATIONS.md","rb").read(); print("ok" if b.startswith(a) else "no")') )
    if [ "$dev" = ok ]; then ok "(b) lock manifest: every locked file unchanged (shasum -c); DEVIATIONS.md only appended to since the tag"
    else bad "(b) DEVIATIONS.md is not an append-only extension of its locked text"; fi
  fi
  if git -C "$V45" show "$PREREG_COMMIT:osf/v45/LOCK_STEPS.md" 2>/dev/null | grep -qxF "$LOCKED_CMD" && grep -qxF "$LOCKED_CMD" "$V45/osf/v45/LOCK_STEPS.md" 2>/dev/null; then
    ok "(b) the command this kit runs is LOCK_STEPS step 10 verbatim (at the tag and at HEAD)"
  else bad "(b) the kit's command is not found verbatim in LOCK_STEPS.md (tag or HEAD): the runbook changed; do not arm"; fi
  if [ "${1:-}" != offline ]; then
    head=$(git -C "$V45" rev-parse HEAD); rr=$(git -C "$V45" ls-remote origin refs/heads/v0.45 2>/dev/null | cut -f1)
    [ "$head" = "$rr" ] && ok "(b) HEAD is pushed (origin/v0.45 = ${head:0:12})" || warn "(b) HEAD ${head:0:12} differs from origin v0.45 (${rr:0:12}): push the availability-record commit when convenient"
    if (cd "$V45" && offline python3 osf/v45/scripts/acquire_v0_45.py --dry-run 2>/dev/null | grep -qF 'TOTAL calls: 876 (expected 876) -> OK'); then
      ok "(b) locked dry run: TOTAL calls 876 (expected 876) -> OK (no call sent)"
    else bad "(b) locked dry run does not print 'TOTAL calls: 876 (expected 876) -> OK'"; fi
  fi
}

check_avail() {   # (a) the Dec 2 availability record
  local out rc
  out=$(T5_AV="$AVAIL" T5_PANEL="$PANEL_IDS" T5_WSTART="$WINDOW_START_UTC" python3 - <<'PY'
import json, os, sys, datetime as d
p = os.environ["T5_AV"]; panel = os.environ["T5_PANEL"].split()
ws = d.datetime.strptime(os.environ["T5_WSTART"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=d.timezone.utc)
lo = d.datetime(2026, 12, 2, 6, 0, tzinfo=d.timezone.utc)   # Wed 2026-12-02 00:00 US Central (CST = UTC-6)
bad = []
if not os.path.exists(p):
    print(f"REFUSE record missing: {p} (LOCK_STEPS 9 is written on Wed Dec 2)"); sys.exit(1)
try:
    rec = json.load(open(p, encoding="utf-8"))
except Exception as e:
    print(f"REFUSE record is not valid JSON: {type(e).__name__}: {e}"); sys.exit(1)
models = rec.get("models") if isinstance(rec, dict) else None
if not isinstance(models, dict):
    print("REFUSE record has no 'models' object"); sys.exit(1)
if not str(rec.get("read_by") or "").strip():
    bad.append("'read_by' empty")
for m in panel:
    e = models.get(m)
    if not isinstance(e, dict):
        bad.append(f"{m}: not in the record"); continue
    if e.get("available") is not True:
        bad.append(f"{m}: available = {e.get('available')!r} -> the replacement rule (prereg 4.3) applies; it needs a vendor-named "
                   "replacement or the newest GA flagship, a DEVIATIONS entry, a manifest refresh and re-deposit, a script change "
                   "and Pablo told before the first call: judgement, not automatic. Do not arm; tell Pablo")
        continue
    if not str(e.get("page") or "").startswith("http"):
        bad.append(f"{m}: 'page' is not a URL")
    if not str(e.get("status_quoted") or "").strip():
        bad.append(f"{m}: 'status_quoted' empty")
    try:
        t = d.datetime.fromisoformat(str(e.get("read_utc")).replace("Z", "+00:00"))
        if t.tzinfo is None:
            raise ValueError("no time zone")
        if not (lo <= t < ws):
            bad.append(f"{m}: read_utc {t.isoformat()} is not on Wed 2026-12-02 (US Central) before the window start")
    except Exception as ex:
        bad.append(f"{m}: read_utc unreadable ({ex})")
extra = sorted(set(models) - set(panel))
for b in bad:
    print("REFUSE " + b)
if extra:
    print("WARN record also lists " + ", ".join(extra) + " (ignored: not panel models)")
if not bad:
    print("OK every panel model recorded available: " + "; ".join(f"{m} read {models[m]['read_utc']}" for m in panel))
sys.exit(1 if bad else 0)
PY
)
  while IFS= read -r l; do
    case "$l" in REFUSE\ *) bad "(a) ${l#REFUSE }" ;; WARN\ *) warn "(a) ${l#WARN }" ;; OK\ *) ok "(a) ${l#OK }" ;; esac
  done <<EOF
$out
EOF
  [ -f "$AVAIL" ] || return
  if (cd "$V45_REAL" && offline python3 -c 'import sys; sys.path.insert(0, "osf/v45/scripts"); import acquire_v0_45 as A; A.availability_guard(sys.argv[1])' "$AVAIL" >/dev/null 2>&1); then
    ok "(a) the locked availability_guard (acquire_v0_45.py) accepts the record"
  else bad "(a) the locked availability_guard (acquire_v0_45.py) refuses the record"; fi
  if [ "$DRY" = 1 ] && [ "${T5_ARM_SKIP_COMMIT_CHECK:-0}" = 1 ]; then warn "(a) DRY: commit check of the fake record skipped"; return; fi
  local dir top rel
  dir=$(cd "$(dirname "$AVAIL")" && pwd -P); top=$(git -C "$dir" rev-parse --show-toplevel 2>/dev/null)
  if [ -z "$top" ]; then bad "(a) the record is not inside a git worktree (LOCK_STEPS 9: commit the record)"; return; fi
  rel="${dir#$top}/$(basename "$AVAIL")"; rel="${rel#/}"
  if git -C "$top" ls-files --error-unmatch -- "$rel" >/dev/null 2>&1 && git -C "$top" diff --quiet HEAD -- "$rel"; then
    ok "(a) the record is committed ($(git -C "$top" log -1 --format=%h -- "$rel"))"
  else bad "(a) the record is not committed or differs from HEAD (LOCK_STEPS 9: commit the record)"; fi
}

check_paid() {    # (c) no other paid collection
  local out
  out=$(T5_PAT="$PAID_PAT" python3 - <<'PY'
import os, re, subprocess
pat = re.compile(os.environ["T5_PAT"]); me = os.getpid()
r = subprocess.run(["ps", "-axo", "pid=,command="], capture_output=True, text=True)
for line in r.stdout.splitlines():
    pid, _, cmd = line.strip().partition(" ")
    if pid.isdigit() and int(pid) != me and pat.search(cmd):
        print(f"{pid} {cmd[:140]}")
PY
)
  [ -z "$out" ] && ok "(c) no other paid collection running" || bad "(c) another paid collection is running: $(printf '%s' "$out" | tr '\n' ';')"
}

check_keys() {
  local out
  out=$(T5_EXTRA="$EXTRA_KEYS" /bin/zsh -c 'source ~/.zshrc >/dev/null 2>&1
for v in ANTHROPIC_API_KEY OPENAI_API_KEY; do [[ -n ${(P)v} ]] && echo "$v set" || echo "$v MISSING"; done
[[ -n ${GOOGLE_API_KEY:-} || -n ${GEMINI_API_KEY:-} ]] && echo "GOOGLE_API_KEY set" || echo "GOOGLE_API_KEY MISSING"
for v in ${=T5_EXTRA}; do [[ -n ${(P)v} ]] && echo "$v set" || echo "$v MISSING"; done' 2>/dev/null)
  if printf '%s' "$out" | grep -q MISSING; then bad "keys (names only): $(printf '%s' "$out" | tr '\n' ' ')"
  else ok "keys set in the login shell (names only): $(printf '%s' "$out" | sed 's/ set//' | tr '\n' ' ')"; fi
}

check_state() {
  local op ps0 prev res
  if [ -f "$STATE/arm.pid" ]; then
    op=$(cat "$STATE/arm.pid")
    if ps -p "$op" -o command= 2>/dev/null | grep -q 'arm_t5.*__wait'; then
      say "REFUSED: already armed (waiter pid $op, status $STATUS). Disarm first: ops/t5_arm/disarm_t5.sh"; exit 2
    fi
  fi
  if [ "$MODE_RUN" = resume ]; then
    res=$(prev_field result_line)
    case "$res" in
      "result: done"*) bad "the last run ended with '$res': the re-run pass (LOCK_STEPS 11) or the data lock (12) is a runner decision, not a resume" ;;
      "result: stop"*) bad "the last run ended with '$res' (exit 6, \$100 or window): the collection is over (prereg 5.4)" ;;
      "result: pause"*) bad "the last run paused ('$res', exit 5): only Pablo's OK restarts it, with --approve-past-80 / --approve-projection (LOCK_STEPS 10)" ;;
      *) ok "previous status allows a resume (last result: ${res:-none})" ;;
    esac
  else
    [ ! -e "$RAW" ] && ok "no t5 raw file yet ($RAW)" || bad "t5 raw file exists ($RAW): the collection has started; inside the window use --resume"
  fi
}

check_power() { pmset -g batt 2>/dev/null | grep -q "AC Power" && ok "on AC power" || warn "not on AC power: caffeinate -s only holds on AC; plug the Mac in"; }

run_checks() {   # full set (arm, resume, check)
  say "checks ($MODE_RUN, DRY=$DRY) at $(utc); target launch $TARGET_UTC"
  check_state; check_time; check_git; check_avail; check_paid; check_keys; check_power
  say "RESULT: $FAILS refusal(s), $WARNS warning(s)"
}

# ---- the waiter (background) ----------------------------------------------------------------------------------------
LAUNCHED=0
on_term() {
  if [ "$LAUNCHED" = 0 ]; then st state=disarmed reason="waiter stopped by a signal before the launch (disarm_t5.sh or kill)"
  else st monitor_stopped_utc="$(utc)" reason="monitor stopped by a signal; the collection itself is not touched"; fi
  rm -f "$STATE/arm.pid" "$STATE/caffeinate.pid"; say "$(utc) waiter: signal received, exiting"; exit 0
}

dry_stub() {
  say "[DRY STUB] $(utc): the kit would now run the locked command (LOCK_STEPS step 10, tag $PREREG_TAG):"
  say "  $LOCKED_CMD"
  local secs="${T5_ARM_DRY_RUN_S:-20}" res="${T5_ARM_DRY_RESULT:-done}"
  if [ "$res" = refused ]; then
    echo "REFUSED: DRY STUB refusal (as the locked guard prints it)" >> "$CLOG"; ( sleep 1 & echo $! > "$CPIDFILE" ); return 0
  fi
  echo "prereg guard passed: DRY STUB (no call sent)" >> "$CLOG"
  ( offline nohup /bin/bash -c 'sleep "$1"; [ "$2" = none ] || echo "result: $2 (DRY STUB)" >> "$3"' _ "$secs" "$res" "$CLOG" >/dev/null 2>&1 & echo $! > "$CPIDFILE" )
  sleep 2; tail -3 "$CLOG"
}

waiter() {
  echo $$ > "$STATE/arm.pid"
  trap on_term TERM INT HUP
  # macOS caffeinate runs the utility and watches it from a separate pid: find the assertion held for this waiter
  local CAF="" i
  for i in 1 2 3 4 5; do
    CAF=$(pmset -g assertions 2>/dev/null | awk -v p="(pid $$)" '/\(caffeinate\): /{c=$2; sub(/\(.*/, "", c)} index($0, p) {print c; exit}')
    [ -n "$CAF" ] && break; sleep 1
  done
  echo "${CAF:-}" > "$STATE/caffeinate.pid"
  local T now left n=0 s
  if [ "$MODE_RUN" = resume ]; then T=$(date -u +%s); else T=$(epoch "$TARGET_UTC"); fi
  st state=armed mode="$MODE_RUN" dry="$([ "$DRY" = 1 ] && echo true || echo false)" target_utc="$TARGET_UTC" \
     armed_utc="${T5_W_ARMED_UTC:-$(utc)}" log="$LOG" arm_pid=$$ caffeinate_pid="${CAF:-null}" sleep_assertion="$([ -n "${CAF:-}" ] && echo true || echo false)" avail_record="$AVAIL" \
     avail_sha256="${T5_W_SHA:-}" kit_commit="${T5_W_KIT_COMMIT:-}" collection_pid=null collect_log="$CLOG" result_line=null reason=null
  say "$(utc) waiter $$ (caffeinate ${CAF:-NOT FOUND}) armed; launch at $( [ "$MODE_RUN" = resume ] && echo now || echo "$TARGET_UTC")"
  while :; do
    if [ -f "$STATE/DISARM" ]; then st state=disarmed reason="DISARM flag"; rm -f "$STATE/arm.pid" "$STATE/caffeinate.pid"; say "$(utc) DISARM flag: exiting"; exit 0; fi
    now=$(date -u +%s); [ "$now" -ge "$T" ] && break
    left=$((T - now))
    if [ $((n % 10)) -eq 0 ]; then say "$(utc) waiting: ${left} s to launch"; st seconds_to_launch="$left"; fi
    n=$((n + 1)); s=$left; [ "$s" -gt 60 ] && s=60
    sleep "$s" & wait $!
  done
  # pre-launch re-checks (offline): nothing changed since arming
  say "$(utc) pre-launch re-checks"; FAILS=0
  check_paid; check_git offline
  if [ "$(shasum -a 256 "$AVAIL" 2>/dev/null | cut -c1-64)" = "${T5_W_SHA:-x}" ]; then ok "(a) availability record unchanged since arming"
  else bad "(a) availability record changed or vanished since arming"; fi
  check_avail
  if [ "$FAILS" -gt 0 ]; then
    st state=halted reason="pre-launch re-check refused: $LAST_BAD"; rm -f "$STATE/arm.pid" "$STATE/caffeinate.pid"
    say "$(utc) HALTED before launch: $LAST_BAD"; exit 3
  fi
  # launch
  local off L0 P rc
  off=0; [ -f "$CLOG" ] && off=$(wc -c < "$CLOG" | tr -d ' ')
  L0=$(date +%s); LAUNCHED=1
  st state=started started_utc="$(utc)"
  say "$(utc) LAUNCH"
  if [ "$DRY" = 1 ]; then dry_stub; rc=$?
  else /bin/zsh -c "source ~/.zshrc >/dev/null 2>&1; $LOCKED_CMD"; rc=$?; fi
  say "$(utc) locked command returned rc=$rc"
  P=""
  if [ -f "$CPIDFILE" ] && [ "$(stat -f %m "$CPIDFILE")" -ge "$L0" ]; then P=$(cat "$CPIDFILE"); fi
  if [ -z "$P" ]; then st state=halted reason="no fresh collection PID file ($CPIDFILE) after the launch"; rm -f "$STATE/arm.pid"; exit 4; fi
  st collection_pid="$P"
  say "$(utc) watching collection pid $P"
  n=0
  while kill -0 "$P" 2>/dev/null; do
    if [ $((n % 5)) -eq 0 ]; then
      st collection_alive=true raw_lines="$( [ -f "$RAW" ] && wc -l < "$RAW" | tr -d ' ' || echo 0)"
    fi
    n=$((n + 1)); sleep "$([ "$DRY" = 1 ] && echo 5 || echo 60)" & wait $!
  done
  local new res kind ref
  new=$(tail -c +$((off + 1)) "$CLOG" 2>/dev/null)
  res=$(printf '%s\n' "$new" | grep -E '^result: ' | tail -1)
  kind=$(printf '%s' "$res" | awk '{print $2}')
  case "$kind" in
    done)  st state=finished collection_alive=false ended_utc="$(utc)" result_line="$res" reason="exit 0 (done); next: LOCK_STEPS 11 if fewer than 876 answered, else 12" ;;
    pause) st state=halted collection_alive=false ended_utc="$(utc)" result_line="$res" reason="exit 5: paused (\$80 or projection); only Pablo's OK relaunches (LOCK_STEPS 10)" ;;
    stop)  st state=halted collection_alive=false ended_utc="$(utc)" result_line="$res" reason="exit 6: stopped (\$100 or window end); unsent calls are missing cells (prereg 5.4)" ;;
    *)     ref=$(printf '%s\n' "$new" | grep -E 'REFUSED|ABORT|ERROR|Traceback' | tail -1)
           st state=halted collection_alive=false ended_utc="$(utc)" result_line=null reason="${ref:-ended without a result line (interrupted?): relaunch with arm_t5.sh --resume}" ;;
  esac
  st raw_lines="$( [ -f "$RAW" ] && wc -l < "$RAW" | tr -d ' ' || echo 0)"
  say "$(utc) collection ended: ${res:-no result line}"
  say "$(utc) post-collection check:"
  if [ "$DRY" = 1 ]; then offline python3 "$POSTCHECK" --out "$STATE/postcheck.json"
  else offline python3 "$POSTCHECK"; fi
  st postcheck_rc=$?
  rm -f "$STATE/arm.pid" "$STATE/caffeinate.pid"
  say "$(utc) waiter done"
}

# ---- main -----------------------------------------------------------------------------------------------------------
if [ "$MODE" = wait ]; then LOG="$T5_W_LOG"; waiter; exit 0; fi

STAMP=$(date -u +%Y%m%dT%H%M%SZ)
if [ "$MODE" = check ]; then LOG="$STATE/t5_check_$STAMP.log"; else LOG="${LOGPFX}_$STAMP.log"; fi
exec > >(tee -a "$LOG") 2>&1
say "arm_t5.sh $MODE | DRY=$DRY | $(date '+%a %Y-%m-%d %H:%M %Z') / $(utc) | log $LOG"
run_checks
if [ "$FAILS" -gt 0 ]; then
  if [ "$MODE" != check ]; then
    case "$(prev_field state)" in
      armed|started) st last_refusal_utc="$(utc)" last_refusal="$LAST_BAD" ;;
      *) st state=refused reason="$LAST_BAD" log="$LOG" ;;
    esac
  fi
  say "REFUSED: nothing armed, nothing sent."; sleep 0.3; exit 2
fi
if [ "$MODE" = check ]; then say "CHECKS PASSED (nothing armed)."; sleep 0.3; exit 0; fi

rm -f "$STATE/DISARM"
# the waiter runs from a frozen copy, so a later edit, pull or branch switch in the kit worktree cannot touch it
cp "$SELF" "$STATE/arm_t5.armed.sh"; cp "$KIT/post_t5_check.py" "$STATE/post_t5_check.armed.py"
export T5_W_POSTCHECK="$STATE/post_t5_check.armed.py" T5_W_KIT_COMMIT="$(git -C "$KIT" rev-parse --short HEAD 2>/dev/null)"
export T5_W_LOG="$LOG" T5_W_MODE="$MODE" T5_W_ARMED_UTC="$(utc)" T5_W_SHA="$(shasum -a 256 "$AVAIL" | cut -c1-64)"
# new session (survives the terminal / tool closing), nohup, Mac kept awake (idle and, on AC, system sleep)
python3 -c 'import os, sys; os.setsid(); os.execvp(sys.argv[1], sys.argv[1:])' \
  nohup caffeinate -is /bin/bash "$STATE/arm_t5.armed.sh" __wait >> "$LOG" 2>&1 < /dev/null &
sleep 3
if [ -f "$STATE/arm.pid" ] && kill -0 "$(cat "$STATE/arm.pid")" 2>/dev/null; then
  say "ARMED: waiter pid $(cat "$STATE/arm.pid"), launch $( [ "$MODE" = resume ] && echo now || echo "at $TARGET_UTC") ; status: ops/t5_arm/status_t5.sh ; disarm: ops/t5_arm/disarm_t5.sh"
  sleep 0.3; exit 0
fi
say "FAILED to start the waiter (see $LOG)"; st state=refused reason="waiter did not start"; sleep 0.3; exit 2

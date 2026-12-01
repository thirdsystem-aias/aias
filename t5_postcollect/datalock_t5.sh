#!/bin/zsh
# datalock_t5.sh -- AIAS v0.45 (t5): the post-collection steps of the LOCKED plan, in the locked order, one command.
#   LOCK_STEPS 12  acquisition lock: commit raw + journal + log + availability (+ budget state), tag
#                  v0.45-acquisition-locked, push                                   [GO before tag, GO before push]
#   LOCK_STEPS 13.1 coding with the J1 winner (claude-sonnet-5-5; paid, 72 judge calls in the $2.50 reserve)
#                                                                                   [GO before the paid run]
#   LOCK_STEPS 13.2 scoring ONCE (Ranking pending: no --ranking-stage2; Grounding not measured: no --component)
#                  commit, tag v0.45-scoring-locked, push               [GO before the run, before tag, before push]
#   RUNBOOK_t5 5-6 S-Q sensitivity (DEVIATIONS Entry 2), commit, tag v0.45-scored, push [GO before tag, before push]
# then writes the facts inputs it can (BUDGET_EVENTS from the collection log; the locked test re-run line) and STOPS:
# the pipeline merge, fill, PDFs, review and website (RUNBOOK_t5 steps 7-18) stay with the runner.
#
# Every stage first checks its preconditions and refuses (exit 2, reason logged) on any failure. It is resumable:
# a stage whose result is already on origin is skipped. Nothing here edits a locked file.
#
# usage:  zsh t5_postcollect/datalock_t5.sh            # full run, asks GO (type GO + Enter) before each step
#         zsh t5_postcollect/datalock_t5.sh --check-only  # preconditions + report only (what the post-collection
#                                                           # chain runs); no write to the repository
#         zsh t5_postcollect/datalock_t5.sh --plan        # print the plan and the exact commands, nothing else
# env:    WT (default ~/aias/_worktrees/v0.45)  BRANCH (v0.45)  RUNTMP (~/aias/_worktrees/_runner_tmp)
#         KIT_STATUS (RUNTMP/t5_arm/status.json)  COMMIT_TRAILER (text appended to commit messages, optional)
#         ACCEPT_INCOMPLETE="<who, when, channel>"  lock with fewer than 876 answered calls before the re-run pass
#         REHEARSAL=1 + AUTO_GO=1: rehearsal only (refused unless origin is a local path under RUNTMP)
setopt pipefail no_nomatch
MODE=${1:-full}
WT=${WT:-$HOME/aias/_worktrees/v0.45}
BRANCH=${BRANCH:-v0.45}
RUNTMP=${RUNTMP:-$HOME/aias/_worktrees/_runner_tmp}
KIT_STATUS=${KIT_STATUS:-$RUNTMP/t5_arm/status.json}
PC=${0:A:h}
TS=$(date -u +%Y%m%dT%H%M%SZ)
LOG=${DATALOCK_LOG:-$RUNTMP/t5_datalock_$TS.log}
STATUS_OUT=${STATUS_OUT:-$RUNTMP/t5_datalock_status.json}
INPUTS=${INPUTS:-$RUNTMP/t5_datalock_inputs}
export PYTHONDONTWRITEBYTECODE=1
mkdir -p $RUNTMP ${LOG:h}

PREREG_TAG=v0.45-prereg-r1;          PREREG_COMMIT=f827d9d7eff6f756c3a10bfae886d9d624d2f958
ACQ_TAG=v0.45-acquisition-locked;    SCORE_TAG=v0.45-scoring-locked;    SCORED_TAG=v0.45-scored
V42_ACQ_COMMIT=a790bb1ac552adfc6615b0bcb49430aa95e7bc16   # v0.42-acquisition-locked^{} (LOCK_STEPS 0.4)
V42_SCORE_COMMIT=31c64c64656b7b0393eca49e5d10384744475dd9 # v0.42-scoring-locked^{} (RUNBOOK_t5 section 0)
T4_RAW_SHA=f3109091f51af7899098d83a1d7b2080a26a06824caa5f6fc0486f3d6196d4bf   # prereg 4.5 / 5.1
JUDGE=claude-sonnet-5-5                                    # DEVIATIONS Entry 1 (J1 PASS)
EXPECTED=876
KNOWN_TEST_FAILS=(test_judge_and_parity_refuse_before_lock test_projection_pause_after_s1_run_1)
D=osf/v45/data

say()  { print -r -- "$*" | tee -a $LOG }
stat_json() {  # stage result reason
  python3 -c 'import json,sys,datetime;json.dump({"stage":sys.argv[1],"result":sys.argv[2],"reason":sys.argv[3],"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"log":sys.argv[4],"worktree":sys.argv[5]},open(sys.argv[6],"w"),indent=1)' "$1" "$2" "$3" "$LOG" "$WT" "$STATUS_OUT"
}
STAGE=pre
refuse() { say "REFUSED [$STAGE]: $*"; stat_json $STAGE refused "$*"; [[ -n $NOTIFY ]] && osascript -e "display notification \"t5 $STAGE refused: see log\" with title \"AIAS t5\"" >/dev/null 2>&1; exit 2 }
ok()   { say "  PASS  $*" }
go() {   # one irreversible step
  say ""; say ">>> NEXT (irreversible): $1"
  if [[ $AUTO_GO == 1 ]]; then
    [[ $REHEARSAL == 1 && $REMOTE_LOCAL == 1 ]] || refuse "AUTO_GO is for the rehearsal against a local origin only"
    say "    GO (automatic: REHEARSAL against $REMOTE_URL)"; return 0
  fi
  print -n "    Type GO and Enter to do it, anything else stops here: "
  local ans; read -r ans
  say "    answer: ${ans:-<empty>}"
  [[ $ans == GO ]] || { say "STOPPED before: $1 (no GO). Re-run this script to continue from here."; stat_json $STAGE stopped "no GO before: $1"; exit 3 }
}
remote_commit() {  # tag -> peeled commit on origin ('' if absent)
  local out; out=$(git -C $WT ls-remote origin "refs/tags/$1*" 2>/dev/null) || return 1
  local p=$(print -r -- "$out" | awk -v t="refs/tags/$1^{}" '$2==t{print $1}')
  [[ -z $p ]] && p=$(print -r -- "$out" | awk -v t="refs/tags/$1" '$2==t{print $1}')
  print -r -- $p
}
run() { say "  \$ ${(j: :)${(q-)@}}"; "$@" 2>&1 | tee -a $LOG; return ${pipestatus[1]} }

T4=$INPUTS/t4
CODE_CMD="python3 -u osf/v45/scripts/code_t5_v0_45.py --code $D/t5_raw.jsonl $D/coded --judge $JUDGE > $D/code_v0_45.log 2>&1"
SCORE_CMD="python3 osf/v45/scripts/score_v0_45.py --run --t4-dir $T4 --t4-brand-table $T4/v42_brand_table.csv --j1 $D/judge_parity_J1_v0_45.json > osf/v45/score_v0_45.log 2>&1"
SQ_CMD="python3 osf/v45/sensitivity/quotes_v0_45.py --t5 --t4-dir $T4 --t4-sq-dir osf/v45/sensitivity/t4_SQ --j1 $D/judge_parity_J1_v0_45.json > osf/v45/sensitivity/sq_v0_45.log 2>&1"
plan() {
  say "PLAN (worktree $WT, branch $BRANCH, origin $(git -C $WT remote get-url origin 2>/dev/null))"
  say "  0  preconditions, read-only (collection finished, no process, no open batch, files, manifest, coder pin,"
  say "     J1 winner, key name, v0.42 tags, locked tests) and BUDGET_EVENTS from the collection log"
  say "  A  LOCK_STEPS 12: git add $D/{t5_raw.jsonl,t5_batches.jsonl,collect_v0_45.log,t5_availability_v0_45.json}"
  say "     (+ t5_budget_state.json if present); commit '<answered>/876 ... recorded spend ...'; GO -> tag -a $ACQ_TAG;"
  say "     GO -> git push origin $BRANCH && git push origin refs/tags/$ACQ_TAG; verify with ls-remote"
  say "  B  LOCK_STEPS 13.1: GO (paid judge) -> $CODE_CMD"
  say "     checks: exit 0, 10 tables, 0 R_ERR in v23_phase_a.csv, no 'Judge error' in the log; commit tables + log"
  say "  C  LOCK_STEPS 13.2: t4 inputs to $T4 (t4_raw.jsonl at v0.42-acquisition-locked, sha256 checked; coded/ and"
  say "     v42_brand_table.csv at v0.42-scoring-locked); GO (runs ONCE) -> $SCORE_CMD"
  say "     commit verdicts + unit table + log; GO -> tag -a $SCORE_TAG; GO -> push branch + tag"
  say "  D  RUNBOOK_t5 5-6: $SQ_CMD"
  say "     commit osf/v45/sensitivity/out + log; GO -> tag -a $SCORED_TAG; GO -> push branch + tag"
  say "  E  facts inputs: $RUNTMP/t5_facts_inputs.json (BUDGET_EVENTS, test re-run line); then STOP (runner: steps 7-18)"
}

precheck() {
  STAGE=pre
  say "== 0. preconditions $(date -u +%FT%TZ) =="
  [[ -d $WT/.git || -f $WT/.git ]] || refuse "no worktree at $WT"
  cd $WT || refuse "cd $WT"
  REMOTE_URL=$(git remote get-url origin); REMOTE_LOCAL=0
  [[ $REMOTE_URL == /* && $REMOTE_URL == $RUNTMP/* ]] && REMOTE_LOCAL=1
  if [[ $REHEARSAL == 1 ]]; then
    [[ $REMOTE_LOCAL == 1 ]] || refuse "REHEARSAL=1 but origin is not a local path under $RUNTMP ($REMOTE_URL)"
    ok "REHEARSAL against local origin $REMOTE_URL"
  else
    [[ $REMOTE_LOCAL == 0 ]] || refuse "origin is a rehearsal remote ($REMOTE_URL) but REHEARSAL is not set"
    python3 -c 'import anthropic,sys; sys.exit(1 if getattr(anthropic,"STUB",False) else 0)' 2>/dev/null \
      || refuse "the rehearsal stub 'anthropic' is on PYTHONPATH; unset PYTHONPATH"
  fi
  [[ $(git branch --show-current) == $BRANCH ]] || refuse "worktree is on $(git branch --show-current), not $BRANCH"
  [[ -z $(git status --short --untracked-files=no) ]] || refuse "tracked changes in $WT: $(git status --short --untracked-files=no | head -5 | tr '\n' ' ')"
  ok "on $BRANCH, no tracked change; HEAD $(git rev-parse --short HEAD)"
  git fetch -q origin $BRANCH 2>>$LOG || refuse "git fetch origin $BRANCH failed"
  git merge-base --is-ancestor origin/$BRANCH HEAD || refuse "HEAD does not contain origin/$BRANCH (pull first, read what changed)"
  AHEAD=$(git rev-list --count origin/$BRANCH..HEAD)
  ok "HEAD contains origin/$BRANCH; $AHEAD local commit(s) not on origin: $(git log --format='%h %s' origin/$BRANCH..HEAD | tr '\n' ';')"
  [[ $(remote_commit $PREREG_TAG) == $PREREG_COMMIT ]] || refuse "$PREREG_TAG on origin is not $PREREG_COMMIT"
  [[ $(remote_commit v0.42-acquisition-locked) == $V42_ACQ_COMMIT ]] || refuse "v0.42-acquisition-locked on origin is not $V42_ACQ_COMMIT"
  [[ $(remote_commit v0.42-scoring-locked) == $V42_SCORE_COMMIT ]] || refuse "v0.42-scoring-locked on origin is not $V42_SCORE_COMMIT"
  git merge-base --is-ancestor $PREREG_COMMIT HEAD || refuse "HEAD does not descend from the prereg commit"
  ok "tags on origin: $PREREG_TAG -> ${PREREG_COMMIT:0:7}, v0.42-acquisition-locked -> ${V42_ACQ_COMMIT:0:7}, v0.42-scoring-locked -> ${V42_SCORE_COMMIT:0:7}"
  local procs; procs=$(pgrep -fl "acquire_v[0-9][0-9_.]*\.py.*--collect")
  [[ -z $procs ]] || refuse "a paid collection is running: $procs"
  ok "no acquire_v*.py --collect process"

  # --- the collection has finished (collection log; the arm kit's status file if it exists)
  [[ -f $D/collect_v0_45.log ]] || refuse "no collection log $D/collect_v0_45.log"
  LOGSTATE=$(python3 $PC/budget_events_t5.py --log $D/collect_v0_45.log --state)
  [[ $LOGSTATE == finished ]] || refuse "collection log state is '$LOGSTATE' (needs a last 'result: done|stop' line)"
  LAST_RESULT=$(grep -E '^result: (done|pause|stop) ' $D/collect_v0_45.log | tail -1 | cut -c1-160)
  ok "collection log finished: $LAST_RESULT"
  if [[ -f $KIT_STATUS ]]; then
    KS=$(python3 -c 'import json,os,sys,datetime as d
p=sys.argv[1]; s=json.load(open(p)).get("state")
w=d.datetime(2026,12,3,6,tzinfo=d.timezone.utc).timestamp()
print(s if os.path.getmtime(p)>=w or os.environ.get("REHEARSAL")=="1" else "stale:"+str(s))' $KIT_STATUS 2>&1)
    [[ $KS == finished ]] || refuse "arm kit status $KIT_STATUS says '$KS' (needs \"state\": \"finished\" written after the window opened)"
    ok "arm kit status: finished ($KIT_STATUS)"
  else
    say "  note  no arm kit status file at $KIT_STATUS; the collection log decides"
  fi
  # --- read-only status (LOCK_STEPS 12: no process, no open batch, numbers reported)
  AIAS_ROOT=$WT python3 osf/v45/lock/status_v0_45.py > $INPUTS.status.txt 2>&1 || refuse "status_v0_45.py failed: $(tail -3 $INPUTS.status.txt)"
  cat $INPUTS.status.txt >> $LOG
  grep -q '^collection processes: none' $INPUTS.status.txt || refuse "status: a collection process is listed"
  grep -q 'open (in flight or left by a stopped run): \[\]' $INPUTS.status.txt || refuse "status: open batches: $(grep 'open (in flight' $INPUTS.status.txt)"
  ANSWERED=$(sed -nE 's/.*calls answered: ([0-9]+) of .*/\1/p' $INPUTS.status.txt | head -1)
  RAWLINES=$(sed -nE 's/^raw lines: ([0-9]+);.*/\1/p' $INPUTS.status.txt | head -1)
  [[ -n $ANSWERED && -n $RAWLINES ]] || refuse "could not read answered/raw lines from status_v0_45.py"
  grep -E '^MC_Served: ' $INPUTS.status.txt | tee -a $LOG >/dev/null
  ok "status: $ANSWERED of $EXPECTED calls answered, $RAWLINES raw lines, no process, no open batch"
  if (( ANSWERED < EXPECTED )); then
    if [[ $LAST_RESULT == "result: stop"* ]]; then ok "fewer than $EXPECTED answered after a stop (window or cap): unanswered calls are missing cells (prereg 5.4)"
    elif grep -q '^=== re-run pass' $D/collect_v0_45.log; then ok "fewer than $EXPECTED answered after the logged re-run pass (LOCK_STEPS 11)"
    elif [[ -n $ACCEPT_INCOMPLETE ]]; then say "  WAIVED  re-run pass not run; accepted by: $ACCEPT_INCOMPLETE"
    else refuse "$ANSWERED of $EXPECTED answered, last result 'done' and no re-run pass logged: run LOCK_STEPS 11 first (or set ACCEPT_INCOMPLETE=\"<who, when>\")"; fi
  fi

  # --- files of LOCK_STEPS 12
  for f in t5_raw.jsonl t5_batches.jsonl collect_v0_45.log t5_availability_v0_45.json; do
    [[ -s $D/$f ]] || refuse "missing or empty: $D/$f"
  done
  ok "files present: t5_raw.jsonl t5_batches.jsonl collect_v0_45.log t5_availability_v0_45.json$([[ -f $D/t5_budget_state.json ]] && print ' t5_budget_state.json')"
  BAD=$(python3 -c 'import json,sys
n=b=0
for l in open(sys.argv[1],encoding="utf-8"):
    if not l.strip(): continue
    n+=1
    try: json.loads(l)
    except Exception: b+=1
print(n,b)' $D/t5_raw.jsonl)
  [[ ${BAD#* } == 0 ]] || refuse "t5_raw.jsonl has ${BAD#* } unparseable line(s)"
  [[ ${BAD% *} == $RAWLINES ]] || refuse "t5_raw.jsonl has ${BAD% *} lines, status said $RAWLINES"
  RAW_SHA=$(shasum -a 256 $D/t5_raw.jsonl | cut -d' ' -f1)
  SPENT=$(python3 -c 'import sys; sys.path.insert(0,"osf/v45/scripts"); import acquire_v0_45 as AQ, budget_v0_45 as BG
s=BG.Ledger(AQ.RAW_PATH, AQ.STATE_PATH).summary(); print("%.4f %.2f" % (s["spent_usd"], s["judge_reserve_usd"]))') || refuse "could not compute the recorded spend"
  ok "t5_raw.jsonl: $RAWLINES lines, all JSON; sha256 $RAW_SHA; recorded spend \$${SPENT% *} incl. the \$${SPENT#* } judge reserve"
  # --- locked files unchanged (manifest), DEVIATIONS append-only since the tag
  local nbad; nbad=$(shasum -a 256 -c osf/v45/prereg/LOCK_MANIFEST_v0_45.sha256 2>/dev/null | grep -v ': OK$' | grep -v '^osf/v45/anchor/DEVIATIONS.md: FAILED$' | wc -l | tr -d ' ')
  [[ $nbad == 0 ]] || refuse "LOCK_MANIFEST: $nbad locked file(s) differ: $(shasum -a 256 -c osf/v45/prereg/LOCK_MANIFEST_v0_45.sha256 2>/dev/null | grep -v ': OK$' | tr '\n' ' ')"
  local dtag dman; dtag=$(git show $PREREG_TAG:osf/v45/anchor/DEVIATIONS.md | shasum -a 256 | cut -d' ' -f1)
  dman=$(awk '$2=="osf/v45/anchor/DEVIATIONS.md"{print $1}' osf/v45/prereg/LOCK_MANIFEST_v0_45.sha256)
  [[ $dtag == $dman ]] || refuse "DEVIATIONS.md at $PREREG_TAG does not match the manifest"
  python3 -c 'import sys; a=open(sys.argv[1],"rb").read(); b=open(sys.argv[2],"rb").read(); sys.exit(0 if b.startswith(a) else 1)' \
    =(git show $PREREG_TAG:osf/v45/anchor/DEVIATIONS.md) osf/v45/anchor/DEVIATIONS.md || refuse "DEVIATIONS.md is not an append to the locked version"
  ok "LOCK_MANIFEST: every locked file OK; DEVIATIONS.md = the locked text + later entries ($(grep -c '^## ' osf/v45/anchor/DEVIATIONS.md) '## ' headings)"
  python3 $PC/coder_pin_t5.py $WT > $INPUTS.blob.txt 2>&1 \
    || refuse "v0.42 coder blob differs from the pin: $(cat $INPUTS.blob.txt)"
  ok "v0.42 coder blob $(cat $INPUTS.blob.txt)"
  python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); sys.exit(0 if d.get("judge")==sys.argv[2] and d.get("verdict",{}).get("pass") is True and d.get("t4_codes") else 1)' $D/judge_parity_J1_v0_45.json $JUDGE \
    || refuse "J1 record does not name $JUDGE as a passing judge with t4 codes"
  ok "J1 record: judge $JUDGE, pass, t4 codes present"
  [[ -n $ANTHROPIC_API_KEY ]] || refuse "ANTHROPIC_API_KEY is not set (needed by the judge)"
  ok "ANTHROPIC_API_KEY set (name only)"

  locked_tests
  python3 $PC/budget_events_t5.py --log $D/collect_v0_45.log --out $RUNTMP/t5_budget_events.json | tee -a $LOG
  ok "BUDGET_EVENTS written to $RUNTMP/t5_budget_events.json (read it before the fill)"
}

locked_tests() {  # G2 line for the facts file (RUNBOOK_t5 step 8); refuses on any failure outside the known two
  python3 osf/v45/scripts/tests/run_all_v0_45.py > $INPUTS.tests.txt 2>&1
  TESTS_RESULT=$(grep '^RESULT' $INPUTS.tests.txt | tail -1)
  local fails; fails=(${(f)"$(sed -nE 's/^(FAIL|ERROR): ([A-Za-z0-9_]+) .*/\2/p' $INPUTS.tests.txt)"})
  local unknown=() f
  for f in $fails; do (( ${KNOWN_TEST_FAILS[(Ie)$f]} )) || unknown+=$f; done
  (( ${#unknown} == 0 )) || refuse "locked tests: unexpected failure(s) ${unknown[*]} ($TESTS_RESULT); see $INPUTS.tests.txt"
  TESTS_NOTE=""
  if (( ${fails[(Ie)test_projection_pause_after_s1_run_1]} )); then
    # known flaky: the TEST's fake runner returns the ledger's "wait" as a status (thread race); acquire's real runners
    # loop on "wait". Confirm it passes on its own before accepting it.
    local i passed=0
    for i in 1 2 3; do (cd osf/v45/scripts/tests && python3 -m unittest -q test_acquire_v0_45.TestCollectionFlow.test_projection_pause_after_s1_run_1 \
        >/dev/null 2>&1) && { passed=1; break }; done
    (( passed )) || refuse "test_projection_pause_after_s1_run_1 fails on its own too"
    TESTS_NOTE=" (test_projection_pause_after_s1_run_1 failed in the suite and passed on its own: known thread race in the test's fake runner)"
  fi
  ok "locked tests: $TESTS_RESULT; failures: ${fails[*]:-none}$TESTS_NOTE"
}

msg() { if [[ -n $COMMIT_TRAILER ]]; then print -r -- "$1"$'\n\n'"$COMMIT_TRAILER"; else print -r -- "$1"; fi }

stage_A() {  # LOCK_STEPS 12
  STAGE=A
  say ""; say "== A. acquisition lock (LOCK_STEPS 12) =="
  local rc; rc=$(remote_commit $ACQ_TAG)
  if [[ -n $rc ]]; then
    git merge-base --is-ancestor $rc HEAD || refuse "$ACQ_TAG on origin ($rc) is not in HEAD"
    git diff --quiet $rc HEAD -- $D/t5_raw.jsonl || refuse "t5_raw.jsonl changed after $ACQ_TAG"
    ok "$ACQ_TAG already on origin -> ${rc:0:7}; skipping A"; return 0
  fi
  local files=($D/t5_raw.jsonl $D/t5_batches.jsonl $D/collect_v0_45.log $D/t5_availability_v0_45.json)
  [[ -f $D/t5_budget_state.json ]] && files+=$D/t5_budget_state.json
  local m="v0.45 t5 acquisition: $ANSWERED/$EXPECTED calls answered, $RAWLINES raw lines, recorded spend \$${SPENT% *} incl. the \$${SPENT#* } judge reserve (t5_raw.jsonl sha256 ${RAW_SHA:0:12})"
  local tm="AIAS v0.45 t5 raw answers locked (t5_raw.jsonl sha256 $RAW_SHA)"
  if ! git rev-parse -q --verify refs/tags/$ACQ_TAG >/dev/null; then
    say "  will commit: ${files[*]}"; say "  message: $m"; say "  then: git tag -a $ACQ_TAG -m \"$tm\" HEAD"
    go "commit the t5 data and create the local tag $ACQ_TAG"
    run git add ${files[@]} || refuse "git add"
    if ! git diff --cached --quiet; then run git commit -q -m "$(msg "$m")" || refuse "git commit"; fi
    run git tag -a $ACQ_TAG -m "$tm" HEAD || refuse "git tag"
  fi
  [[ $(git rev-parse $ACQ_TAG^{commit}) == $(git rev-parse HEAD) ]] || refuse "local $ACQ_TAG is not HEAD"
  git diff --quiet HEAD -- $D/t5_raw.jsonl || refuse "t5_raw.jsonl differs from HEAD"
  say "  local tag $ACQ_TAG -> $(git rev-parse --short HEAD) (tag object $(git rev-parse --short $ACQ_TAG))"
  go "git push origin $BRANCH && git push origin refs/tags/$ACQ_TAG  (the data lock becomes public on origin)"
  run git push origin $BRANCH || refuse "push $BRANCH"
  run git push origin refs/tags/$ACQ_TAG || refuse "push $ACQ_TAG"
  [[ $(remote_commit $ACQ_TAG) == $(git rev-parse HEAD) ]] || refuse "ls-remote does not show $ACQ_TAG at HEAD"
  ok "$ACQ_TAG on origin -> $(git rev-parse --short HEAD)"
}

stage_B() {  # LOCK_STEPS 13.1
  STAGE=B
  say ""; say "== B. coding with the J1 winner (LOCK_STEPS 13.1) =="
  [[ -n $(remote_commit $ACQ_TAG) ]] || refuse "$ACQ_TAG is not on origin (prereg 4.6: coding comes after the acquisition tag)"
  if [[ -n $(git ls-files $D/coded) ]]; then
    [[ -z $(git status --short -- $D/coded $D/code_v0_45.log) ]] || refuse "$D/coded is committed but changed on disk"
    ok "coded tables already committed ($(git ls-files $D/coded | wc -l | tr -d ' ') files); skipping B"; return 0
  fi
  [[ ! -e $D/coded ]] || refuse "$D/coded exists but is not committed (an earlier run?): move it aside and read $D/code_v0_45.log first"
  say "  command: $CODE_CMD"
  say "  paid: one judge request per v0.23 Phase A answer (prereg 4.5: at most 72 for t5, inside the \$2.50 judge reserve);"
  say "  the coder refuses (exit 3) unless $PREREG_TAG is on origin and $JUDGE is the J1 winner; halts (exit 4) on a coder blob mismatch"
  go "run the paid judge coding (claude-sonnet-5-5)"
  say "  \$ $CODE_CMD"
  caffeinate -i zsh -c "$CODE_CMD"; local ec=$?
  tail -3 $D/code_v0_45.log | tee -a $LOG
  (( ec == 0 )) || refuse "coder exit $ec (see $D/code_v0_45.log)"
  grep -q '^coded -> ' $D/code_v0_45.log || refuse "coder log has no 'coded ->' line"
  grep -q 'v0.23 judge OFF' $D/code_v0_45.log && refuse "coder ran with the v0.23 judge OFF"
  local n; n=$(ls $D/coded/*.csv 2>/dev/null | wc -l | tr -d ' ')
  [[ $n == 10 ]] || refuse "expected 10 coded tables, found $n"
  local cnt; cnt=$(python3 -c 'import csv,sys,collections; r=list(csv.DictReader(open(sys.argv[1]))); c=collections.Counter(x["label"] for x in r); print(len(r), c.get("R_ERR",0), dict(sorted(c.items())))' $D/coded/v23_phase_a.csv)
  local nerr; nerr=$(grep -c 'Judge error' $D/code_v0_45.log)
  say "  v23_phase_a.csv: rows, R_ERR, labels = $cnt; 'Judge error' lines in the log: $nerr"
  [[ $(print $cnt | cut -d' ' -f2) == 0 && $nerr == 0 ]] || refuse "judge errors in the t5 coding (R_ERR or 'Judge error'): not committed; Pablo decides (prereg 5.1)"
  run git add $D/coded $D/code_v0_45.log || refuse "git add coded"
  run git commit -q -m "$(msg "v0.45 t5 coding (LOCK_STEPS 13.1): v0.42 coder (blob pin) + v0.23 judge $JUDGE (J1 winner, DEVIATIONS Entry 1); v23 Phase A rows/R_ERR $(print $cnt | cut -d' ' -f1)/0")" || refuse "git commit coded"
  ok "coded tables committed at $(git rev-parse --short HEAD) (pushed with stage C)"
}

t4_inputs() {  # LOCK_STEPS 13.2 --t4-dir / --t4-brand-table (RUNBOOK_t5 section 0)
  rm -rf $T4 && mkdir -p $T4/coded
  git show $V42_ACQ_COMMIT:osf/v42/data/t4_raw.jsonl > $T4/t4_raw.jsonl || refuse "git show t4_raw.jsonl"
  [[ $(shasum -a 256 $T4/t4_raw.jsonl | cut -d' ' -f1) == $T4_RAW_SHA ]] || refuse "t4_raw.jsonl sha256 is not $T4_RAW_SHA"
  local f p
  for f in v19 v20 v21 v22 v23; do for p in a b; do
    git show $V42_SCORE_COMMIT:osf/v42/data/coded/${f}_phase_$p.csv > $T4/coded/${f}_phase_$p.csv || refuse "git show coded ${f}_phase_$p"
  done; done
  git show $V42_SCORE_COMMIT:osf/v42/v42_brand_table.csv > $T4/v42_brand_table.csv || refuse "git show v42_brand_table.csv"
  ok "t4 inputs in $T4: t4_raw.jsonl (sha256 ${T4_RAW_SHA:0:12}), 10 coded tables and v42_brand_table.csv at ${V42_SCORE_COMMIT:0:7}"
}

tag_push() {  # tag message
  if ! git rev-parse -q --verify refs/tags/$1 >/dev/null; then
    go "git tag -a $1 -m \"$2\" HEAD  (on $(git rev-parse --short HEAD))"
    run git tag -a $1 -m "$2" HEAD || refuse "git tag $1"
  fi
  [[ $(git rev-parse $1^{commit}) == $(git rev-parse HEAD) ]] || refuse "local $1 is not HEAD"
  go "git push origin $BRANCH && git push origin refs/tags/$1"
  run git push origin $BRANCH || refuse "push $BRANCH"
  run git push origin refs/tags/$1 || refuse "push $1"
  [[ $(remote_commit $1) == $(git rev-parse HEAD) ]] || refuse "ls-remote does not show $1 at HEAD"
  ok "$1 on origin -> $(git rev-parse --short HEAD)"
}

stage_C() {  # LOCK_STEPS 13.2, scoring once
  STAGE=C
  say ""; say "== C. scoring once (LOCK_STEPS 13.2; Ranking pending, Grounding not measured) =="
  local rc; rc=$(remote_commit $SCORE_TAG)
  if [[ -n $rc ]]; then ok "$SCORE_TAG already on origin -> ${rc:0:7}; skipping C"; return 0; fi
  [[ -n $(remote_commit $ACQ_TAG) ]] || refuse "$ACQ_TAG is not on origin"
  [[ -n $(git ls-files $D/coded) ]] || refuse "coded tables not committed (stage B)"
  t4_inputs
  if [[ -z $(git ls-files osf/v45/v45_verdicts.json) ]]; then
    [[ ! -e osf/v45/v45_verdicts.json ]] || refuse "osf/v45/v45_verdicts.json exists uncommitted: the scorer ran already; read osf/v45/score_v0_45.log"
    say "  command: $SCORE_CMD"
    go "score ONCE (score_v0_45.py --run refuses forever after; Ranking and Grounding cannot be added later except by addendum)"
    say "  \$ $SCORE_CMD"
    zsh -c "$SCORE_CMD"; local ec=$?
    tail -5 osf/v45/score_v0_45.log | tee -a $LOG
    (( ec == 0 )) || refuse "scorer exit $ec (4 = a gate G1-G3 failed: DEVIATIONS entry before anything else, prereg 5.3)"
    python3 -c 'import json; d=json.load(open("osf/v45/v45_verdicts.json")); [print("   ", k, v.get("verdict")) for k, v in d["verdicts"].items()]' | tee -a $LOG
    run git add osf/v45/v45_verdicts.json osf/v45/v45_unit_table.csv osf/v45/score_v0_45.log || refuse "git add verdicts"
    run git commit -q -m "$(msg "v0.45 scoring (once, LOCK_STEPS 13.2): v45_verdicts.json, v45_unit_table.csv and the run log (Ranking pending, Grounding not measured)")" || refuse "git commit verdicts"
  else ok "verdicts already committed"; fi
  tag_push $SCORE_TAG "AIAS v0.45 verdicts $(date +%F) (score_v0_45.py --run, once)"
}

stage_D() {  # RUNBOOK_t5 steps 5-6: S-Q, tag v0.45-scored
  STAGE=D
  say ""; say "== D. S-Q sensitivity (DEVIATIONS Entry 2) and tag $SCORED_TAG (RUNBOOK_t5 5-6) =="
  local rc; rc=$(remote_commit $SCORED_TAG)
  if [[ -n $rc ]]; then ok "$SCORED_TAG already on origin -> ${rc:0:7}; skipping D"; return 0; fi
  [[ -n $(remote_commit $SCORE_TAG) ]] || refuse "$SCORE_TAG is not on origin"
  [[ -f $T4/t4_raw.jsonl ]] || t4_inputs
  if [[ -z $(git ls-files osf/v45/sensitivity/out) ]]; then
    [[ ! -e osf/v45/sensitivity/out ]] || refuse "osf/v45/sensitivity/out exists uncommitted: S-Q ran already; read osf/v45/sensitivity/sq_v0_45.log"
    say "  \$ $SQ_CMD"
    zsh -c "$SQ_CMD"; local ec=$?
    tail -3 osf/v45/sensitivity/sq_v0_45.log | tee -a $LOG
    (( ec == 0 )) || refuse "S-Q exit $ec"
    run git add osf/v45/sensitivity/out osf/v45/sensitivity/sq_v0_45.log || refuse "git add S-Q"
    run git commit -q -m "$(msg "v0.45 S-Q sensitivity (DEVIATIONS Entry 2, after the primary run, same inputs): osf/v45/sensitivity/out and its log")" || refuse "git commit S-Q"
  else ok "S-Q outputs already committed"; fi
  tag_push $SCORED_TAG "AIAS v0.45 scored: coded tables, t5_raw.jsonl, v45_verdicts.json, v45_unit_table.csv and S-Q (sensitivity/out)"
}

stage_E() {  # facts inputs the fill needs and the scorer does not hold (RUNBOOK_t5 step 8)
  STAGE=E
  say ""; say "== E. facts inputs =="
  locked_tests
  python3 -c 'import json,sys; b=json.load(open(sys.argv[1])); json.dump({"BUDGET_EVENTS": b["BUDGET_EVENTS"], "BUDGET_EVENTS_sources": b["sources"], "TESTS_RESULT": sys.argv[2], "TESTS_NOTE": sys.argv[3], "note": "inputs for papers/v0_45/facts.json; MONTH, DEPOSIT, G2 sentence and DEVIATIONS titles are written by the runner (RUNBOOK_t5 step 8)"}, open(sys.argv[4], "w"), indent=1, ensure_ascii=False)' \
    $RUNTMP/t5_budget_events.json "$TESTS_RESULT" "$TESTS_NOTE" $RUNTMP/t5_facts_inputs.json || refuse "facts inputs"
  ok "wrote $RUNTMP/t5_facts_inputs.json"
  say "DONE through $SCORED_TAG. Next (runner): RUNBOOK_t5 steps 7-18 (merge pipeline, facts.json, charts, fill, PDFs, review, OSF, website)."
}

# ------------------------------------------------------------------ main
: > $LOG
say "datalock_t5.sh $MODE  $(date '+%F %T %Z') / $(date -u +%FT%TZ)  log $LOG"
if [[ $REHEARSAL == 1 ]]; then
  export ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY:-SYNTHETIC-REHEARSAL-NO-CALL}
elif [[ -z $ANTHROPIC_API_KEY ]]; then
  source ~/.zshrc >/dev/null 2>&1
fi
cd $WT || { print "no worktree $WT"; exit 2 }
plan
[[ $MODE == --plan ]] && exit 0
precheck
if [[ $MODE == --check-only ]]; then
  stat_json pre pass "all preconditions passed; data lock not started (needs datalock_t5.sh with GO)"
  say "CHECK-ONLY: every precondition passed. Nothing was written to the repository. Next: zsh $PC/datalock_t5.sh (GO prompts)."
  exit 0
fi
stage_A; stage_B; stage_C; stage_D; stage_E
stat_json E done "through $SCORED_TAG"

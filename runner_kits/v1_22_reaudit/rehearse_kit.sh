#!/bin/zsh
# Rehearsal of the v1.22 re-audit kit with a STUB collector. Makes no web request, no paid call, writes nothing in
# any worktree: everything goes to ~/aias/_worktrees/_runner_tmp/v122_reaudit_rehearsal/<UTC>/. The stub copies
# v1.13's deposited pass-1 records (read-only) as if they were pass 3, so the post-check has real-shaped input.
setopt no_unset
KIT=${0:A:h}
PIPE=$HOME/aias/_worktrees/v1.22-pipeline
SB=$HOME/aias/_worktrees/_runner_tmp/v122_reaudit_rehearsal/$(date -u +%Y%m%dT%H%M%SZ)
mkdir -p $SB/v045/data $SB/out
print "sandbox $SB"
python3 - $SB/v045/data <<'PY'
import json, sys
d = sys.argv[1]
with open(f"{d}/t5_raw.jsonl", "w") as f:
    for i in range(876):
        f.write(json.dumps({"call_id": f"v45-syn-{i:04d}", "started_utc": "2026-12-03T06:00:05+00:00",
                            "text": "synthetic", "status": "ok", "error": None}) + "\n")
PY
LOGF=$SB/v045/data/collect_v0_45.log
print "1 /sbin/launchd" > $SB/ps_clean.txt
print "4242 python3 -u osf/v45/scripts/acquire_v0_45.py --collect" > $SB/ps_paid.txt
STUB="python3 -c \"
import json, shutil, datetime
shutil.copy('$PIPE/osf/methodology/v1_13/audit/v1_13_audit_records.jsonl', '$SB/out/v1_22_reaudit_records_pass3.jsonl')
w = json.load(open('$PIPE/osf/methodology/v1_13/audit/window_pass1.json'))
w.update({'pass': 3, 'prereg_commit': 'd62c711b2818b5922e1ba94a33a4d24bd809ad1f',
          'audit_v1_13_sha256': '37ed8830a3c62fd5d4985542a8db8100ffa789374af949037ef630486885ab3a', 'STUB': True})
json.dump(w, open('$SB/out/window_pass3.json', 'w'), indent=2)
print('stub collector done')\""
export REAUDIT_PIPELINE=$PIPE REAUDIT_V045=$SB/v045 REAUDIT_RECORDS=$SB/out/v1_22_reaudit_records_pass3.jsonl
export REAUDIT_LOG_DIR=$SB/logs REAUDIT_CHECK_DIR=$SB/out REAUDIT_PS_FILE=$SB/ps_clean.txt
pf() { python3 $KIT/reaudit_preflight.py > $SB/pf.json; local rc=$?
       print -n "rc=$rc refusals=$(python3 -c 'import json;print(json.load(open("'$SB/pf.json'"))["refusals"])')"; }
st() { python3 -c 'import json;d=json.load(open("'$REAUDIT_LOG_DIR/status.json'"));print(d["state"], d.get("refusals",""))' }
res() { print -- "$1 | expect $2 | got $3"; }

res "R0 live preflight, real paths, now" refused "$(env -u REAUDIT_V045 -u REAUDIT_RECORDS -u REAUDIT_PS_FILE python3 $KIT/reaudit_preflight.py > $SB/r0.json; print rc=$?) $(python3 -c 'import json;print(json.load(open("'$SB/r0.json'"))["refusals"])')"
export REAUDIT_NOW=2026-12-03T05:59:00+00:00
print "result: done {}" > $LOGF
res "R1 before t5 window opens" "refused clock" "$(pf)"
export REAUDIT_NOW=2026-12-03T14:00:00+00:00
print "result: pause {}" > $LOGF
res "R2 t5 ended in PAUSE" "refused t5" "$(pf)"
res "R3 PAUSE + C5 resolved note" eligible "$(REAUDIT_C5_RESOLVED='rehearsal note' pf)"
print "result: done {}" > $LOGF; head -875 $SB/v045/data/t5_raw.jsonl > $SB/r875 && cp $SB/v045/data/t5_raw.jsonl $SB/r876 && cp $SB/r875 $SB/v045/data/t5_raw.jsonl
res "R4 done with 875/876 answered" "refused t5 (re-run pass may follow)" "$(pf)"
printf "result: done {}\n=== re-run pass x ===\nresult: done {}\n" > $LOGF
res "R5 875/876 after the one re-run pass" eligible "$(pf)"
cp $SB/r876 $SB/v045/data/t5_raw.jsonl; print "result: done {}" > $LOGF
res "R6 paid process in ps" "refused no_paid_job" "$(REAUDIT_PS_FILE=$SB/ps_paid.txt pf)"
res "R7 after kit NOT_AFTER" "refused clock_not_after" "$(REAUDIT_NOW=2026-12-06T06:30:00+00:00 pf)"
: > $LOGF
res "R8 no result line, inside t5 window" "refused t5" "$(pf)"
res "R9 no result line, past t5 72-h deadline" eligible "$(REAUDIT_NOW=2026-12-06T06:30:00+00:00 REAUDIT_NOT_AFTER=2026-12-07T06:00:00+00:00 pf)"
print "result: done {}" > $LOGF
mkdir $REAUDIT_LOG_DIR 2>/dev/null; mkdir $REAUDIT_LOG_DIR/.lock
zsh $KIT/start_reaudit.sh --stub "$STUB" > $SB/r10.out 2>&1; res "R10 start while lock held" "exit 4" "exit $?"
rmdir $REAUDIT_LOG_DIR/.lock
zsh $KIT/start_reaudit.sh --stub "exit 1" > $SB/r11.out 2>&1; res "R11 stub collector fails" "exit 6, failed" "exit $? $(st)"
zsh $KIT/start_reaudit.sh --stub "$STUB" > $SB/r12.out 2>&1; res "R12 stub run end to end" "exit 0, finished_checks_ok" "exit $? $(st)"
python3 -c 'import json,glob;f=sorted(glob.glob("'$REAUDIT_LOG_DIR'/postcheck_*.json"))[-1];d=json.load(open(f));print("   post-check:", [(c["check"],c["ok"]) for c in d["hard_checks"]]);print("   reported p1 outcomes:", d["reported"]["p1_outcomes_pass3"], "min recorded hop gap", d["reported"]["min_recorded_hop_gap_same_host"]["min_gap_s"])'
zsh $KIT/start_reaudit.sh --stub "$STUB" > $SB/r13.out 2>&1; res "R13 second start after a finished run" "exit 3 records_absent" "exit $? $(st)"
rm -rf $SB/out/*; : > $LOGF
( sleep 5; print "result: done {}" >> $LOGF ) &
REAUDIT_POLL_S=2 zsh $KIT/start_reaudit.sh --wait --stub "$STUB" > $SB/r14.out 2>&1; res "R14 --wait: refused until t5 log says done, then runs" "exit 0, finished_checks_ok" "exit $? $(st) $(python3 -c 'import json;print([h[1] for h in json.load(open("'$REAUDIT_LOG_DIR/status.json'"))["history"]])')"
print "sandbox kept: $SB"

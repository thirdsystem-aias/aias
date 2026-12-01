#!/bin/zsh
# rehearse_datalock_t5.sh -- SYNTHETIC REHEARSAL of the post-collection chain and the data-lock script, on branch
# rehearsal-t5 in a scratch clone whose "origin" is a local bare repository under RUNTMP. Nothing reaches GitHub,
# nothing is paid: the judge is the stub in rehearsal_stub/ (PYTHONPATH) and ANTHROPIC_API_KEY is a dummy, so even a
# real SDK would be refused. The real worktree ~/aias/_worktrees/v0.45 is only read (3-row fixture, offline).
#   zsh t5_postcollect/rehearse_datalock_t5.sh [OUTDIR]     (default ~/aias/_worktrees/_runner_tmp/t5pc_rehearsal)
setopt pipefail no_nomatch
PC=${0:A:h}
R=${1:-$HOME/aias/_worktrees/_runner_tmp/t5pc_rehearsal}
[[ $R == $HOME/aias/_worktrees/_runner_tmp/* ]] || { print "OUTDIR must be under _runner_tmp"; exit 2 }
rm -rf $R && mkdir -p $R
exec > >(tee -a $R/rehearsal.log) 2>&1
export PYTHONDONTWRITEBYTECODE=1
t() { print "[$(date +%T)] $*" }
t "1. scratch origin (bare, shared objects) and work clone on rehearsal-t5"
git clone -q --bare --shared $HOME/aias $R/origin.git || exit 2
git -C $R/origin.git for-each-ref --format='%(refname)' refs/tags | grep -E 'refs/tags/v0\.45-(acquisition-locked|scoring-locked|scored)$' && { print "unexpected t5 tag in source"; exit 2 }
git clone -q --shared -b rehearsal-t5 $R/origin.git $R/work || exit 2
git -C $R/work config user.name "Synthetic Rehearsal"; git -C $R/work config user.email noreply@anthropic.com
t "   origin = $(git -C $R/work remote get-url origin); HEAD $(git -C $R/work rev-parse --short HEAD)"
t "2. synthetic t5 collection + 3-row fixture"
python3 $PC/rehearsal_make_data_t5.py $R/work $R/fixture/t5_fixture_3rows.jsonl || exit 2
t "3. coder on the 3-row fixture, offline, with the REAL v0.45 worktree's locked code (judge OFF: --judge is refused off the real file)"
V=$HOME/aias/_worktrees/v0.45
(cd $V && python3 osf/v45/scripts/code_t5_v0_45.py --code $R/fixture/t5_fixture_3rows.jsonl $R/fixture/coded_offline); print "   exit $?"
t "   and the v0.23 judge proxy on the same 3 rows with the stub client (the request the real run would send)"
PYTHONPATH=$PC/rehearsal_stub T5_STUB_LOG=$R/fixture/stub_requests.jsonl python3 $PC/fixture_judge_t5.py $V $R/fixture/t5_fixture_3rows.jsonl
print "   stub requests:"; cat $R/fixture/stub_requests.jsonl

export REHEARSAL=1 RUNTMP=$R WT=$R/work BRANCH=rehearsal-t5 KIT_STATUS=$R/t5_status.json
export PYTHONPATH=$PC/rehearsal_stub T5_STUB_LOG=$R/stub_requests.jsonl ANTHROPIC_API_KEY=SYNTHETIC-REHEARSAL-NO-CALL
python3 -c 'import anthropic; assert anthropic.STUB' || { print "stub not first on PYTHONPATH"; exit 2 }
t "4. chain: starts while the log shows a running invocation; the final 'result: done' line is appended after 20 s"
POLL=5 QUIET_MIN=0 zsh $PC/wait_and_check_t5.sh & CH=$!
sleep 20
cat $R/final_result_line.txt >> $R/work/osf/v45/data/collect_v0_45.log
wait $CH; print "   chain exit $?"
cat $R/t5_postcollect_chain.log
t "5. negative check: datalock --check-only with the kit status saying 'running' must refuse"
print '{"state": "running"}' > $KIT_STATUS
STATUS_OUT=$R/neg_status.json DATALOCK_LOG=$R/neg.log zsh $PC/datalock_t5.sh --check-only > /dev/null 2>&1; print "   exit $? ($(grep REFUSED $R/neg.log))"
print '{"state": "finished"}' > $KIT_STATUS
t "6. full data-lock script, AUTO_GO (rehearsal only), against the local origin"
AUTO_GO=1 DATALOCK_LOG=$R/datalock_full.log zsh $PC/datalock_t5.sh; print "   datalock exit $?"
t "7. idempotence: a second run skips every stage"
AUTO_GO=1 DATALOCK_LOG=$R/datalock_again.log zsh $PC/datalock_t5.sh > /dev/null 2>&1; print "   exit $?"; grep -E 'skipping|REFUSED|already' $R/datalock_again.log
t "8. results"
git -C $R/origin.git for-each-ref --format='%(refname:short) %(objectname:short) -> %(*objectname:short)' 'refs/tags/v0.45*'
git -C $R/work log --format='%h %s' -6
print "   stub judge requests: $(wc -l < $R/stub_requests.jsonl 2>/dev/null)"
print "   GitHub refs untouched:"; git -C $HOME/aias/_worktrees/v0.45 ls-remote origin 'refs/tags/v0.45*'
t "DONE"

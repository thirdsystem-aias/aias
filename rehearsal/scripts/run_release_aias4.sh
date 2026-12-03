#!/bin/zsh
# AIAS 4.0 release, the day GB = PASS: read-only pre-flight, then the locked scorer's three modes, each once, in the
# order of pre-registration section 11.3. Run from the aias-4.0-ready worktree (it holds the lock's anchor and manifest,
# SCORER_NOTES N28). Stops at the first non-zero exit (2 = halt, 3 = refused). Commits, tags, pushes and OSF are NOT
# done here (coordinator / Pablo's gates).
#   usage: zsh rehearsal/scripts/run_release_aias4.sh LOG_DIR
set -u
W=${0:A:h:h:h}; cd $W
L=${1:?LOG_DIR}; mkdir -p $L
PY=~/aias/venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
S=osf/aias_4_0/scripts/score_aias_4_0.py
log() { print -r -- "$(date -u +%FT%TZ) $*" | tee -a $L/run.log; }

# 0. the scorer is the locked one, byte for byte
want=$(git rev-parse aias-4-0-scoring-locked:$S); have=$(git hash-object $S)
[ "$want" = "$have" ] || { log "scorer blob $have != aias-4-0-scoring-locked $want: STOP"; exit 4; }
git diff --quiet aias-4.0-prereg -- osf/aias_4_0/prereg osf/aias_4_0/anchor/git_anchor_aias_4_0.json \
  || { log "lock files differ from aias-4.0-prereg: STOP"; exit 4; }
# 1. inputs that must exist before any mode (the Preview's ref is optional: section 5.4 addendum if absent)
for r in v1.22-stage1-scored aias-3-0-data-locked v0.45-scored; do
  git rev-parse -q --verify "$r^{commit}" >/dev/null || { log "ref $r missing: STOP (nothing run)"; exit 5; }
done
git rev-parse -q --verify "aias-6-0-preview-data-locked^{commit}" >/dev/null \
  || log "aias-6-0-preview-data-locked missing: G4 rows join by dated addendum (section 5.4)"
# 2. read-only checks (no statistic): MQ_Lock on the real repo, CONFIG interface, GB word
$PY rehearsal/scripts/check_real_lock.py > $L/real_lock.log 2>&1 || { log "MQ_Lock failed: see real_lock.log"; exit 6; }
$PY rehearsal/scripts/check_real_inputs.py $L/real_inputs.json > $L/real_inputs.log 2>&1
grep -q "BLOCKING NOW: \[\]" $L/real_inputs.log || { log "inputs blocking: see real_inputs.log"; exit 6; }
$PY rehearsal/scripts/gate_note_aias4.py $L/gate > $L/gate.log 2>&1 || { log "gate read failed"; exit 6; }
grep -q '"GB": "PASS"' $L/gate.log || { log "GB is not PASS: not run; drafts in $L/gate"; exit 3; }
# 3. the three modes, each once (section 11.3); each refuses to overwrite its output
for m in calibration dissociation class; do
  log "--$m start"
  /usr/bin/time -p $PY $S --$m > $L/$m.log 2>&1; rc=$?
  log "--$m rc=$rc"; tail -3 $L/$m.log | tee -a $L/run.log
  [ $rc = 0 ] || exit $rc
done
log "done: commit osf/aias_4_0/outputs/ next, then tag aias-4-0-data-locked (pushing it is Pablo's gate)"

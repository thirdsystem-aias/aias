#!/bin/zsh
# v1.22 rehearsal, end to end, on SYNTHETIC files (both cases). Timed. Writes only under rehearsal/.
# Usage: zsh run_rehearsal_v1_22.sh [DRAWS] [GAP_B]      (defaults: the locked 10000 and 500)
set -e
DRAWS=${1:-10000}
GAPB=${2:-500}
H=${0:A:h}
P=$H:h
V045=/tmp/aias_v122_v045_f827d9d7eff6/osf/v45/scripts/score_v0_45.py   # v0.45 at tag v0.45-prereg-r1 (load_v045's cache)
cd $H
t() { date +%s }
log() { print -r -- "[$(date -u +%H:%M:%S)Z] $*" }
python3 -c "import sys; sys.path.insert(0, '$P/scripts'); import score_v1_22 as S; S.load_v045()"
for CASE in PASS FAIL; do
  D=$H/synthetic/$CASE; O=$H/out/$CASE
  rm -rf $D $O; mkdir -p $H/out
  T0=$(t); python3 make_synthetic_v1_22.py --case $CASE --out $D > /dev/null; T1=$(t)
  log "$CASE synthetic inputs: $((T1-T0)) s"
  (cd /tmp && python3 $V045 --synthetic $D/t4 $D/t5 > $D/v045_synthetic_score.log 2>&1); T2=$(t)
  log "$CASE v0.45 scoring (stand-in, default draws): $((T2-T1)) s"
  python3 $P/postlock/scripts/wave_brand_table_v1_22.py --raw $D/t5/t5_raw.jsonl --coded $D/t5/coded \
    --out $D/t5/_brand_table/t5_brand_table_SYNTHETIC.csv --v045-unit-table $D/t5/_score/v45_unit_table.csv \
    --v045-verdicts $D/t5/_score/v45_verdicts.json > /dev/null; T3=$(t)
  log "$CASE t5 brand table + v0.45 cross-check: $((T3-T2)) s"
  python3 $P/postlock/scripts/reaudit_pass3_v1_22.py --sdri $D/reaudit/v1_22_reaudit_records_pass3_SYNTHETIC.jsonl \
    --out $D/reaudit/v1_22_sdri_t5_SYNTHETIC.csv > /dev/null; T4=$(t)
  log "$CASE SDRI from pass-3 records: $((T4-T3)) s"
  python3 rehearse_v1_22.py --case-dir $D --out $O --draws $DRAWS --gap-b $GAPB \
    --sdri-t5 $D/reaudit/v1_22_sdri_t5_SYNTHETIC.csv > $O.stage1.log 2>&1; T5=$(t)
  log "$CASE Stage 1 + supplement (draws $DRAWS, gap-b $GAPB): $((T5-T4)) s"
  EXP=REFUSED; [[ $CASE == PASS ]] && EXP=PASS
  python3 check_aias4_interface_v1_22.py --out-dir $O --expect $EXP > /dev/null; T6=$(t)
  log "$CASE AIAS 4.0 interface check (expect $EXP): $((T6-T5)) s"
  log "$CASE total: $((T6-T0)) s; GB = $(python3 -c "import json; print(json.load(open('$O/rehearsal_summary.json'))['verdicts']['GB'])")"
done
log "rehearsal done"

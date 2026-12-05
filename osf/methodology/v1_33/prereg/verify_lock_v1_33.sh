#!/bin/zsh
# AIAS v1.33 lock check (lane C11, written at DRAFT r2). Checks every file in prereg/LOCK_MANIFEST_v1_33.sha256,
# that the locked text and DEVIATIONS carry the lock's fill-ins, and that the scorer's tests pass.
# Read-only apart from Python's __pycache__ and the tests' temporary files. Usage: zsh verify_lock_v1_33.sh
setopt pipefail
cd "${0:A:h}/../../../.." || exit 2
V=osf/methodology/v1_33
M=$V/prereg/LOCK_MANIFEST_v1_33.sha256
L=$V/prereg/PRE_REGISTRATION_v1_33.md
[[ -f $M && -f $L ]] || { echo "LOCK CHECK FAILED: manifest or locked text missing"; exit 1; }
shasum -a 256 -c --quiet $M || { echo "LOCK CHECK FAILED: a file differs from the manifest"; exit 1; }
echo "manifest: $(wc -l < $M | tr -d ' ') files match"
grep -qE 'PABLO_OK_LOCK|Q9_SETTING_AT_LOCK' $L $V/anchor/DEVIATIONS.md && { echo "LOCK CHECK FAILED: a fill-in is missing"; exit 1; }
n=$(grep -cE 'Q9 setting \(one word, set at the lock\): (DESCRIPTIVE|CELL)\.\*\*' $L)
[[ $n -eq 1 ]] || { echo "LOCK CHECK FAILED: Q9 setting line ($n)"; exit 1; }
grep -q "prereg/PRE_REGISTRATION_v1_33.md" $V/anchor/DEVIATIONS.md || { echo "LOCK CHECK FAILED: DEVIATIONS header"; exit 1; }
python3 -m unittest discover -s $V/scripts/tests -p 'test_*.py' 2>&1 | tail -3 || { echo "LOCK CHECK FAILED: tests"; exit 1; }
echo "LOCK CHECK PASSED"

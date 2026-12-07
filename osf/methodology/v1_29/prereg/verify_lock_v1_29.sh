#!/bin/zsh
# AIAS v1.29 lock check (lane C13). Checks every file in prereg/LOCK_MANIFEST_v1_29.sha256, that the locked text has no
# open placeholder and that DEVIATIONS names it, and that the kit's tests pass (every socket blocked, no key).
# Read-only apart from Python's __pycache__. Usage: zsh verify_lock_v1_29.sh
setopt pipefail
cd "${0:A:h}/../../../.." || exit 2
V=osf/methodology/v1_29
M=$V/prereg/LOCK_MANIFEST_v1_29.sha256
L=$V/prereg/PRE_REGISTRATION_v1_29.md
[[ -f $M && -f $L ]] || { echo "LOCK CHECK FAILED: manifest or locked text missing"; exit 1; }
shasum -a 256 -c --quiet $M || { echo "LOCK CHECK FAILED: a file differs from the manifest"; exit 1; }
echo "manifest: $(wc -l < $M | tr -d ' ') files match"
grep -q "DRAFT r3\*\*" $L && { echo "LOCK CHECK FAILED: locked text still says DRAFT r3 in its status"; exit 1; }
grep -q "prereg/PRE_REGISTRATION_v1_29.md" $V/anchor/DEVIATIONS.md || { echo "LOCK CHECK FAILED: DEVIATIONS doesn't name the locked text"; exit 1; }
grep -q "^## Entry 1" $V/anchor/DEVIATIONS.md || { echo "LOCK CHECK FAILED: Entry 1 missing"; exit 1; }
out=$(python3 -m unittest osf/methodology/v1_29/scripts/tests/test_v1_29.py 2>&1 | tail -4); echo "$out"
[[ "$out" == *"OK"* && "$out" != *FAILED* ]] || { echo "LOCK CHECK FAILED: tests"; exit 1; }
echo "LOCK CHECK PASSED"

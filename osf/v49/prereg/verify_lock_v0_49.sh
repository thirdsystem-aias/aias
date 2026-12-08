#!/bin/zsh
# AIAS v0.49 lock check (lane C17, written at the lock). Checks every file in prereg/LOCK_MANIFEST_v0_49.sha256, that the locked
# text and DEVIATIONS carry no unfilled placeholder, the window file, and that the tests pass (129).
# Read-only apart from Python's __pycache__ and the tests' temporary files. Usage: zsh verify_lock_v0_49.sh [--no-tests]
setopt pipefail
cd "${0:A:h}/../../.." || exit 2
V=osf/v49
M=$V/prereg/LOCK_MANIFEST_v0_49.sha256
L=$V/prereg/PRE_REGISTRATION_v0_49.md
[[ -f $M && -f $L ]] || { echo "LOCK CHECK FAILED: manifest or locked text missing"; exit 1; }
shasum -a 256 -c --quiet $M || { echo "LOCK CHECK FAILED: a file differs from the manifest"; exit 1; }
echo "manifest: $(wc -l < $M | tr -d ' ') files match"
grep -q 'FILL_' $L $V/anchor/DEVIATIONS.md && { echo "LOCK CHECK FAILED: a fill-in is missing"; exit 1; }
python3 - <<'EOF' || { echo "LOCK CHECK FAILED: window file"; exit 1; }
import json
w = json.load(open("osf/v49/prereg/frozen/pa_window_v0_49.json"))
assert w["months"] == ["2025-08","2025-09","2025-10","2025-11","2025-12","2026-01","2026-02","2026-03","2026-04","2026-05","2026-06","2026-07"], w["months"]
assert len(w["inputs_sha256"]["ontime"]) == 12 and len(w["inputs_sha256"]["sod_main"]) == 64
print("window file: 12 months, 12 file hashes and the SOD hash")
EOF
grep -q "prereg/PRE_REGISTRATION_v0_49.md\|anchor/DEVIATIONS.md" $V/anchor/DEVIATIONS.md || { echo "LOCK CHECK FAILED: DEVIATIONS Entry 1"; exit 1; }
[[ "$1" == "--no-tests" ]] && { echo "LOCK CHECK PASSED (tests skipped)"; exit 0; }
( cd $V/prereg && python3 -m unittest test_v49_rules test_v49_kit_r5 2>&1 | tail -3 ) || { echo "LOCK CHECK FAILED: tests"; exit 1; }
( cd $V/prereg/length_check && python3 -m unittest test_length_check_v0_49 2>&1 | tail -3 ) || { echo "LOCK CHECK FAILED: length-check tests"; exit 1; }
echo "LOCK CHECK PASSED"

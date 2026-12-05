#!/bin/zsh
# v1.28 lock check (lane C8, Sat 2026-12-05): (1) the lock manifest with shasum; (2) every git-blob pin of
# LOCK_PINS_v1_28.tsv, hashed from `git cat-file blob <ref>:<path>`. Reads only, writes nothing, no network.
# Usage (from anywhere inside the repository): zsh osf/methodology/v1_28/prereg/verify_lock_v1_28.sh
# (zsh: the loop variables avoid the names path and fpath, which zsh ties to PATH and FPATH.)
set -u
cd "$(git rev-parse --show-toplevel)" || exit 2
P=osf/methodology/v1_28/prereg
shasum -a 256 -c "$P/LOCK_MANIFEST_v1_28.sha256" | grep -v ': OK$'
m=${pipestatus[1]}
echo "manifest: $(grep -c . "$P/LOCK_MANIFEST_v1_28.sha256") files, shasum exit $m"
n=0; bad=0
while IFS=$'\t' read -r ref cmt pth sha src; do
  [[ -z "$ref" || "$ref" == \#* || "$ref" == ref ]] && continue
  n=$((n + 1))
  got=$(git cat-file blob "$ref:$pth" 2>/dev/null | shasum -a 256 | cut -d' ' -f1)
  [[ "$got" == "$sha" ]] || { echo "PIN FAILED: $ref:$pth"; bad=$((bad + 1)); }
done < "$P/LOCK_PINS_v1_28.tsv"
echo "pins: $n checked, $bad failed"
if [[ $m -eq 0 && $bad -eq 0 ]]; then echo "LOCK CHECK PASSED"; else echo "LOCK CHECK FAILED"; exit 1; fi

# osf_deposit.py

One command for every OSF deposit (project ec6wh). Standard library only; needs `OSF_TOKEN` for real uploads.

1. Plan first: `python3 osf_deposit.py LOCAL_DIR REMOTE_PATH --dry-run` (read-only; exit 0 = fine, 3 = differing files would block).
2. Deposit: `python3 osf_deposit.py LOCAL_DIR REMOTE_PATH` (uploads only missing files; skips files whose SHA-256 already matches).
3. Files that differ remotely stop the run (exit 3) unless you add `--allow-new-versions` (uploaded as a new OSF version).
4. Outputs: `<LOCAL_DIR>.SHA256SUMS` and `<LOCAL_DIR>.osf_receipt.json` next to the staging folder (override with `--sums`, `--receipt`; a dry run writes a receipt only if `--receipt` is given).
5. Exit 0 only if every local file verifies by SHA-256 after a re-list; 1 upload/verify failure, 2 usage/listing error, 3 blocked, 4 another osf_deposit/osf_upload is running (lock: `.lock` in this folder, stale locks are taken over).

Behaviour: 4 attempts per file (waits 5, 15, 45 s) on 5xx, 429, timeouts, connection errors; after a failed attempt it re-lists to see if the file was in fact stored. Gives up on the remaining files after 3 consecutive failed files. `.DS_Store` is skipped; everything else, hidden files included, is deposited.

## What it never does
- Delete anything on OSF (remote-only files are reported as "other").
- Overwrite silently: no new version without `--allow-new-versions`; a name that appeared after planning is refused, not overwritten.
- Write to OSF in `--dry-run`, or when nothing is planned (not even folders).

Tests: `python3 -m unittest -v test_osf_deposit` (fake WaterButler on 127.0.0.1, no network).

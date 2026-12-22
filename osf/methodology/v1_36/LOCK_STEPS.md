# v1.36: lock and run

Commands run from the repository root, with the program's Python. `S` stands for `osf/methodology/v1_36/scripts`. No step calls a model or costs anything.

| # | Step | Command | Pass |
|---|---|---|---|
| 1 | Tests, manifest, published figures | `S/tests/test_v1_36.py`; `S/lock_manifest_v1_36.py --check`; `S/audit_v1_36.py --gate` | 13 pass; "manifest up to date"; 48, 42, 46, 3, 45, 0.968, 0.827 |
| 2 | Annotated tag `v1.36-prereg-r2` on the lock commit; push the branch `v1.36` and the tag | git | `git ls-remote` shows the tag and its commit |
| 3 | Anchor file; commit and push it | `S/lock_manifest_v1_36.py --anchor` | It names the commit and the tag object |
| 4 | Deposit `prereg/`, `scripts/`, `DEVIATIONS.md` and this file at OSF `ec6wh`, folder `v1_36`; then `anchor/`, last | the program's uploader | `S/osf_verify_v1_36.py` prints PASS for each folder |
| 5 | Run once | `S/audit_v1_36.py --run` | `data/` holds five files; the result is MET, BETWEEN or NOT MET |
| 6 | Commit the results; copy `data/paper_text_v1_36.md` into the measurement paper as §2.6 says | | |

**After step 2 nothing in `prereg/` or `scripts/` may change.** The script compares them with the tag and refuses if they differ. **If the run stops midway**, write a DEVIATIONS entry with the cause before clearing `data/` and running again.

# v0.47 (t6 wave): lock steps

The order follows study v0.64 §10 (lock order) and v0.45's lessons (launch from a script file, keep the Mac awake). Each step names the command and what it must show before the next step starts. Nothing here calls a model except step 0 (the one paid check) and the collection itself.

**The lock needs the pre-registrant's explicit go with no open item.** No clock locks the text. The text is locked only after the [VERIFY AT LOCK] items of step 0 are settled and the pre-registrant says go.

## Step 0. Before the lock: the items marked [VERIFY AT LOCK]

1. Financial-interests sentence of §8: confirm the v0.64 §9 sentence, or declare the Third System company instead if it exists by then.
2. Vendor pages (§4.3, §4.5): re-read the model, pricing and deprecation pages of the three vendors; record any change as an entry in `anchor/DEVIATIONS.md` before the lock. Run `scripts/vendor_terms_v0_47.py` for the terms pages and write the clause list by hand.
3. GPT-6.3 Astra interface ping (paid, at most $2.10, run once): `python3 osf/t6_draft/scripts/gpt63_interface_ping_v0_47.py --dry-run`, then `--run` with `OPENAI_API_KEY` set. It writes `osf/t6_draft/v47_tree/prereg/gpt63_interface_ping_v0_47.json` (the scaffold copies it) and refuses to overwrite it. A failed ping drops GPT-6.3 Astra from block 4x before the lock; record that in §4.3.
4. SDK versions of the Mac that will collect (`pip list`, the three SDKs) go into §4.4. At the draft they were anthropic 0.102.0, openai 2.37.0, google-genai 2.3.0.
5. Study v1.34, v1.22 Stage 2, v0.49, Arm A, AIAS 5.0 and the AIAS 4.0 calibration pre-registration: re-read each dependents row of §1.3 against the current repository and correct the row.
6. §9.1: the t₅ facts are read from the locked t₅ outputs; the G4 check against `v45_unit_table.csv` runs offline.

## Steps

1. Scaffold: on branch `v0.47` made from the pre-registration branch, `python3 osf/t6_draft/scripts/scaffold_v0_47.py --dry-run`, then without the flag. It builds `osf/v47/`. Run `python3 osf/v47/scripts/tests/run_all_v0_47.py` (all pass) and `python3 osf/v47/scripts/acquire_v0_47.py --dry-run` (save to `prereg/dry_run_v0_47.txt`).
2. Voice and upload scans: the voice check on the text and the CHANGES files shows 0 HARD; `python3 osf/v47/scripts/lock_manifest_v0_47.py --check-upload osf/v47/prereg` is clean (and on `anchor/` once it exists).
3. Manifest: `python3 osf/v47/scripts/lock_manifest_v0_47.py` writes `prereg/LOCK_MANIFEST_v0_47.sha256`; `--check` shows every file OK.
4. Commit, tag and push: commit on `v0.47`, tag `v0.47-prereg-r4`, push the branch and the tag. `git ls-remote origin refs/tags/v0.47-prereg-r4*` shows the tag object and the peeled commit.
5. Anchor: `python3 osf/v47/lock/write_anchor_v0_47.py --dry-run`, then without the flag. It refuses unless the tag is on origin, every locked file matches at the tag and the coder blob is the pin.
6. Deposit: with `OSF_TOKEN` set, `python3 scripts/osf_upload.py osf/v47/prereg v47/prereg` and the same for `osf/v47/anchor` (`v47/anchor`), after `--check-upload` is clean. Only the locking text and the CHANGES files go to OSF from the draft revisions; r0 to r2 and the r1 cost files stay out. Before 2027-02-12 the route is OSF project `ec6wh`; deposits after collection are made by 2027-02-18; if the project is read-only from 2027-02-19, the route is Zenodo.
7. Verify: `python3 osf/v47/lock/osf_verify_v0_47.py osf/v47/prereg v47/prereg --ignore scripts/` and the same for `anchor` show PASS (SHA-256 on both sides).
8. Judge: the J1 record of v0.45 stays the judge's parity record. No new parity run.
9. Keys: load the three keys into the shell for the collecting process without printing them; the script reads them from the environment and the key-hygiene report at the end of the run lists only whether a key string appears in any written file.
10. Availability, on 2027-02-11: read the vendor pages, then `python3 osf/v47/lock/write_availability_v0_47.py --v1-34-tag <tag> --model claude-fable-5-2=yes ...` for all six models. It records whether study v1.34's tag is on origin and never blocks the start (record only).
11. First call, from 2027-02-12 06:00 UTC: write a small launcher script file and run it under `caffeinate -w` so the Mac stays awake until the process ends; the launcher runs `python3 osf/v47/scripts/acquire_v0_47.py --collect` (v0.45 Entry 3). The window ends 2027-02-15 05:59:59 UTC at the latest.
12. Watch: `python3 osf/v47/lock/status_v0_47.py` shows processes, spend, per-block lines, open batches, guard triggers and the served-ID check. Pauses are answered as §4.5 declares: `--approve-past-80` at the $80 pause inside blocks 5 to 7 or inside block 4x; at the projection pause after block 5, stop search-on and do not start a partial run 2.
13. After collection: tag `v0.47-acquisition-locked`; code with `python3 osf/v47/scripts/code_t6_v0_47.py --code osf/v47/data/t6_raw.jsonl osf/v47/data/coded --judge claude-sonnet-5-5`; score once with `score_v0_47.py --run` (it names the inputs and their SHA-256); tags `v0.47-scored` and `v0.47-scoring-locked`; run S-Q (`sensitivity/quotes_v0_47.py`); write the completion record for v0.49's `--t6-record`.

# v0.47 (t6 wave): lock steps (r5 draft)

The order follows study v0.64 §10 (lock order) and v0.45's lessons (launch from a script file, keep the Mac awake). Each step names the command and what it must show before the next step starts. Nothing here calls a model except the collection itself. The one paid check, the GPT-6.3 Astra interface ping, ran on 2026-12-12 and its record is final.

**The lock needs the pre-registrant's explicit go with no open item.** No clock locks the text. The text is locked only after the items of step 0 are settled and the pre-registrant says go.

## Step 0. Before the lock

1. Financial-interests sentence of §8: confirm the v0.64 §9 sentence, or declare the Third System company instead if it exists by then.
2. Vendor pages (§4.3, §4.5): re-read the model, pricing and deprecation pages of the three vendors; record any change as an entry in `anchor/DEVIATIONS.md` before the lock. Run `scripts/vendor_terms_v0_47.py` for the terms pages and write the clause list by hand. The manifest (step 4) refuses until `prereg/vendor_terms_v0_47.txt` exists.
3. GPT-6.3 Astra interface ping: done on 2026-12-12 at 23:31 UTC. The record `gpt63_interface_ping_v0_47.json` (SHA-256 `944d81263c96653550c303da605f9c15c825cbd54224fb0c6390976a76c31d61`) lists `gpt-6.3-astra`, shows three S0 pings served as requested, finish completed, no trace, total cost $0.000984. It is written once and is not re-run.
4. SDK versions of the Mac that will collect (`pip list`, the three SDKs) go into §4.4. At the draft they were anthropic 0.102.0, openai 2.37.0, google-genai 2.3.0.
5. Study v1.34, v1.22 Stage 2, v0.49, Arm A, AIAS 5.0 and the AIAS 4.0 calibration pre-registration: re-read each dependents row of §1.1 against the current repository and correct the row.
6. §9.1: the t₅ facts are read from the locked t₅ outputs; the G4 check against `v45_unit_table.csv` runs offline.

## Steps

1. Models and scaffold, in this order.
   a. Models re-verified: after reading the vendors' model and pricing pages, run `python3 osf/t6_draft/lock/set_models_reverified_v0_47.py --date YYYY-MM-DD --pages "PAGES READ"`. It sets `MODELS_REVERIFIED` to True, writes the date into `MODELS_VERIFIED_ON` and a DONE line into `MODELS_TODO`, and regenerates `acquire_v0_47.py` and `budget_v0_47.py` through `_fork_v0_47.py`. Any ID or price that changed is edited in the fork parts first and recorded in `anchor/DEVIATIONS.md`. `--collect` refuses while `MODELS_REVERIFIED` is False.
   b. Scaffold: on branch `v0.47` made from the pre-registration branch, `python3 osf/t6_draft/scripts/scaffold_v0_47.py --dry-run`, then without the flag. It builds `osf/v47/`.
   c. Re-run the tests with `python3 osf/v47/scripts/tests/run_all_v0_47.py` (all pass) and `python3 osf/v47/scripts/acquire_v0_47.py --dry-run` (save to `prereg/dry_run_v0_47.txt`; it shows the DONE line and the call count against 966).
2. Voice and upload scans: the voice check on the text and the CHANGES files shows 0 HARD. Then `python3 osf/v47/scripts/lock_manifest_v0_47.py --check-upload DIR` is clean for each of `osf/v47/prereg`, `osf/v47/scripts`, `osf/v47/lock`, `osf/v47/sensitivity` and, once it exists, `osf/v47/anchor`.
3. Judge: the J1 record of v0.45 stays the judge's parity record. No new parity run. The scorer (step 14) takes it by `--j1` and refuses a record whose `verdict.pass` is not true.
4. Manifest: `python3 osf/v47/scripts/lock_manifest_v0_47.py` writes `prereg/LOCK_MANIFEST_v0_47.sha256`; `--check` shows every file OK. The manifest covers `prereg/LOCK_STEPS.md`, the vendor-terms record and the ping record, and refuses without the last two.
5. Commit, tag and push: commit on `v0.47`, tag `v0.47-prereg-r5`, push the branch and the tag. `git ls-remote origin refs/tags/v0.47-prereg-r5*` shows the tag object and the peeled commit.
6. Anchor: `python3 osf/v47/lock/write_anchor_v0_47.py --dry-run`, then without the flag. It refuses unless the tag is on origin, every locked file matches at the tag and the coder blob is the pin.
7. Deposit, with `OSF_TOKEN` set, each upload after its `--check-upload` is clean:
   - `python3 scripts/osf_upload.py osf/v47/prereg v47/prereg`
   - `python3 scripts/osf_upload.py osf/v47/scripts v47/prereg/scripts`
   - `python3 scripts/osf_upload.py osf/v47/lock v47/prereg/lock`
   - `python3 scripts/osf_upload.py osf/v47/sensitivity v47/prereg/sensitivity`
   - `python3 scripts/osf_upload.py osf/v47/anchor v47/anchor`

   `prereg/LOCK_STEPS.md` goes up with the first upload. The code that locks is part of the deposit; old drafts and the r1 cost files stay out. Before 2027-02-12 the route is OSF project `ec6wh`; deposits after collection are made by 2027-02-18; if the project is read-only from 2027-02-19, the route is Zenodo.
8. Verify, each with `python3 osf/v47/lock/osf_verify_v0_47.py`:
   - `osf/v47/prereg v47/prereg --ignore scripts/ --ignore lock/ --ignore sensitivity/`
   - `osf/v47/scripts v47/prereg/scripts`
   - `osf/v47/lock v47/prereg/lock`
   - `osf/v47/sensitivity v47/prereg/sensitivity`
   - `osf/v47/anchor v47/anchor`

   Every one shows PASS (SHA-256 on both sides).
9. Keys: load the three keys into the shell for the collecting process without printing them; the script reads them from the environment and the key-hygiene report at the end of the run lists only whether a key string appears in any written file. A key string in a record is logged with its call ID and cost before the process exits.
10. Availability, on 2027-02-11: read the vendor pages, then run `python3 osf/v47/lock/write_availability_v0_47.py --v1-34-tag TAG --model ID=yes --page ID=URL --quote ID=TEXT ...` for all six models, with `TAG` the tag string of study v1.34's pre-registration as it stands in that study's repository on that day. It records whether the tag is on origin and never blocks the start (record only).
11. Before the first call and at the start of collection:
    a. Record the $80 approval once: `python3 osf/v47/lock/record_approval_v0_47.py` (decision P4). It writes the approval with the decision D7 note through the ledger, refuses once any raw line exists or when the approval is already there, and never records the projection approval. The $100 stop does not change.
    b. First call, from 2027-02-12 06:00 UTC: write a small launcher script file and run it under `caffeinate -w` so the Mac stays awake until the process ends; the launcher runs `python3 osf/v47/scripts/acquire_v0_47.py --collect` (v0.45 Entry 3). The window ends 2027-02-15 05:59:59 UTC at the latest.
12. Watch: `python3 osf/v47/lock/status_v0_47.py` shows processes, spend, per-block lines, open batches, guard triggers and the served-ID check. Pauses are answered as §4.5 declares. The $80 pause is answered by the approval recorded in step 11a (`--approve-past-80` stays available if that record is missing). The projection pause after block 5 ends the run when the pre-registrant gives no approval: the run ends after block 5, and blocks 6, 7 and 4x are never collected, per decision P1 (confirmed 2026-12-12 at 6:40 pm US Central). That happens when block 5 costs more than about $26.20, which is 41% over its central $18.56. A guard trip stops only that model for the rest of the wave and the other models go on (decision P2): the log names the stopped model, and the run ends with the list of stopped models and exit code 7 when it is otherwise complete. Calling `--collect` again skips every model with an uncleared trigger file and lists it. A model restarts only with `python3 osf/v47/scripts/acquire_v0_47.py --clear-guard MODEL --guard-note NOTE` naming that model and giving a written note. A call stays final after two served-ID failures and after an S0 answer with a search trace; neither is sent again, also not after `--clear-guard`.
13. After collection, in this order:
    a. Tag `v0.47-acquisition-locked`, push the tag.
    b. Right after the push, `python3 osf/v47/lock/write_completion_v0_47.py`. It reads the raw file and the ledger, writes `osf/v47/data/t6_completion_v0_47.json` once and refuses to overwrite it. Study v0.49's `--t6-record` reads it.
    c. Code with `python3 osf/v47/scripts/code_t6_v0_47.py --code osf/v47/data/t6_raw.jsonl osf/v47/data/coded --judge claude-sonnet-5-5`.
14. Score once: `python3 osf/v47/scripts/score_v0_47.py --run --t4-dir T4_DIR --t6-dir osf/v47/data --t4-brand-table T4_BRAND_TABLE --availability osf/v47/data/t6_availability_v0_47.json --j1 J1_RECORD --t5-dir T5_DIR --t5-unit-table osf/v45/v45_unit_table.csv --t5-verdicts osf/v45/v45_verdicts.json`. `T4_DIR` and `T5_DIR` hold `t4_raw.jsonl` or `t5_raw.jsonl` and their `coded/` folder; `J1_RECORD` is `judge_parity_J1_v0_45.json`. All eight options are required; the scorer refuses without any one of them and refuses a J1 record that did not pass. It names the inputs and their SHA-256 in its output. Grounding is written as PENDING in this run (§2.7). Then tags `v0.47-scored` and `v0.47-scoring-locked`; run S-Q (`sensitivity/quotes_v0_47.py`).
15. Grounding carry (decision P3): after study v1.22 Stage 2 has run on t6's scored outputs, `python3 osf/v47/lock/carry_grounding_v0_47.py --stage2-file PATH` writes `osf/v47/data/v47_grounding_carried.json` once. It refuses unless the commit tagged `v1.22-stage2-scored` is on origin (`git ls-remote`) and the file given, named `v122_stage2.json`, equals `outputs/stage2/v122_stage2.json` at that commit. It stores the SHA-256, the commit and the reduced-panel label.

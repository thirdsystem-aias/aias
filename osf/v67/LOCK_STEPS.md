# From the lock to the result

Commands run from the repository root of the lock branch. `PY` is the project's Python. The public deposit goes to `v67/`.

## Before the lock

1. The author's approval of the plan on record. Study number: v0.67.
2. **Start a clean branch for the push.** The first draft commits hold the sales figures of both sources, which must not be published. From `origin/main`: create the lock branch, copy in the final `osf/v67/` folder, delete `prereg/LOCK_MANIFEST_DRAFT.sha256`, and commit once. Do not push `brand-size-prereg`. Check before the push: `git log --oneline origin/main..HEAD` shows one commit. Push only the lock branch and the tag by name. Never use `--all`, `--mirror` or `--tags`.
3. Set the status line of the registration to "locked", then run both test files and `PY osf/v67/scripts/make_manifest.py --final`.
4. Add the locked registration and the manifest to the same commit (amend it, so that one commit remains), tag it `v0.67-prereg-r1` (annotated), push the branch and the tag by name.
5. Deposit the files named in the manifest, the manifest and `DEVIATIONS.md` as of the lock. Check their hashes on the server. Write `osf/v67/anchor/osf_anchor.json` with the tag, the commit and the time.

## Lock day, after the deposit (about 2 hours 45 minutes)

Load the SerpApi key into the shell as SERPAPI_KEY without printing it.

6. `PY osf/v67/scripts/acquire_search.py account` reads the allowance and names the design (free call). Add `--no-snapshot-reserve` only if the plan renews by January 1. Record the output and the design in `DEVIATIONS.md` before going on.
7. `... acquire_search.py terms --archived-terms <v0.43 folder>/registries/terms_v0_43.json` (78 requests, up to 18 more). Commit the term file. Remove a topic only by the rule of section 4: `... acquire_search.py remove --unit <id> --reason "<text>"`.
8. `... acquire_search.py size` (25)
9. `... acquire_search.py pull --n 1` (25)

If a step reports a failure or a missing bundle, run the same command once more, then go on. Every step reads the allowance first and stops if it does not cover the step and the 28 kept for the snapshot. If that happens after the start, drop the last pull.

## Next two days

10. `... pull --n 2`, at least 24 hours after step 9 ended (25, about 30 minutes)
11. `... pull --n 3`, at least 24 hours after step 10 ended (25, about 30 minutes)
12. `... table --pulls 3`
13. `PY osf/v67/scripts/score_brand_size.py --cars-wave4 <v0.42>/osf/v42/data/t4_raw.jsonl --cars-wave5 <v0.45>/osf/v45/data/t5_raw.jsonl --chains <v0.44>/osf/v44/data/v44_raw.jsonl --search osf/v67/data/search_interest.csv` (once)

A lock on December 23 gives the result on December 25 or 26. A lock on December 24 gives it on December 26 or 27. With one pull, the result can come on the lock day. The writing and its review come after that.

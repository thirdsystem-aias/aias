# RB-03 · The January move: OSF Registries + Zenodo

**What.** From 2027-01-01 every new pre-registration (t6 first) goes to **OSF Registries** (own DOI and timestamp); data, code, papers and reports go to **Zenodo**, linked both ways. From Fri 2027-02-19 ec6wh is read-only, so everything after that (arm A pull 3, v0.43 Stage 2, corrections of ec6wh studies) goes to Zenodo too. Rule: CLAUDE.md "Deposit convention from January 2027". Scripts: branch `january-move` (0d47d5a), `scripts/january_move/`; their own runbook: `RUNBOOK_january_move.md` there; per-study routes: `study_map_2027.csv` there.

**When.** Per study. First real use: the t6 lock (before Fri 2027-02-12; see RB-05). Then each output as it becomes final.

**Prerequisites.** Worktree `~/aias/_worktrees/january-move` (exists). `OSF_TOKEN` (env, `osf.full_write`). `ZENODO_TOKEN` (keychain item `ZENODO_TOKEN`, loaded by `~/.zshrc`; token "Third System runner"). One JSON manifest per study (copy `scripts/january_move/examples/test_manifest.json` to `osf/<study>/january_move_manifest.json` and fill title, abstract, keywords, version, files). Pablo's go for each public step.

**The one command** (one action at a time; each `--go` asks for GO)
```
cd ~/aias/_worktrees/continuity-runbooks
B=runbooks/bin/january_move.sh
$B plan     --manifest M --dry-run                       # always first: prints every request, sends nothing
$B register --manifest M --attach PRE_REGISTRATION.pdf --go   # private draft (deletable)
$B submit   --id DRAFT_ID --go                           # PUBLIC registration + DOI: irreversible
$B zenodo   --manifest M --go                            # Zenodo draft, DOI reserved (put it in the paper)
$B publish  --id DEPOSITION_ID --go                      # PUBLIC record: irreversible, files frozen
$B link     --registration GUID --doi 10.5281/zenodo.N --type data --go
```

**Expected cost: $0.** OSF Registries and Zenodo charge nothing; the Nov 30 end-to-end test drafts recorded no charge (`scripts/january_move/receipts_2026-11-30/`, branch `january-move`). Zenodo's per-record size limit applies (large raw files: split by type).

**Checks.** The wrapper runs the 18 offline tests, then both scripts' `plan`. The scripts check title, summary, foreknowledge, attached file SHA-256 and licence (OSF) and md5 per file and re-read metadata (Zenodo). `submit` and `publish` refuse without their second key (`--confirm-public` / `--confirm-publish` = the same ID), which the wrapper supplies only after your GO.

**When a check fails**
- **F1 · Tests or plan fail.** Do not go on; the scripts or the manifest changed. Fix the manifest (JSON syntax, file paths relative to the manifest). Script problems need a Claude/developer run.
- **F2 · OSF 400 on the draft.** Usually a schema field; read the receipt in `~/aias/logs/continuity/`. Delete the draft (`osf_registration.py delete-draft --id ID --execute`) and retry after fixing the manifest.
- **F3 · Token refused (401/403).** OSF: make a new personal token with `osf.full_write`, update `~/.zshrc`. Zenodo: new token with `deposit:write` + `deposit:actions`, update the keychain item `ZENODO_TOKEN`. Never paste a token into a file in the repo or into chat.
- **F4 · Wrong file published.** A published Zenodo record cannot change: publish a new version with the right file and a note; OSF registrations can only be withdrawn (keeps a tombstone). Prevention: always `plan` first and read it.
- **F5 · Leftover private draft nodes.** Known: OSF refuses to delete a draft's node (403); they stay empty and private. Ignore.

**Outputs.** Receipts in `~/aias/logs/continuity/jm_*.json`. Record each registration GUID/DOI and Zenodo DOI in the study's LOCK_MANIFEST and on the website study page (link the registration and the Zenodo DOI where it linked ec6wh).

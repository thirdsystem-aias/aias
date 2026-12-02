# v1.11 Sentiment Paper B (human labels) — lock steps (for the coordinator)

Prepared 2026-11-11 by the runner (Paper B lane). Run only after Pablo says **"guide final"**, and before the first invitation (Fri 2026-11-13). Everything runs in the worktree `/Users/pablou/aias/_worktrees/v1.11-paperB` (branch `v1.11-paperB`, from `v1.11` @ `95c3fa1`). Never checkout, switch or commit in `/Users/pablou/aias` itself (branch `v0.40`); never move `v1.11`. Each shell call is `zsh -ic '...'` (≤ 55 s). Add the session's attribution lines to every commit message. `H=osf/methodology/v1_11/paperB/lock/paperB_lock_v1_11.py`.

## 0. Preconditions (stop if any fails)

1. Tag free, locally and on origin:
   ```
   cd /Users/pablou/aias/_worktrees/v1.11-paperB && git tag -l "v1.11-paperB*"; git ls-remote --tags origin | grep -c "v1.11-paperB"
   ```
   Expect no line, then `0`.
2. Worktree clean, on the branch: `git branch --show-current && git status --short` → `v1.11-paperB`, nothing listed.
3. **The guide has not changed since it was read (2026-11-11, version `1794364205-6bca`).** Re-read https://claude.ai/artifact/4sCt6DcfA4RD6h4TdvUdZZ (Artifact tool, read action, paths `project/Main.dc.html`, `project/Rules.dc.html`; never a web fetch). The SHA-256 the read reports must be `fc577e17…4c1744` (page 1) and `5179a1d1…2ffb` (page 2). If either differs, Pablo edited the guide after this branch was written: save both files byte for byte over `osf/methodology/v1_11/paperB/guide/source/`, then run `python3 $H --guide-md --diff-guide --sync` (the diff must report 0 differences) and update the two SHA-256 in the pre-registration §5 and in `test_paperB_lock_v1_11.py`.
4. **The statement agrees with the guide.** As read on 2026-11-11 (exercise doc, revision 8) the statement still says about 50 answers, about an hour, by January 22 and until February 1; guide page 1 says about 55, about 45 minutes, Dec 4 and December 18. Pablo revises the statement in the exercise doc (https://claude.ai/artifact/QHkHLwkqZHAaHs7pTrFTH2). Then read the doc (Claude Docs connector), write its seven paragraphs word for word, bold as `**…**`, over `osf/methodology/v1_11/paperB/statement/statement_exercise_doc.md`, update `doc_revision` and `read` in `statement_source.json`, and run `python3 $H --sync`.

## 1. Readiness check and tests (no writes outside the worktree's tracked files; temporary files in /tmp)

```
cd /Users/pablou/aias/_worktrees/v1.11-paperB && PYTHONDONTWRITEBYTECODE=1 python3 $H --check
cd /Users/pablou/aias/_worktrees/v1.11-paperB && TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 python3 -m unittest osf/methodology/v1_11/paperB/lock/test_paperB_lock_v1_11.py 2>&1 | tail -3
```
Expect `12 of 12 checks pass` and `Ran 22 tests`, `OK`. On 2026-11-11 the check gave 11 of 12: only "statement agrees with guide page 1" failed (precondition 4). `--check` rebuilds the N = 19 variant-b packets in /tmp and compares them byte for byte with `packets/packet_design_N19_b.json`.

## 2. Content lock

```
cd /Users/pablou/aias/_worktrees/v1.11-paperB && PYTHONDONTWRITEBYTECODE=1 python3 $H --lock-manifest && PYTHONDONTWRITEBYTECODE=1 python3 $H --verify-lock && wc -l < osf/methodology/v1_11/paperB/prereg/LOCK_MANIFEST_v1_11_paperB.sha256
```
Expect `lock manifest OK` and `20`. Then change the pre-registration's status line from "r1, lock-ready, not locked (2026-11-11)" to "r1, locked (<date>)" **before** `--lock-manifest` if you want the locked text to say so (re-run step 2 after any edit). Commit:
```
cd /Users/pablou/aias/_worktrees/v1.11-paperB && git add osf/methodology/v1_11 && git commit -m "v1.11 Paper B prereg r1 content lock (guide final; statement <rev>)"
```

## 3. Tag (annotated, at the content-lock commit)

```
cd /Users/pablou/aias/_worktrees/v1.11-paperB && git tag -a v1.11-paperB-prereg-r1 -m "AIAS v1.11 Sentiment Paper B (human labels, SVA MPS Branding Class of 2027), pre-registration r1. Locked before the first invitation; no label collected, no judge call made." && git rev-parse v1.11-paperB-prereg-r1 "v1.11-paperB-prereg-r1^{commit}" HEAD
```
The second and third lines must be equal.

## 4. Push branch and tag

```
cd /Users/pablou/aias/_worktrees/v1.11-paperB && git push origin v1.11-paperB && git push origin refs/tags/v1.11-paperB-prereg-r1 && git ls-remote --tags origin v1.11-paperB-prereg-r1
```
Expect the tag object and `…^{}` = the content-lock commit.

## 5. OSF deposit (project ec6wh, osfstorage; new folder `methodology/v1_11/paperB/`)

Deposit the pre-registration and what it pins, not the student-facing packets (packets are rebuilt with the real N after Nov 20; the item key is deposited after scoring, §9) and not the 566-unit sample's text twice (it is already in v1.11's record; deposit it only if `methodology/v1_11/paperB/` on OSF lacks it).
```
cd /Users/pablou/aias/_worktrees/v1.11-paperB && for d in prereg guide statement forms packets lock; do python3 scripts/osf_upload.py osf/methodology/v1_11/paperB/$d methodology/v1_11/paperB/$d --dry-run; done
cd /Users/pablou/aias/_worktrees/v1.11-paperB && for d in prereg guide statement forms packets lock; do python3 scripts/osf_upload.py osf/methodology/v1_11/paperB/$d methodology/v1_11/paperB/$d; done
cd /Users/pablou/aias/_worktrees/v1.11-paperB && python3 scripts/osf_upload.py osf/methodology/v1_11/anchor methodology/v1_11/paperB/anchor --dry-run
```
`osf_upload.py` uploads folders: put `LOCK_STEPS.md` and `human_sample_v1_11_paperB_r1.csv` in a staging folder (`mkdir -p /tmp/pb_top && cp osf/methodology/v1_11/paperB/LOCK_STEPS.md osf/methodology/v1_11/paperB/human_sample_v1_11_paperB_r1.csv /tmp/pb_top/`) and upload it to `methodology/v1_11/paperB`. Upload `anchor/DEVIATIONS.md` (Entries 0–2) the same way to `methodology/v1_11/paperB/anchor` (v1.11's own `methodology/v1_11/anchor` keeps its deposited version).

## 6. Anchor (right after the push and the deposit)

```
cd /Users/pablou/aias/_worktrees/v1.11-paperB && PYTHONDONTWRITEBYTECODE=1 python3 $H --write-anchor --osf-note "https://osf.io/ec6wh/ (osfstorage: methodology/v1_11/paperB/ prereg, guide, statement, forms, packets, lock, anchor) deposited <UTC time>"
```
Writes `osf/methodology/v1_11/anchor/git_anchor_v1_11_paperB.json`. It refuses unless the manifest verifies, the tag is on origin and HEAD is the tagged commit. Commit and push it (the tag does not move), then deposit it to `methodology/v1_11/paperB/anchor`:
```
cd /Users/pablou/aias/_worktrees/v1.11-paperB && git add osf/methodology/v1_11/anchor/git_anchor_v1_11_paperB.json && git commit -m "v1.11 Paper B: git anchor (tag v1.11-paperB-prereg-r1; OSF deposited)" && git push origin v1.11-paperB
```

## 7. Verify the deposit by SHA-256 (read-only)

With v1.12's verifier, as in v1.14's lock steps:
```
git -C /Users/pablou/aias/_worktrees/v1.12 show 5fd87f6:osf/methodology/v1_12/lock/osf_verify_v1_12.py > /tmp/osf_verify.py && cd /Users/pablou/aias/_worktrees/v1.11-paperB && for d in prereg guide statement forms packets lock; do PYTHONDONTWRITEBYTECODE=1 python3 /tmp/osf_verify.py osf/methodology/v1_11/paperB/$d methodology/v1_11/paperB/$d; done
```
Expect PASS for each folder. On a mismatch: re-upload that folder and verify again; never edit a locked file to make it match.

## 8. After the lock (not part of it)

- Invitations go out with the statement exactly as locked; the sign-up form is built by `buildSignupForm()` from the locked `Code.gs`.
- After sign-up closes (Fri 11-20): `python3 osf/methodology/v1_11/paperB/packets/make_packets_v1_11_paperB.py --n <N> --variant b --out <dir>` (seed 111023), then `forms/mock_run.sh <dir>` before Pablo imports `packets/packets_all.csv`. A different N changes the packets, not the rule; record N and the new `packet_design.json` hashes.
- Merge note: this branch appends DEVIATIONS Entry 2 to `osf/methodology/v1_11/anchor/DEVIATIONS.md`; `v1.11` itself is not moved.

---

# r2 — pre-registration amendment (for the coordinator, after Pablo's 24-hour window)

Prepared 2026-11-21 by the runner (Paper B lane). Run before the personal forms go out (Mon 2026-11-23), in the same worktree, with the same rules (`zsh -ic '...'`, ≤ 55 s per call, attribution lines on every commit, never touch `/Users/pablou/aias`). r1 (tag `v1.11-paperB-prereg-r1`, its manifest `prereg/LOCK_MANIFEST_v1_11_paperB.sha256` and anchor `../anchor/git_anchor_v1_11_paperB.json`) is not moved or rewritten. `H=osf/methodology/v1_11/paperB/lock/paperB_lock_v1_11.py` (now r2: `TAG = v1.11-paperB-prereg-r2`; needs `pdftotext`, `/opt/homebrew/bin/pdftotext` on the Mac).

## r2.0 Preconditions (stop if any fails)

1. Tag free: `git tag -l v1.11-paperB-prereg-r2; git ls-remote --tags origin | grep -c "v1.11-paperB-prereg-r2"` → no line, then `0`.
2. Worktree clean, on `v1.11-paperB`.
3. **Guide unchanged:** Drive file `15In6pw41jxpsro1rfRse3BOIy-ar8KmN` still 200,234 bytes with SHA-256 `709d57ba9357f061328b1f250ec4eb8a5dfaffa69e410290bb9c03693d4eb23d` (download and `shasum -a 256`). If it differs, Pablo changed the guide: stop and ask.
4. **Part 2 wording:** if wording other than guide page 3's arrived before the lock, stop: the guide, `Code.gs` and the pre-registration change together.
5. **Sign-up count N** (the one open item on 2026-11-21): Pablo gives N (codes R01…RN only). Then:
   ```
   cd /Users/pablou/aias/_worktrees/v1.11-paperB && PYTHONDONTWRITEBYTECODE=1 python3 osf/methodology/v1_11/paperB/packets/make_packets_v1_11_paperB.py --n <N> --variant b --out /tmp/paperB_packets_N<N> && osf/methodology/v1_11/paperB/forms/mock_run.sh /tmp/paperB_packets_N<N> | grep -E "forms built|map rows|label rows|identity rows|P2CHECK" | cut -c1-200
   ```
   Record N, the item split (`items_per_student`) and the `outputs_sha256` of `packet_design.json` in DEVIATIONS Entry 3 ("Packets" paragraph) before `--lock-manifest`. Hand `packets/packets_all.csv` to Pablo; `key_PRIVATE/` never leaves the Mac.
6. Optional, Pablo's call: set the live sign-up form's confirmation message to the suggested text in `forms/signup_form_live_r2.json`; the live form was still accepting responses at 2026-11-21 13:44 UTC (close it if sign-up is over).

## r2.1 Readiness check and tests

```
cd /Users/pablou/aias/_worktrees/v1.11-paperB && PYTHONDONTWRITEBYTECODE=1 python3 $H --check
cd /Users/pablou/aias/_worktrees/v1.11-paperB && TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 python3 -m unittest osf/methodology/v1_11/paperB/lock/test_paperB_lock_v1_11.py 2>&1 | tail -3
```
Expect all checks to pass (count printed) and `OK`.

## r2.2 Content lock, tag, push, deposit, anchor

As r1 §2–§7, with: manifest `prereg/LOCK_MANIFEST_v1_11_paperB_r2.sha256` (`--lock-manifest`, then `--verify-lock`; one line per file in `LOCKED`, 29); status line "r2, amendment of r1, lock-ready, not locked (2026-11-21)" → "r2, locked (<date>)" before `--lock-manifest`; commit message "v1.11 Paper B prereg r2 content lock (Part 2, three-page guide, live sign-up form)"; annotated tag `v1.11-paperB-prereg-r2` at that commit ("AIAS v1.11 Sentiment Paper B, pre-registration r2 (amends r1). Locked before the personal forms; no label or Part 2 answer collected."); push branch and tag; OSF deposit of the same folders to `methodology/v1_11/paperB/` (new files: `guide/source/STUDENT_GUIDE_v1_11_paperB_r2.pdf`, `guide/STUDENT_GUIDE_v1_11_paperB_r2.md`, `guide/guide_vs_judge_v1_11_paperB_r2.json`, `statement/statement_r2_*`, `forms/signup_form_live_r2.json`, `prereg/LOCK_MANIFEST_v1_11_paperB_r2.sha256`; changed: the pre-registration, `Code.gs`, the mock, the lock script and its tests, this file, `anchor/DEVIATIONS.md`) with `osf_deposit.py` (dry run first; changed files need `--allow-new-versions`, on purpose); then `python3 $H --write-anchor --osf-note "..."` writes `../anchor/git_anchor_v1_11_paperB_r2.json`; commit, push, deposit it; verify by SHA-256.

## r2.3 After the lock

Pablo imports `packets_all.csv`, pastes the r2 `Code.gs`, fills `CONFIG.VIDEO_URL`, runs `testBuildOne()` (check Part 2: "No" jumps to the next brand, the skip choice submits), then `buildLabelForms()`; forms out Mon 11-23. Do not run `buildSignupForm()`.

## r2.4 As locked (2026-12-02; supersedes r2.0 items 3 and 5 and the r2.2 file list where they differ)

Locked on the author's decision of Wed 2026-12-02, 12:01 am CT (option (a)), from `prereg/AMENDMENT_r2_v1_11_paperB.md`:
- `prereg/PRE_REGISTRATION_v1_11_paperB.md` was restored to r1 (`git checkout v1.11-paperB-prereg-r1 -- …`; `git diff v1.11-paperB-prereg-r1` on it is empty). The amendment alone carries r2; `--sync` no longer writes the pre-registration.
- Guides: student guide v4 (`guide/source/STUDENT_GUIDE_v4_v1_11_paperB_r2.pdf`, 278,163 bytes) is the locked student guide; `guide/source/PROLIFIC_GUIDE_v1_11_paperB_r2.pdf` (221,897 bytes) is the Prolific guide; v3 (`guide/source/STUDENT_GUIDE_v1_11_paperB_r2.pdf`, 200,234 bytes) stays as a record. Both new PDFs were downloaded from Drive by the coordinator and re-hashed on the Mac before copying.
- N = 18 (7 students R01–R07, 11 Prolific raters R08–R18): `packets/packet_design_N18_b.json` replaces `packets/packet_design_N19_b.json`.
- New: `prolific/prolific_study_text_r2.md`, `statement/statement_r2_prolific_guide.md`; `forms/Code.gs` has the Prolific variant.
- `--check` covers: pre-registration = r1, amendment status and N, both guide SHA-256, Prolific consent text, Prolific variant of the forms, N = 18 packets rebuilt byte-identical.
- Steps run: `--check` (all pass), unittest (OK), `--lock-manifest`, `--verify-lock`, commit, annotated tag `v1.11-paperB-prereg-r2`, push branch and tag, then `--write-anchor` with an OSF note saying the deposit was still pending (the coordinator routes the OSF deposit), commit and push of the anchor (the tag does not move).
- OSF deposit (coordinator): to `methodology/v1_11/paperB/` the folders `prereg`, `guide`, `statement`, `forms`, `packets`, `lock`, `prolific` (new folder), the top-level `LOCK_STEPS.md`, and to `methodology/v1_11/paperB/anchor` `DEVIATIONS.md` and `git_anchor_v1_11_paperB_r2.json`; changed files need new versions on purpose. Verify by SHA-256 against `prereg/LOCK_MANIFEST_v1_11_paperB_r2.sha256` (r1 §7).

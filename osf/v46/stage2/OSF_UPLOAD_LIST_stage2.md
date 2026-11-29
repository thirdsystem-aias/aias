# v0.46 (#76) Stage 2: OSF upload list (NOT uploaded)

Sat 28 Nov 2026, runner lane r1128_v046_pub. Project ec6wh (DOI 10.17605/OSF.IO/EC6WH), osfstorage. Proposed new
folder **`v46-stage2/`**, beside `v46-stage1/` and `v46-stage1-lock/` (checked read-only with the OSF API on 28 Nov:
`v46-stage2` does not exist yet). Paths under it keep the repository layout, as the `v46-stage1-lock` deposits do.
Nothing here has been staged on OSF or uploaded. SHA-256 and bytes computed on the Mac from the committed files;
`SHA256SUMS` beside this file lists the same nine hashes with the published paths below `v46-stage2/`.

## To deposit (all new files; none exists on OSF)

| # | Local path (repo, branch at commit) | Published OSF path | SHA-256 | Bytes | Commit | New / new version |
|---|---|---|---|---|---|---|
| 1 | osf/v46/stage2/stage2_manuscript_r1_final.pdf (v0.46-stage2) | v46-stage2/osf/v46/stage2/stage2_manuscript_r1_final.pdf | 6feb0ccbb866d247a52af14ceb7738488b5f204c18072e11dc00f05dc5bcee51 | 243,627 | 73d4ed5 | new |
| 2 | osf/v46/stage2/stage2_manuscript_r1_final.md (v0.46-stage2) | v46-stage2/osf/v46/stage2/stage2_manuscript_r1_final.md | 8c00cf4b59d344151cccbe5d96fefbb3b9d69b1b56b1e9c5d754645dbf4629ba | 121,147 | 73d4ed5 | new |
| 3 | osf/v46/stage2/stage2_manuscript_template_r1_final.md (v0.46-stage2) | v46-stage2/osf/v46/stage2/stage2_manuscript_template_r1_final.md | f4a1a320cd225b17ff7c139535d30cc1324c33ccf159c9ef8b97f4c9eaabb4b3 | 28,945 | 3972c64 | new |
| 4 | osf/v46/stage2/stage2_numbers_v0_46.json (v0.46-stage2) | v46-stage2/osf/v46/stage2/stage2_numbers_v0_46.json | 658907c724ab7dd3534e469f765e9790dbd7a70178a3651a227bfbd8768ec767 | 66,191 | b6ef1c8 (unchanged since) | new |
| 5 | osf/v46/stage2/stage2_numbers_v0_46.md (v0.46-stage2) | v46-stage2/osf/v46/stage2/stage2_numbers_v0_46.md | addb626c2a709e89212d9e680b3a4f8daae46d2a42c5e1ef778631c7a2a07be2 | 41,589 | b6ef1c8 (unchanged since) | new |
| 6 | osf/v46/stage2/fill_stage2_v0_46.py (v0.46-stage2) | v46-stage2/osf/v46/stage2/fill_stage2_v0_46.py | cab7513bfa4b52833eb0715cc727ecb9160915fd4b453db0acc52cee26d36039 | 33,092 | 3972c64 | new |
| 7 | osf/v46/stage2/build_stage2_pdf_v0_46.py (v0.46-stage2) | v46-stage2/osf/v46/stage2/build_stage2_pdf_v0_46.py | 9a43b6d3849c65dcd184694ebdc15971bd5f02baef1e602a8a7cede048cc5f3f | 2,380 | 3972c64 | new |
| 8 | reports/briefs/v0_46/TS-BR-v0.46-r1_asked-to-pick-one-brand-for-a-buyer-ai-models-chose-the.pdf (brief-v0-46) | v46-stage2/reports/briefs/v0_46/TS-BR-v0.46-r1_asked-to-pick-one-brand-for-a-buyer-ai-models-chose-the.pdf | 47c1f1cbd9ada0dd28dc231e560c55c0ebf0c8918b285446a14370e339499016 | 80,180 | 9fa81fb | new |
| 9 | reports/briefs/v0_46/brief_v0_46_provenance.json (brief-v0-46) | v46-stage2/reports/briefs/v0_46/brief_v0_46_provenance.json | bc38bb0ff77ff9bef2308c93044199a40215b058ce0f1333eef6b13b549fff30 | 14,597 | 9fa81fb | new |
| 10 | osf/v46/stage2/SHA256SUMS (v0.46-stage2) | v46-stage2/SHA256SUMS | (see the commit that adds it) | | this list's commit | new |

Notes. The Stage 2 builder imports the Stage 1 builder `osf/v46/stage1/build_stage1_pdf_v0_46.py`, already on OSF in
`v46-stage1-lock` with the same SHA-256 (cbf1a7fc…, 7,946 bytes; uploaded 27 Nov), so it is not re-deposited. The
filler reads only files already in `v46-stage1-lock` (raw data, results, Entry 10 outputs, Stage 1 r10). The review
versions (`stage2_manuscript_DRAFT_r0/r1` .md/.pdf, templates r0/r1) are left out: they are in git, not public.
The PDF in row 1 was built by xelatex, which stamps a creation date: a rebuild gives the same text and a different hash.
The website copy `public/files/papers/v0_46_paper.pdf` (branch site-v0-46-stage2) is byte-identical to row 1 and the
website brief `public/files/briefs/TS-BR-v0.46-r1.pdf` to row 8.

## Not in this list: DEVIATIONS Entry 10 (already deposited, not "staged, awaiting go")

The Entry 10 upload staged in `_worktrees/_runner_tmp/r1128_v046_entry10_upload/` was run: its receipt
`receipts/real.json` (osf_deposit.py, project ec6wh, remote `v46-stage1-lock`, time 2026-11-29T04:06:50Z = Sat 28 Nov,
10:06 pm CST, status ok) records all four files verified by SHA-256, and a read-only OSF API listing at about 10:07 pm
CST showed them. This lane did not run it.

| Published OSF path (v46-stage1-lock/…) | SHA-256 | Bytes | Action recorded |
|---|---|---|---|
| osf/v46/DEVIATIONS.md (Entries 0–10) | c4d0e7b55bb837de2fb291b1acb16e8eb94a89405042b7e06d7780682c31496f | 40,977 | uploaded new version, match |
| osf/v46/data/v46_entry10_outputs.json | 04f600e021a83ddca229bfa8cf23c4b710bcc207a3e37e876f9130e8ea608afc | 6,859 | uploaded new, match |
| osf/v46/scripts/descriptives_exploratory_v0_46_entry10.py | 071a1a719f9657ea4710b238c891ac5bbb4e880c77e1fada57682726df25f94c | 18,815 | uploaded new, match |
| osf/v46/scripts/tests/test_entry10_v0_46.py | b80e7b0eb90d59d3418cfbe3f31223d392f9e6e18225a6089fdd7628d63eba72 | 2,511 | uploaded new, match |

Earlier on 28 Nov (receipts in `r1128_v046_data_upload/receipts/`, 22:08–22:11 UTC = 4:08–4:11 pm CST): DEVIATIONS.md
with Entries 0–9 (SHA-256 17076824…, new version), v46_panel_verification.json (new version) and 23 data files (raw
answers, coded choices, predictors, budget state, run and score logs, results file, MC checks, J1 record), all verified.

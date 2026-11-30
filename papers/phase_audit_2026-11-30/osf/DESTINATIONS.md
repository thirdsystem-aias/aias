# OSF notes staged Mon 30 Nov 2026 (lane G, phase-paper audit verification). NOT uploaded. DRAFT for Pablo.

Project: osf.io/ec6wh (osfstorage). Each file goes up beside the paper it corrects; nothing is overwritten.
`osf_upload.py` is recursive, so upload each from its own one-file folder (as on Nov 24 and Nov 30).

| Staged file (under this folder) | OSF destination path | Beside | Log row |
|---|---|---|---|
| v37/paper/ERRATUM_2026-11-30.md | v37/paper/ERRATUM_2026-11-30.md | the v0.37 paper (SSRN revision Nov 23), ERRATUM_COI_2026-11-24.md | 12 |
| v41/paper/ERRATUM_2026-11-30.md | v41/paper/ERRATUM_2026-11-30.md | the v0.41 paper, v41/CODING_NOTE_2026-11-25.md | 13 |
| methodology/v1_8/ERRATUM_TIES_2026-11-30.md | methodology/v1_8/ERRATUM_TIES_2026-11-30.md | methodology/v1_8/ERRATUM_2026-11-30.md (row 11, staged by lane C, not yet up) | 14 |
| methodology/v1_9/paper/ERRATUM_2026-11-30.md | methodology/v1_9/paper/ERRATUM_2026-11-30.md | the v1.9 paper, ERRATUM_COI_2026-11-10.md | 15 |
| v36/ERRATUM_2026-11-30.md | v36/ERRATUM_2026-11-30.md | the v0.36 paper, ERRATUM_COI_2026-11-24.md | 16 |
| v35/ERRATUM_2026-11-30.md | v35/ERRATUM_2026-11-30.md | the v0.35 paper, ERRATUM_COI_2026-11-24.md | 17 |

Before upload:
- Confirm each destination folder against the OSF listing (v37/paper/ and v41/paper/ follow the Nov 10 and Nov 24 notes; v1_9/paper/ follows the Nov 10 note).
- v1.8: if row 11's `methodology/v1_8/ERRATUM_2026-11-30.md` is still unposted, paste this file's middle section into it as item 5 and do not post ERRATUM_TIES (re-hash row 11's file and update lane C's SHA256SUMS/SIZES).
- If a note goes up on a later day than Nov 30, change the date in its file name and heading, and in the site notes, to the upload day first.
- Each note names its log entry number (12 to 17); renumber if the posting order changes.

After upload: record the OSF file ids; add the six site notes (texts in `papers/phase_audit_2026-11-30/site_notes_DRAFT.txt`, branch audit-phase-nov30) as dated notes under the abstracts; add rows 12 to 17 to /corrections/ and to docs/sp/06-corrections-log-v1.0.md.
Same texts in the repo: branch audit-phase-nov30, papers/phase_audit_2026-11-30/osf/.

# RUNBOOK: the January move (OSF Registries + Zenodo)

Branch `january-move`, built and dry-run Mon Nov 30, 2026 by the AIAS runner (lane f).
Rule source: CLAUDE.md, "Deposit convention from January 2027" (Pablo, Nov 25, 2026, 7:31 pm).

## The rule in one table

| What | Until Feb 18, 2027 | From Jan 1, 2027 (new pre-registrations) / Feb 19, 2027 (outputs) |
|---|---|---|
| Pre-registration of a study locked in 2026 | ec6wh (unchanged) | stays in ec6wh |
| New pre-registration (t6 and everything after) | - | **OSF Registries**: one project-less registration per study, own DOI and timestamp |
| Data, code, papers, briefs, reports | ec6wh | **Zenodo**: one record per study (or per output type), linked to its registration |
| Corrections to ec6wh studies | ec6wh | Zenodo, linked to the ec6wh DOI and the corrected file's URL |

Links run both ways: the Zenodo record carries the registration DOI as a related identifier
(`isSupplementTo` for data and code, `references` for papers and reports); the registration
gets a "resource" (OSF's outputs panel: data, analytic_code, materials, papers, supplements)
pointing to the Zenodo DOI. The per-study map is `scripts/january_move/study_map_2027.csv`
(built from the roadmap SSOT, CLAUDE.md, the venue plan and the Nov 30 runner handoff; the
control panel's Full study list was not exported to the repo, so rows marked `check` need it).

## Scripts (standard library only; every command is a dry run unless `--execute`)

- `scripts/january_move/osf_registration.py`: `schema`, `plan`, `create-draft`, `delete-draft`, `submit`, `add-resource`.
- `scripts/january_move/zenodo_deposit.py`: `plan`, `create`, `verify`, `delete-draft`, `publish` (`--sandbox` for sandbox.zenodo.org).
- One JSON manifest per study drives both (example: `scripts/january_move/examples/test_manifest.json`).
- Tests: `python3 -m unittest discover -s scripts/january_move/tests` (18 tests, offline; any network call in a dry run fails a test).
- Tokens: `OSF_TOKEN` (env, `osf.full_write`), `ZENODO_TOKEN` (env, filled from the macOS keychain item `ZENODO_TOKEN` by ~/.zshrc; token "Third System runner", deposit:write + deposit:actions). Never printed: all output is redacted.

Irreversible steps have a second key: `submit` needs `--execute --confirm-public <draft id>`;
`publish` needs `--execute --confirm-publish <deposition id>`. Both need Pablo's go per study.

## Per-study steps

1. **Manifest.** Copy the example to `osf/<study>/january_move_manifest.json`: title, abstract, keywords, version, `osf.summary` (points to the attached pre-registration PDF and its SHA-256, git tag and commit), `osf.foreknowledge_prefix`, `zenodo.files`, `zenodo.upload_type`.
2. **Registration draft** (private, deletable): `osf_registration.py create-draft --manifest M --attach PRE_REGISTRATION_<study>.pdf --execute --receipt R`. It checks title, summary, foreknowledge, attached file (SHA-256) and license.
3. **Lock.** Tag `vNN-prereg-rN` pushed; then, with Pablo's go, `submit --id <draft> --execute --confirm-public <draft>`. The registration (and its DOI, `10.17605/OSF.IO/<GUID>`) is the external anchor that ec6wh used to be. Record the GUID and DOI in the study's LOCK_MANIFEST and STATUS.md. No probe before this step.
4. **Outputs.** When data/code/paper/report are final: `zenodo_deposit.py create --manifest M --execute --receipt R` (draft with reserved DOI, md5 per file, metadata re-read). Fill the reserved DOI into the paper's Materials line before the final PDF is built, re-run `create` only if files change.
5. **Publish** (Pablo's go): `zenodo_deposit.py publish --id N --execute --confirm-publish N`.
6. **Link back:** `osf_registration.py add-resource --registration <GUID> --doi 10.5281/zenodo.N --type data|analytic_code|papers --execute`.
7. Website: link the registration and the Zenodo DOI where the study page now links ec6wh.

## What the Nov 30 dry run did for real

Zenodo (production; no sandbox token exists in the keychain or env):
- Draft deposition **24689915** created (201), dummy file uploaded (201, md5 match), metadata set (200), re-read (200: state `unsubmitted`, submitted false, reserved DOI 10.5281/zenodo.24689915, related identifier and ORCID stored); `publish` refused by the script (exit 3, no call made); draft deleted (204), then GET 404. Nothing published; the reserved DOI was never registered.

OSF Registries (production):
- Read-only: `users/me` 200; provider `osf` 200 (no moderation, submissions allowed); 14 active schemas; Open-Ended Registration v4 = `6afb9b928dd335a001daa56c` (keys 432-2 summary, 432-4 foreknowledge, 432-14 files); OSF Preregistration v4 = `697b72f611a8e98484c6139b`; `POST /v2/resources/` exists (GET 405); registrations expose `resources` and `has_data`/`has_analytic_code`/`has_papers`.
- Project-less draft registrations: three created and deleted (each 201 create; 204 delete; then GET 410). Draft 1 `6b0da0aa6dc21fb2296dd225`: responses PATCH 400 (file-input needs `file_urls`), and the create POST's title was ignored; both fixed. Draft 2 `6b0da0d50c414e6d10a4f938` and draft 3 `6b0da100e6c355028714eec9`: PATCH 200, all five checks true, anonymous GET 401 (private). `submit` refused (dry run exit 0; `--execute` without confirmation exit 3).
- Left behind: each draft's private **draft node** (y89mp, fmrts, dqetz). Their test files were deleted (204 each), but the API refuses to delete a draft node (403). They are empty, private and not projects. `delete-draft` now empties the node before deleting the draft.
- Receipts: `scripts/january_move/receipts_2026-11-30/`.

Not tested (needs a public record): `submit`, `add-resource`, `publish`. Their payloads are printed by `plan`.

## Findings that change how we work

- OSF ignores attributes in the create POST of a project-less draft: title, description, tags and license go in the PATCH (the script does this).
- A file attached to a registration lives in the draft node; the response needs `file_id`, `file_name`, `file_urls` (html, download) and `file_hashes` (sha256).
- Zenodo reserves the DOI at draft time (`prereserve_doi`), so a paper can cite its own data DOI before publication.
- Zenodo deletion works only on never-published drafts; the script checks `submitted`, `state` and `doi` before it deletes.

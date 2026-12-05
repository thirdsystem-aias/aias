# Corrections for v1.8 and v0.29: drafts of Sat Dec 5, 2026

Drafted on Pablo's go (Sat Dec 5, 9:08 am, control chat: "Corrections for v1.8 and v0.29: drafted when a study lane frees up"). Drafts only: nothing here was posted, deposited, sent to SSRN or put on the website; no PDF or figure was rebuilt; the website repo was read at origin/main 81ccc31 and not edited. No paid call.

## Files

| Path | What |
|---|---|
| `recompute_v1_8_j.py`, `recompute_v1_8_j.out.txt` | v1.8 J numbers from the locked instrument table at tag v1.8-results-r1 (git show only). J as defined rebuilt from `k_per_model`: J_def = J_impl × C(n,2) / (C(n,2) + n(6 − n)); E[J|sizes] exact hypergeometric; Spearman with floating-point and exact-tie ranks |
| `recompute_v0_29.py`, `recompute_v0_29.out.txt` | v0.29 numbers from the locked verdict files (v25 cc36d7a, v26 f89bb13, v29 191a793) and the pre-registration at v0.29-prereg-r1 |
| `v1_8/ERRATUM_2026-12-05.md` | OSF note draft, for `methodology/v1_8/` |
| `v1_8/corrections_log_row.md` | Internal master row, public c-N entry, the c-11 pointer line |
| `v1_8/paper_replacements.md` | Old → new text for the Dec 28 SSRN PDF (variant A: title-page notice; variant B: in the text) |
| `v1_8/reach.md` | 19 documents and pages that carry the claim, with the line to change |
| `v0_29/CORRECTION_2026-12-05.md` | OSF note draft, for `v29/` |
| `v0_29/corrections_log_row.md` | Internal master row, public c-N entry, study-page note |
| `v0_29/paper_replacements.md` | What r2 (e94af1d) already fixes, and C1 to C3 (plus optional C4 to C6) for the Dec 14 PDF |
| `v0_29/reach.md` | 11 documents and pages, with the line to change |
| `voice/` | Strings checked with `voice_check.py` and its output |

## Results in one line each

- **v1.8:** H_PositionalDissociation CONFIRMED → FALSIFIED (redundant). Under the pre-registered J (all model pairs), ρ(J, μ) = +0.734 (n = 74) fires the locked small-set contingency, and ρ(φ, J_adj) = −0.744 (exact ties −0.7441; floating point −0.7443) is past the 0.70 ceiling. As scored: ρ(J, μ) = +0.194, ρ(φ, J) = −0.403 (−0.397 exact). Source: `recompute_v1_8_j.out.txt` from `v1.8-results-r1:osf/methodology/v1_8/v1_8_instrument_table.csv`; reproduces A36 to the digits A36 printed (A36's floating-point −0.743505 differs from this script's −0.744309 by 0.0008, because floating-point tie order depends on how J_adj is computed; both round to −0.744; the exact-tie value, −0.744090, is the same in both). Every other v1.8 verdict stands.
- **v1.8, the 84-brand value:** −0.082 floating point, −0.065 exact ties (29 brands +0.107; pooled standardised −0.054 / −0.039). Same source.
- **v0.29:** no number or verdict changes. C3 = 0.7409 reproduces; with the pre-registered exclusion list read literally (v0.16 only, ρ = +0.0482, p = 0.819, n = 25) C3 = 0.6929 and H_CV_Baseline stays CONFIRMED. Source: `recompute_v0_29.out.txt` from the three locked verdict files.

## Open questions for Pablo

1. **v1.8 wording of record.** The draft restates the verdict as FALSIFIED under the locked definition, as the v1.6 row 9 precedent did (rule applied wrongly; paper stays posted). A36 lists a fork: an 84-brand domain would keep |ρ| = 0.664 (A36's figure, not recomputed here) but contradicts the locked domain. Default: the locked domain, FALSIFIED.
2. **v1.8 Dec 28 PDF:** variant A (title-page notice) or B (text rewritten, SSRN abstract updated)? Default A, as D3 and D11. The methodology-to-SSRN rule (Nov 11) also makes the Dec 28 slot itself your call.
3. **Methodology ledger class.** The ledger prints verdict words from the deposited verdict file, so PositionalDissociation would still read "CONFIRMED … held" with a note beside it. Keep it that way with the note (default), or show a corrected class?
4. **OSF README for methodology/v1_8.** Its line 17 says CONFIRMED. New version of the README with the corrected line (default), or leave the README and rely on the note?
5. **Which 84-brand value is of record**, −0.082 or −0.065? The draft gives −0.065 (ties as ties, the rule used for 0.642 and in rows 12 to 14) and says so in its section 3. The site's v1.8 and AIAS 2.0 notes say −0.082 and 0.082.
6. **v1.9 and AIAS 2.0 notes.** v1.9's C_φJ rows and AIAS 2.0's φJ candidates use J as scored. Whether any K1 to K3 result in those tables changes under J as defined was not computed. Default: a sentence in each note saying which J they use; a recompute only if you want it.
7. **v0.29's discriminant set.** Was `DISCRIMINANT_EXCLUSIONS` meant literally? The same pre-registration names the "v0.26 locked list" as the registry. The draft records it as a deviation with the literal-reading value beside the published one. Reason class "description or citation error; rule applied wrongly" is the lane's call.
8. **Order of posting.** v0.29's note says v0.26's revision corrects v0.26's own text; that holds once v0.26 r2 (2bea875) posts. Default: post v0.26's correction first or the same day.
9. **Not checked here:** the discordant count under J_adj (A36 gives 3; it needs the framing membership the scorer builds, and no verdict depends on it); A36's four E[J|sizes] alternatives (quoted in the note as the audit's finding); the v0.25/v0.24 model IDs behind v0.29 item 1 (taken from A15 item (b)); whether SSRN serves the same bytes as OSF.

## Lines worth remembering (for the main session)

- v1.8's J in the scorer is the "named-models-only" Jaccard; any program code that imports `jaccard_of` (v0.41's `score_v41.py`, v1.9) computes the same quantity.
- v1.8 tags: prereg r4 16ae2ae, results 85d2202; v0.29 prereg a66c8d8.

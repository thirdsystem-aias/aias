# S&P drafts v1.0: review packet for Pablo

*Sun 29 Nov 2026 · branch `sp-drafts-v1` · nothing published, nothing pushed to main, nothing sent*

This week's six S&P items, finished as v1.0 candidates in your voice, each in its own file under `docs/sp/`. Every decision, number and date comes from your drafts and your approvals (items (a) to (q), Mon 23 Nov, 7:58 am; the corrections log's "Ok to all", Tue 24 Nov, 9:50 pm). Where a draft left a question open, it stays open here with a default you can accept in one word. Nothing goes live before Dec 14, and the public pages wait for the Preview.

## The files

| # | File | What it is | Gate before it goes public |
|---|---|---|---|
| 1 | `01-index-rules-v1.0.md` | AI Presence Index rules: internal master, Methodology page text, the box under every table | Full gate, Claims Register rows |
| 2 | `02-sharing-levels-v1.0.md` | Sharing levels for client work, the `distribution` field, the client terms clause | None internal; light gate on the cover label; lawyer for the terms |
| 2b | `02b-client-quoting-rules-v1.0.md` | How clients may quote a score (companion to 2) | Full gate for the site page; lawyer for the terms |
| 3 | `03-independence-statement-v1.0.md` | Independence statement, short version for reports, yearly attestation | Full gate, Claims Register rows |
| 4 | `04-category-list-brand-master-v1.0.md` | Category list and brand master, the written rules and results | Brief 1 before any part goes public |
| 5 | `05-calls-ledger-v1.0.md` and `calls-ledger-v1.0.csv` | Calls ledger ("Our record"): page text, internal master, one row per study | Full gate on first publication |
| 6 | `06-corrections-log-v1.0.md` | Corrections log: page text, rules, index of the 24 live rows, open items | Light gate per row (the page is already live) |

**Voice check.** `voice_check.py --strings` on every file: 0 HARD in all eight markdown files, this packet included. A search for the comma-not contrast, the not-only construction and em dashes finds none. The CSV is data, with verdicts copied as written, so it wasn't voice-checked (one v0.17 verdict sentence in it carries an em dash from the study's own file).

---

## 1. Index rules

**What changed from the draft (`claude/index-rules-v1-draft.md`, Mon 23 Nov)**
- Public text rewritten in your voice: first person ("I'll review the panel"), connected sentences, no X-not-Y contrasts.
- The launch date is confirmed from the website's git log: commit 75867c4, Wed 11 Nov 2026, 8:52 pm CT. The page now gives the date in the text and in the box.
- Brands per listed category checked against the project docs: 16, 24, 24, 24 and 24 (112). None is below 10, so the draft's open question 5 is closed (still to re-count at publication).
- "Not sales, quality or reputation" became "says nothing about sales, quality or reputation"; "new" in the places-moved column is kept as proposed.
- Part D now checks the 14-day window against the corrections log as well, where you already approved it for Index rounds (Q8).

**Open questions, with the default**
1. Panel models near retirement (Opus 4.5 earliest 2026-11-24; Sonnet 4.5 2026-11-30, tentative). **Default:** the rule stands as written; before publication, check each model's status, and if one is retired, every brand goes on Watch and the next round carries "(prelim)".
2. How long "formerly [old name]" shows on a renamed brand. **Default:** as long as any panel model still uses the old name (the same test the closed-brand rule uses). This is my suggestion, since the draft gives no number.
3. Restatement window. **Default:** 14 days, as the corrections log and the independence statement already say.
4. Comment period before a rule change. **Default:** 30 days. This is my suggestion, since no length is in the project docs; the page keeps `[period]` until you set it.
5. Closed (see above).
6. "Not scored" floor for Presence. **Default:** leave the line off the public page in v1.0 and keep only the existing Consistency rule (fewer than six namings), until a floor is computed from the data.
7. Concentration flag. **Default:** more than half of a brand's mentions from one model, as proposed.
8. Public names for "(prelim)" and Watch (item (f)). **Default:** keep these two working names.
9. 2027 round calendar. **Default:** none on the page in v1.0; the calendar goes up in January.

**What you approve:** the rules in Part A, the page text in Part B, the box in Part C, and answers to 1 to 4 and 6 to 9.

---

## 2. Sharing levels (with 2b, client quoting rules)

**What changed from the drafts**
- Plain wording throughout; the policy table now says "Off" for the public level.
- v0.38 is recorded `public` like v0.39, from your Thu 26 Nov, 12:18 am decision (both stay public on OSF ec6wh, held from the website). This closes the draft's question about v0.38's OSF report.
- Part C now points to the field already built: commit 8eb1c35 on the local branch `sp2-distribution` (Tue 24 Nov), which adds `distribution` to all 64 register entries with its checks (register tests 31 of 31). It uses the register's existing `held` field, so the draft's new `website_hold` field is dropped.
- The quoting rules' site text is in first person ("My own materials carry no client testimonials").

**Open questions, with the default**
1. Cover word "Confidential" with the report code. **Default:** yes.
2. A recipient added later. **Default:** a written request, and the register updated the same day.
3. Moving back to confidential. **Default:** it stops new sharing only, and copies already sent aren't recalled.
4. "Sharing level" line under the short independence statement in a Diagnostic. **Default:** yes.
5. Quoting a score leaves the report's level unchanged. **Default:** yes.
6. A Tracking type in the report code list. **Default:** same rules as DG; add the code when the first Tracking report exists.
7. Website hold. **Default:** the existing `held` field.
8. (2b) "(prelim)" and other labels travel with a quote. **Default:** yes.
9. (2b) The model quote and the examples of quotes that break the rules. **Default:** keep as written.
10. (2b) Contact line on the site page for reporting a misquote. **Default:** yes, the existing contact line.
11. (2b) The "case-study consent" question comes out of the Diagnostic brief at its next draft. **Default:** yes.

**What you approve:** the policy (Part A), the report table (Part B), the field as built on `sp2-distribution` (see its diff before it joins a published branch), and sending the two client terms clauses to the business lawyer.

---

## 3. Independence statement

**What changed from the draft (`claude/independence-statement-v1-draft.md`)**
- First person where you speak ("a measurement program I run at Third System", "Once a year I sign").
- "What an AIAS score is not" became "What an AIAS score can't be used as", with the same six items, because the list form tripped the voice rules.
- The corrections log is marked live (since Wed 25 Nov, website 57f8f98), so it stays in the short version's "Controls" line; only the calls ledger waits.
- Control 11 added: one line pointing to the Index rules for the panel, Watch and "(prelim)", as the Index rules draft proposed.
- Attestation point 2 reads "Nobody pays me or Third System to place a brand in AI answers", with the same meaning as the draft.

**Open questions, with the default**
1. "Reported with its uncertainty". **Default:** keep (work order section 11).
2. "Investment advice" in the list. **Default:** keep, since section 3 plans studies of stock returns.
3. "Third System sells no placement in AI answers and takes no placement revenue." **Default:** keep; it matches attestation point 2.
4. The 14-day window. **Default:** 14 days on all three pages.
5. Control 11, the pointer to the Index rules. **Default:** keep.
6. Attestation lines 3 (no pay depends on a score) and 4 (update the screen if anything changes). **Default:** include both if they're true for you; they're yours to attest.
7. Signing each January, beside the Index calendar. **Default:** yes.

**What you approve:** the page (Part A), the short version (Part B), the attestation text and lines 3 and 4 (Part C).

---

## 4. Category list and brand master

**Source.** No project doc holds this draft. It lives on the local aias branch `sp7-category-brand-master` (178fd99, 3ae5106, 94c7bcf, Mon 23 Nov), with `registries/master/README.md` as its rules. The branch isn't on origin and sits on the old `v0.40` base.

**What changed from the draft**
- The README's rules and results are written out as one page in plain words, with the 28 categories as a table taken from `category_list_v1.0.json`.
- The note that the eight v0.44 categories move to "measured" at the next rebuild (v0.44 now has a verdict file).
- The note on the branch base (open question 10).
- No rule, ID or count changed: 52 nodes, 28 categories (20 measured, 8 registered), 678 brand IDs, 887 entries, 37 source files, one conflict flag.

**Open questions, with the default**
1. Denon. The draft asked whether the brief's "Denon is NOT Harman" should be corrected. **Default:** yes; the record on disk (v1.13 pre-registration, the domains file, the v0.44 list) and corrections log row B1 all say Harman has owned Denon since 2025-09-23, so the flag stays.
2. Codes to confirm (home coffee roasters' Google ID; NAICS for olive oil, cookware, household goods retail). **Default:** record the code per brand once each brand is checked, and keep the category at "code to confirm" with its candidates.
3. Studies per brand are listed per registry. **Default:** accept for v1.0, and build per-study unit lists later.
4. Sub-brand rule S1. **Default:** the registry reading for v1.0; a mention-count test with a floor set before scoring once Paper B's tables exist.
5. Parent companies as IDs. **Default:** later, in v1.1.
6. Status for the 564 IDs with none recorded. **Default:** leave null in v1.0; a sweep would be new collection and needs your go.
7. Tickers, exchanges and CIKs. **Default:** copy the Shift lookups into the repo and add them in v1.1.
8. The premium tea symlink. **Default:** replace it with the file.
9. Rebuild after v0.44. **Default:** yes; IDs don't change.
10. The branch. **Default:** cherry-pick the three `registries/master/` commits onto a fresh branch from `main` before it's pushed or merged.

**What you approve:** rules C1 to C4, B1 to B4, S1 to S3, D1 to D5 and K1 to K3, and answers to 1 to 10. Nothing here is public yet.

---

## 5. Calls ledger ("Our record")

**What changed from the drafts (v0 and pass 2)**
- The two drafts are merged into one CSV (`calls-ledger-v1.0.csv`, 177 rows: 165 hypothesis rows, 10 pending, 2 exploratory) and one table, by `~/aias/_worktrees/_runner_tmp/ledger/build_v1_0.py`. The two source CSVs were checked unchanged by their SHA-256.
- Totals as in pass 2: 49 studies, 37 with verdict files, 2 exploratory, 10 pending, 165 hypothesis rows.
- A new column puts each verdict in the website's existing groups (held, partly held, failed, no verdict), beside the verdict as written. All 165 rows: held 69, no verdict 36, failed 33, partly held 25, and 2 v0.17 sentences the groups don't hold.
- Page text in your voice ("Before each study collects any data, I write down what I expect to find").

**Found tonight.** The site's Methodology page already has "Every test, and how it came out": 33 studies and 159 tests at origin/main bcc78dc, built by `scripts/methodology_data.py`. It includes v0.25, v0.46 and v0.62, which this ledger lists as pending or doesn't hold. The two need one source before "Our record" goes live.

**Pass 3 (30 Nov), reconciled with the site.** Each row checked against the paper PDF and the verdict file. Two verdicts corrected (v0.28 H_Disc_Familiarity PARTIAL → UNDETERMINED; v1.13 H6_Sep_Coverage UNDETERMINED → MARGINAL), two rows removed (v1.20 H5_secondary_early, a secondary row of H5; v0.41 H_Horizon_Decay now one row), 23 rows added (v0.25, v0.46, v0.62; v0.33 H_Provider_Phantom, v0.42 H_Search_Presence, v1.19 H36_Typology). Now 197 rows: 186 hypothesis rows, 8 pending, 2 exploratory; public rows held 76, no verdict 42, failed 32, partly held 27. See `CHANGES-calls-ledger.md`.

**Open questions, with the default**
1. Page name "Our record" (item (f)). **Default:** keep.
2. Verdict groups. **Default:** use the site's four groups and show the word as written; put v0.17's "FALSIFIED on panel inadequacy" under failed and "AMBIGUOUS" under no verdict.
3. v0.28's two files. **Default:** 7f26e863 (on 134 refs, and the one with scored verdicts), after a check against the v0.28 paper's verdict table.
4. v1.13's two files. **Default:** the later 84a0f2c4, with the date H7 was added shown on the row.
5. NOT_RUN, EXPLORATORY and INACTIVE rows. **Default:** show them under "no verdict".
6. Held v0.38 and v0.39. **Default:** keep them in the internal master, off the website page, as the held-study check requires.
7. One source for both site views. **Default:** "Our record" reads the same file as the Methodology ledger, and the gap (v0.25, v0.46, v0.62) is closed by a second pass before the page goes live.
8. v1.17 and v1.18. **Default:** "exploratory (no hypotheses)", counted apart (pass 2's recommendation, on your Mon 11/30 list).

**Still to do, with no answer needed:** one-line predictions from each locked pre-registration; paper and pre-registration links per row; the second pass on v0.19, v0.24, v0.25 and v1.6; the v1.14 and v1.16 checks.

**What you approve:** the page text (Part A), answers to 1 to 8, and the plan for the site page (Part B, "What the site page needs").

---

## 6. Corrections log

**What changed from the r1 final (`claude/corrections-log-r1-final.md`)**
- Page text in your voice ("What I got wrong, and what changed"; "please tell me").
- Rules gathered in one place, with the scope, one-row-per-event and employer decisions you already made.
- The 24 live rows indexed in one table.
- The count by reason fixed: the r1 final printed it for 23 rows with input error listed twice. From the same table it's description or citation error 11, input error 8, collection fault 3, rule applied wrongly 1, presentation 1.
- `claude/corrections-log-r1-draft.md` wasn't re-read; the r1 final supersedes it.

**Found tonight on the live site (origin/main bcc78dc)**
- AIAS 1.0 r2 went up on the site on Sun 29 Nov, 9:13 pm (bcc78dc), with a dated note, and /corrections/ still has 24 entries with no row 6. Standing rule 2 says the row goes in the same day.
- Row 5's reason class reads "Description or citation error" on the live page and "Input error (reported figures)" in the master.

**Open questions, with the default**
1. First person on the page. **Default:** "I" and "tell me" on the S&P pages, as the voice guide says for the research; the rest of the site keeps "us" until you decide site-wide.
2. Row 5's reason class. **Default:** input error (reported figures), as in the master you approved; correct the live page.
3. Row 6. **Default:** the coordinator adds it to /corrections/ with tonight's date (Sun 29 Nov, 9:13 pm, website bcc78dc), plus the SSRN date once it's confirmed.
4. O7, a note on v0.31's COI line. **Default:** post a dated note, from the draft in `osf_notes/_needs_pablo/v31/`, after you read it.
5. O10, the v0.44 SSRN extract errors. **Default:** no row until the control chat or the SSRN page gives the details.

**What you approve:** the page text (Part A), the rules (Part B) as the version of record, and answers to 1 to 5.

---

## Across all six

- **Voice.** Every file follows the voice guide v1.4 and passed the checker with 0 HARD. Verdict words, hypothesis IDs and quoted record text are left as written.
- **One window everywhere.** 14 days for restating an Index round, on the Index rules, the independence statement and the corrections log.
- **Branches touched.** Only `sp-drafts-v1` (new, from origin/main). `sp2-distribution`, `sp7-category-brand-master` and the website repo were read and left as they were.
- **Nothing outward.** No page published, nothing pushed to main, nobody contacted.

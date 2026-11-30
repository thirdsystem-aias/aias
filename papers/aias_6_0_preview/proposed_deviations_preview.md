# Proposed DEVIATIONS entries, AIAS™ 6.0 Preview (FILED)

**Filed Mon 2026-11-30 (1:06 am run):** Entries 1 to 7 were checked (three factual fixes: Entry 1 calls 1 and 2, Entry 5 sections 0/4.5/7.1, Entry 7 provenance) and appended to `osf/aias_6_0_preview/anchor/DEVIATIONS.md` on aias-6.0-preview (3a41edd) and on this branch (e3f53fd). That file is the record; this one is kept as the draft history.

Drafted Sun 2026-11-29 by lane F of the AIAS runner from the review of the synthetic rehearsal. **Not part of the
locked record.** `osf/aias_6_0_preview/anchor/DEVIATIONS.md` is in the lock manifest and is only appended to (C2:
its locked text must stay an unchanged prefix); the coordinator checks these entries and appends them there, in this
form, before the paper is filled. Each entry is dated, says what departs from the locked plan (tag
`aias-6-0-preview-prereg-r1`, commit 598990b, locked Wed 2026-11-11), when and on whose decision, and its effect on
inference. All are ex post: decided after the lock and before the data lock; none uses a t4-based Preview result.

How the paper uses them: `fill_paper_aias6.py` counts the `## Entry N` headings (N ≥ 1) and prints the count in
section 2.8, and finds the entry whose heading names Sentiment's legacy-panel reading to print "This departs from
§3.4 and W2 of the plan (DEVIATIONS Entry n)" in section 3.2. A real fill refuses while Sentiment's fallback is
pending and no such entry is filed. Renumbering is safe as long as the Sentiment heading keeps the words "Sentiment"
and "legacy". Entry 7 is a proposal from lane F; the others record calls already made.

---

## Entry 1 — ex post (2026-11-25): Sentiment's legacy-panel reading not delivered (plan §3.4, W2, SG)

**What the plan says.** §3.4: without S_t4, "Sentiment is reported beside the profile as a separate reading on the
legacy panel (v1.11's S at t3), labelled 'legacy panel; not on the Preview panel'". §6.6 W2: the headline "names
Sentiment's separate legacy-panel reading". §10: sensitivity SG uses v1.11's S at t3.

**What happens instead.** v1.11 issued no verdict file: its judge stage halted under its own pre-registered rule.
The Preview's scorer is therefore run without `--ref v1.11` (Preview call 2, Pablo, Wed 2026-11-25, 7:15 am CT:
"Ok to all"), so v1.11's legacy-panel S is not read: SG reads "not applicable: v1.11's legacy-panel S not read", and
no legacy-panel Sentiment reading is printed beside the profile. Sentiment is NOT RUN (no S_t4 was pre-registered).
The paper (§3.2, abstract W2 sentence, Table 8) and the report (finding 03) print the fallback as "pending" with
this cause.

**Effect on inference.** None on any verdict: Sentiment is outside K whether or not the legacy reading is printed,
and SG is a sensitivity that never changes a verdict (§10). One descriptive reading and one sensitivity are
missing. The scorer, its inputs and its rules are unchanged.

## Entry 2 — ex post (2026-11-25): the report states the fixed headline in its own words (plan §6.6)

**What the plan says.** §6.6 fixes the headline wording of every outcome class "before t4", with a column "What
changes in the paper and report".

**What happens instead.** The paper prints the §6.6 headline word for word. The report (managerial register) prints
an adapted sentence of the same outcome (Pablo, Wed 2026-11-25, 8:38 am CT, Preview report points 2 and 3):
Presence and Consistency are not called "provisional" (they are published), and the no-structure-test outcome is
said without paper wording or section numbers. Both are computed by the paper fill from the same outputs
(`HEADLINE`, `REPORT_HEADLINE`), so the outcome, class, k and the parts named are the same. The report's scored
table says so: "The paper prints that headline word for word. This report says the same result in plainer words."

**Effect on inference.** None: wording of the managerial register only.

## Entry 3 — ex post (2026-11-25): Ranking described as reported inside Presence (v1.16)

**What the plan says.** Ranking is one of six parts, read from v1.14 with v1.14's gate (§3.3, §4.1).

**What happens instead.** v1.16, the last pre-registered Ranking redesign (tag `v1.16-prereg-r1`, locked Thu
2026-11-12, after this plan), returned MARGINAL against Presence; under its consequence clause the published score
reports Ranking inside Presence. The Preview still analyses Ranking exactly as locked (v1.14's modal position and
gate; nothing in the scorer changes), and its text says that the published score reports Ranking as part of
Presence (Introduction, abstract, Discussion; report introduction and finding 03; Preview call 3, Pablo, Wed
2026-11-25, 7:15 am CT).

**Effect on inference.** None: description only.

## Entry 4 — ex post (2026-11-18): Cheil Worldwide paragraph added to the Declarations (plan §15)

**What the plan says.** §15's conflict-of-interest statement names the v0.19 Denon correction and the v0.22 supply
relationships.

**What happens instead.** The paper's Declarations and the report's disclosures add one item of record: Cheil
Worldwide, a Samsung-group marketing company (Samsung Electronics holds 28.43%), or its agency Iris has done
advertising, public-relations or search-marketing work for five registry brands (Chevrolet, BMW, Bentley, Jack
Daniel's, Eucerin), from the conflict-of-interest screen of v0.62 (DEVIATIONS Entry 0, Part F). The paragraph is
the dated v1.12 Declarations revision, applied to every study (Pablo, Wed 2026-11-18: "on everywhere"). The five
brands stay in every analysis as locked; the plan specifies no sensitivity analysis without them, and none is added.

**Effect on inference.** None: a disclosure added; no unit, analysis or sensitivity changes.

## Entry 5 — ex post (2026-11-12): validated releases renamed AIAS 3.0 to 5.0 (plan §4.5, §7.1, §7.4)

**What the plan says.** The validated releases are "AIAS 3.0–6.0", one per component in programme order (§4.5:
Ranking 3.0, Sentiment 4.0, Coverage 5.0, Grounding 6.0; §7.1, §7.4).

**What happens instead.** The release names were changed on November 12, 2026, after the lock; the next releases
are AIAS 3.0 to 5.0. The paper says so in Future Research ("the locked plan, written before the release names were
changed on November 12, 2026, calls them AIAS 3.0–6.0"), and the report names AIAS 3.0 to 5.0. The programme order
that the rules use (§4.5: which part is "earlier" in an I-test, which pair member a falsified S-test marks) is
unchanged.

**Effect on inference.** None: names only.

## Entry 6 — ex post (2026-11-25): an exploratory note outside the locked plan (v1.20, v1.21)

**What the plan says.** §6.6 W5: anything beyond the pre-registered statistics is labelled exploratory.

**What happens instead.** Section 3.2 carries one dated exploratory note (Preview call 1, Pablo, Wed 2026-11-25,
7:15 am CT): two later Sentiment studies, v1.20 (a re-scoring of v1.11's judge replies, tag `v1.20-prereg-r1`) and
v1.21 (a redesigned measure, tag `v1.21-prereg-r1`, locked on November 24, 2026, before any t5 answer existed), are
named, and the note says they are not inputs of the Preview and enter none of its results.

**Effect on inference.** None: no statistic, input or verdict.

## Entry 7 — ex post (2026-11-29; proposed by lane F, for the coordinator): correlations of a part that did not pass, computed at fill time (plan §4.2, FAIL row)

**What the plan says.** §4.2, FAIL or INSTRUMENT FAIL row: the part is excluded from the structure tests, "its
correlations printed in an appendix table, descriptive".

**What happens instead.** The locked scorer prints descriptive correlations with the members of K only for MARGINAL
parts (`structure()`, `descriptive_marginal_pairs`); for a FAIL part it prints none. If a part is FAIL at the data
lock, the paper fill computes that appendix table with the locked scorer's own function
(`score_aias_6_0_preview.s_test`, no permutation and no bootstrap, as for the MARGINAL rows) on the deposited
per-unit profile (`profile_aias_6_0_preview.csv`), and the provenance file records this. Nothing is computed if no
part is FAIL.

**Effect on inference.** None on any verdict (descriptive only). File only if a part is FAIL at the data lock, or
file now as a reporting clarification; the coordinator decides.

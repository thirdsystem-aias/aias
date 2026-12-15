# AIAS™ 4.0 calibration: how Grounding (G\*_cite) enters the AIAS score if study v1.34 returns PASS, and what is published on every other outcome: pre-registration (analysis plan)

AIAS™ Measurement Program, Third System™.

**r6 DRAFT.**
Not locked, not tagged, not deposited, not published.

r0 was written on Sat 2026-12-12 (US Central). r1 followed the same day, after the pre-registrant decided the nine choices of r0 at 14:20 CT. r2 read the per-unit table that v1.34 r3 specifies (its §9.1, branch head `4f5d5a16`) and was run end to end on that study's rehearsal copy of the t₅ table (§7.2). r3 applies an independent review of r2: it corrects the D-S sensitivity, makes the scorer read v1.34's Stage 1 files at a checked commit, and tidies wording, disclosures and lock steps. Part b of r3 adds the four decisions the pre-registrant took at 16:42 CT the same day (§9): an ADD3 comparison row with a fixed caveat beside ADD4, a refusal on a missing Stage 1 file, the reclassification of two open items as post-lock steps, and a required `units_sha256` in v1.34's Stage 1 document. r4 accepts v1.34's two UNDETERMINED records of a Stage 1 refusal and a lock slip (§4.1, §16). r5 applies the final check of r4 (§16): the conflict-of-interest section is conformed word for word to the source records, v1.34's lock and t₆'s locked text are pinned, the scorer halts when a lock check fails, and three rules are written at a proposed default (a refusal of this plan's scorer after a PASS, §4.1, the sentence for a test that was not scored, §4.3, and the dated note beside the bridge sentence, §4.3). r6 records that the pre-registrant accepted all three as proposed on Mon 2026-12-14, and changes no wording of the three (§16). r0 to r5 stay in git history for lineage and are left out of the upload set (§12). The decisions that this plan rests on are those of Thu 2026-12-10, 12:03 am CT (one Grounding redesign, tested once on t₆; a PASS makes G\*_cite eligible for AIAS 4.0, anything else closes Grounding), Thu 2026-12-10, 12:05 am CT (Win rate and Accuracy are INACTIVE candidate parts), Sat 2026-12-12, 8:38 am CT (if this plan cannot lock by 2027-02-11, it locks after GR is known and says so, and GR stays unchanged), Sat 2026-12-12, 14:20 CT (the nine decisions of §9) and Sat 2026-12-12, 16:42 CT (the four calibration defaults of §9). This file is the "AIAS 4.0 calibration pre-registration" that study v1.34 names in its §6 and calls P8 in its decision record. No model was called for any revision, nothing was spent, and no t₆ answer exists (t₆'s first call is not before Fri 2027-02-12 06:00 UTC). The one computation of r0 ran offline on archived data and costs $0 (§7); the scorer, its tests and its dry run (§12) make no call either.

r6 cannot lock. It locks only on the pre-registrant's explicit go with no open item (§12), as v0.64's lock did. No clause of this text starts a lock after an interval.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

**Study:** The admission rule for Grounding in AIAS 4.0, fixed before t₆ exists. It states what happens to the Grounding score G\*_cite (the cited own-site share of study v1.34) when v1.34's gate GR reads PASS: its scale, direction, rating rule, units, missing-data rules, the way it sits beside Presence, Consistency and Coverage, a pre-calibration separability check, and a calibration table that is reported and not adopted. It also states what is published when GR reads anything else: no AIAS 4.0 release.
**Design:** no collection and no model call. The data are v1.34's frozen Stage 1 values for t₆, the AIAS 3.0 release as published, and the released Coverage score. Everything is computed once, by a scorer written to this text and tested on synthetic worlds before the lock (§12).
**What it fixes:** (i) the rule that admits G\*_cite after a PASS; (ii) one row of consequences for each v1.34 outcome, with a release only on the PASS row; (iii) the status of Win rate and Accuracy; (iv) the release record and the checks before release.
**What it does not do:** it does not re-test Grounding (v1.34 owns every Grounding test), does not claim validity against a behavioural outcome, does not score Win rate or Accuracy, and does not change any locked study.
**Budget:** $0. No paid call of any kind.
**Programme position:** the second lock that v1.34 §6 requires before t₆'s answers exist. The locked AIAS 4.0 release pre-registration (`aias-4-0-prereg-r1`) stays unrun and unchanged, as its DEVIATIONS Entry 2 records.
**Lock target:** git tag `aias-4-0-calibration-prereg-r1` on branch `aias-4-0-calibration-prereg`, pushed to `origin`, with a registration and an anchor file (§12). Lock order: t₆, then v1.34, then this plan, all before Fri 2027-02-12 06:00 UTC (§8). The lock steps start no later than Thu 2027-02-11, 6 pm CT.
**Pre-registrant:** Pablo Ulpiano González Castro
**Collection window:** none of its own. t₆'s window is Fri 2027-02-12 06:00 UTC to 2027-02-15 05:59:59 UTC (t₆ r3 header).

---

## §0 Plain summary

Study v1.34 will test one thing, once: whether a brand's own website shows up among the sources that two AI providers cite when they answer with search on, and whether that share (G\*_cite) is separate from Presence and Consistency and holds from t₅ to t₆. If it passes, Grounding becomes eligible for AIAS 4.0. This plan says, before anyone has seen t₆, what eligible means.

It means this. Grounding enters as a fourth reading, on its own 0 to 100 scale, exactly as v1.34 computes it: the share of a brand's cited sources, in the answers that name the brand, that sit on the brand's own website. Higher means more of that share. It sits beside Presence, Consistency and Coverage and gets no weight in any headline number, because AIAS has no headline number. A brand with too few cited answers shows "not rated", never zero. Before the release, we check that Grounding is still separate from the three released scores on the same brands, and if any pair is strongly tied (|ρ| of 0.50 or more on at least 30 brands), the PASS turns into a FAIL. We also run the calibration the programme always runs, to see whether any simple combination of the four scores would behave. We report it. We don't adopt it, for the reason AIAS 3.0 gave: Coverage has no second wave. Beside it we print the same average over the three released scores (ADD3) and a fixed caveat about the four-score average: Grounding sits far lower on its scale, so a brand rated on it scores lower than an unrated brand with the same other scores.

If v1.34 reads anything but PASS, there is no AIAS 4.0 release. Grounding is closed as a separate part (or recorded as not tested, if v1.34 never ran), AIAS 3.0 stays the current version, the t₆ re-measurement of the released parts is reported in t₆'s own paper, and the Grounding record goes in v1.34's paper. The name AIAS 4.0 is kept for the next part that passes its gate. The same holds when a PASS is turned into a FAIL by the check above. The pre-registrant decided this on 2026-12-12 at 14:20 CT (§9, decision 1).

Win rate and Accuracy stay inactive candidates. Nothing is computed for them here.

The plan is written now so that nobody can shape it after seeing t₆. Two computations on archived t₅ data were seen before this text was fixed, and both are declared in §7: the check of r0 (§7.1) and the end-to-end run of r2 (§7.2). No bar, band, floor or constraint was set or changed because of either. Some wording, one sensitivity (D-Z), the ADD3 row and the caveat were written after a seen value, and §7.3 lists each with its effect.

---

## §1 Context and lineage

### 1.1 Status, scope and lineage

| Field | Value |
|---|---|
| PHASE_ID | AIAS 4.0 calibration (no phase number; the study list takes it as an AIAS release document) |
| PHASE_TYPE | release pre-registration: an admission rule, a pre-calibration check, a declared calibration and a release record. No collection, no model call, no spend. |
| Branch | `aias-4-0-calibration-prereg`, from `origin/main` at `c79f4f5d` |
| Status | r6 DRAFT, unlocked (r6 cannot lock; §12); earlier revisions kept in git history, not in the upload set |
| Decision records | AIAS 4.0 DEVIATIONS Entry 2 (commit `c7322d9c`); v1.34 §6 and its decision record (`osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json`), read at v1.34 r3, `4f5d5a16`; the decisions of 2026-12-10 12:05 am CT, 2026-12-12 8:38 am CT and 2026-12-12 14:20 CT quoted in the header (§9 lists them), recorded in `anchor/pablo_decision_aias_4_0_calibration.json` |
| In scope | G\*_cite's admission, scale, direction, units, missing data and placement in the profile; the pre-calibration check of v1.16 §8 as v1.34 §6 restates it; the four-score calibration table; the outcome rows; the release record |
| Not in scope | Any Grounding test (v1.34 owns HG1 to HG4, HG3b and GR); v1.22 Stage 2; t₆'s own legs; Win rate and Accuracy; Sentiment; Ranking (reported within Presence, v1.16 §8); a predictive leg for Grounding (§9, decision 7) |

**Lineage.** AIAS 1.0 (Presence, SSRN 6817841) → AIAS 2.0 (Consistency, no composite) → AIAS 3.0 (Coverage; release pre-registration `aias-3-0-prereg-r1` at `2545427`, data lock `aias-3-0-data-locked` at `9b1bd3b4`; class A; a candidate composite reported and not adopted) → Grounding Paper A (v1.13, gate MARGINAL) → Paper B (v1.22, GB MARGINAL at `c0b92d2d`) → AIAS 4.0 release pre-registration (`aias-4-0-prereg-r1`, locked, never run) → v1.34 (one redesign, G\*_cite, tested once on t₆) → this plan.

### 1.2 Three records this plan sits between

**v1.34 §6 (the consequence clause), read at v1.34 r3 (`4f5d5a16`).** PASS: "G\*_cite becomes eligible for AIAS 4.0 under its calibration pre-registration", which "runs under a new AIAS 4.0 calibration pre-registration (P8)"; before any calibration that combines Grounding with another part, that part's separability from the frozen G\*_cite values is computed on the same units under the single-estimate bands, and a FALSIFIED result turns the PASS into FAIL. FAIL, MARGINAL or UNDETERMINED: Grounding is closed as a separate part, reported beside Presence, with no further redesign. NOT RUN: nothing closes. The same section fixes the timing: this plan must lock before t₆'s answers exist, and if it can't lock by Thu 2027-02-11, 6 pm CT, it locks after GR is known and says so in its header.

**The locked AIAS 4.0 release pre-registration, read at `c7322d9c`.** It registers a release with Grounding as G\*_t4 (three providers, retrieved set, t₄ week), conditional on v1.22's GB = PASS. GB read MARGINAL, so by its MQ_Gate it is not run (Entry 2). Its machinery is the template for this plan: the calibration grid (§4.3 there), constraints K1_4 to K3_4 (§4.4), the "reported, not adopted" default (§4.6), the Preview-style joint test (§5.2), the wording rules W1 to W11 (§6.3), the reproduction tolerances R1 and the output-field rules R3 (§2.1). This plan reuses a rule only where §2 to §6 below restate it. Nothing in the locked file changes.

**AIAS 3.0's release, read at `aias-3-0-data-locked`.** Its score set is P, C\* and Cov\* for 112 units, in `osf/aias_3_0/outputs/aias_3_0_profile.csv` (SHA-256 `4dfbc915a229ef3a43313577dd111999c28252385d8db50e2f849e09d7fb77af`). Its calibration found a candidate composite and did not adopt it (`composite.adopted` false). This plan carries that score set unchanged.

### 1.3 What t₆ gives this plan (t₆ r5, branch `t6-prep-r2`, text at `52cd05fd`, read-only)

*Note (r5).* This section is re-read against t₆'s locked text on this plan's lock day (the check of slot (a) in §9); nothing in the scorer depends on it.

t₆ repeats t₅'s design three months after t₄: 142 probes, the five omnibus registries (112 brand units), the series panel with Gemini 4 Carbon in Google's slot (labelled "model changed (Google slot)"), 786 calls in blocks 1 to 7 plus 180 extra-arm calls in block 4x, last. Google's search-on calls are not made (decision R2-D, 2026-12-12), so the search-on answers that G\*_cite reads come from two models, Claude Fable 5.2 and GPT-6 Astra. t₆ collects no Coverage. Window: first call not before Fri 2027-02-12 06:00 UTC, no request after 2027-02-15 05:59:59 UTC. Its availability record of 2027-02-11 and its start-of-collection check record every tag on origin that matches `refs/tags/v1.34-prereg-r*`. Both are record only: t₆ collects on schedule whether v1.34's tag is on origin or not (t₆ r5 §1.2 item 6, decision D1). Every t₆ clause quoted here carries **[VERIFY AT LOCK]** against t₆'s locked text.

### 1.4 Readings settled by the pre-registrant's decisions of 2026-12-12, 14:20 CT

1. **Release numbers (decision 1).** The roadmap's release rule (decision of Thu 2026-11-12, 6:57 am) reads "releases follow the parts actually measured: AIAS 3.0 = the next part that passes its gate, AIAS 4.0 = the second", and the programme constitution binds the version number to the measurement surface. r0 wrote a three-component AIAS 4.0 for every outcome but PASS. That reading came from an instruction given for the draft, and the pre-registrant had not decided it. It conflicted with the rule above, because an AIAS 4.0 without Grounding adds no measured part. The pre-registrant settled it at 14:20 CT on 2026-12-12: the name AIAS 4.0 is kept for the next part that passes its gate, so on any outcome other than PASS there is no AIAS 4.0 release. §4 is written that way and r0's three-component release is removed.
2. **Two AIAS 4.0 documents.** The locked `aias-4-0-prereg-r1` and this plan share a name and nothing else. The locked one reads G\*_t4 and v1.22's GB and is never run. This plan reads G\*_cite,t₆ and v1.34's GR. The release record (§6) names which one governs, so no reader mixes them.
3. **Waves.** AIAS 3.0's scores are from the t₄ week. G\*_cite is from t₆, three months later. The profile therefore pairs two waves for every unit, and Coverage is cross-time in any design because t₆ collects none. The within-wave legs (G\*_cite against P and C\* at t₆) are v1.34's, and they are carried as issued (§3.1).

---

## §2 What "eligible" turns into: the admission rule

Everything in this section is fixed before t₆ exists. It runs only if v1.34's GR is PASS and the pre-calibration check of §3.2 does not turn it into FAIL. Under any other result, §4 applies and nothing in §2 and §3 is computed.

### 2.1 Trigger (E1)

The scorer reads GR from v1.34's Stage 1 output (`osf/methodology/v1_34/stage1/stage1_v1_34.json`, from `STAGE1_DIR` and `STAGE1_NAME` of v1.34's config at `4f5d5a16`, read with `git show` at the commit given by `--v134-ref`, §6.2; the path and file name are **[VERIFY AT LOCK]** against v1.34's locked config). The keys read are `GR`, `status`, `labels`, `prereg_tag`, `score_v1_34_sha256`, `units_sha256`, `stage0_timing.t6_first_call`, `results.rated_t6`, `results.HG1` and `results.HG2` (two legs each, S1 first, then S0) and, if it has legs, `results.HG4`. v1.34 also writes its own NOT RUN record (`GR` "NOT RUN", no `results`); that file is read as NOT RUN, together with its labels and its Stage 1 commit. NOT RUN is read only from that record. A missing Stage 1 file is never read as NOT RUN: the scorer refuses (decision D2 of 16:42 CT). Every other document must carry `units_sha256`, the SHA-256 of the per-unit table's bytes, and it must equal the table's hash (decision D4); v1.34 writes the table first and records its SHA-256 in the key (v1.34 §9.1, r3 amendment). Only the word PASS admits Grounding. v1.34's own rules already read "one provider" as MARGINAL (its §3.6), so a PASS that reaches this plan can carry only these labels, printed beside every Grounding number: "model changed", "reduced panel", "P6 arm" and, if Stage 0 ran late, "Stage 0 late". "Reduced panel" is on every primary result (v1.34 r3 B2 and t₆'s R2-D: no Google search-on call, so S1 rests on the Anthropic and OpenAI models). A Stage 1 file that reads PASS and carries "one provider" contradicts v1.34 §3.6, and the scorer refuses it. A label changes no rule below. v1.34's RUN records also carry `lock_reading`; a record whose `lock_reading.result` is not "in time" contradicts v1.34 §10, and the scorer refuses it (MQ_Gate).

### 2.2 The Grounding score (E2): G\*_cite,t₆, frozen

| Item | Rule |
|---|---|
| Definition | v1.34 §2.2, imported unchanged: G\*_cite = 100 · o_b / c_b over the search-on (S1) category answers of the brand's category in t₆, all runs pooled, on the Anthropic and OpenAI models only. c_b counts answers that name the brand and carry at least one cited URL that resolves to a class other than `unresolved`; o_b counts those whose resolved cited domains include a domain in the brand's own-domain list D_b. |
| Source of the values | v1.34 r3's Stage 1 per-unit table, `osf/methodology/v1_34/stage1/stage1_units_v1_34.csv` (v1.34 §9.1): 112 units; columns `substrate, unit, G_star_cite, c_b, o_b, rated, P_S0, P_S1, Cstar_S0, Cstar_S1`; `unit` is `<substrate>\|<registry id>` (`v19\|Sennheiser`, `v20\|A.1`, `v23\|S01`). The scorer reads it with `git show` at the commit given by `--v134-ref` (§6.2), logs its blob and SHA-256, passes it through the schema guard (§3.2, PG1), checks its SHA-256 against the Stage 1 document's `units_sha256` (a document without the key, or with another hash, refuses), and recomputes no Grounding value. The pooled answers include the P6 arm's when it ran (v1.34 B3); the table is written after they are pooled, so this plan reads them already inside G\*_cite and the "P6 arm" label. §14 item O1 lists what is still open. |
| Scale | 0 to 100, as computed. No rescaling, no standardising, no rank transform in the score. Ranks appear only inside ρ_w. |
| Direction | Higher means a larger share of a brand's cited sources, in answers that name it, sit on its own website. 100 means every cited source in every such answer is the brand's own. Higher is not "better": it describes where an answer rests. PG1's check that G\*_cite equals 100 · o_b / c_b on every rated unit is the orientation check, made before any statistic (as v0.64's G3 asserts R\*'s). |
| Rated | iff c_b is at least 6 and the brand has a D_b (the table's `rated` flag, which PG1 checks against c_b and the value). The five defunct automotive brands have no D_b and are never rated. |
| Units | The 112 brand units of the five omnibus registries (v0.19 16; v0.20 to v0.23 24 each), keyed as AIAS 3.0's profile keys them (substrate, `coder_key` of v1.13's `brand_domains_v1_13.csv`). No unit added, dropped or renamed. |
| Display | Full precision stored; one decimal shown. |

### 2.3 The profile (E3): four scores side by side

For each of the 112 units, one row with: P, C\* and Cov\* exactly as AIAS 3.0 released them (values from its profile file at the data-lock commit, read and hash-checked, never recomputed; P defined for all 112, C\* rated for 70, Cov\* rated for 51), and G\*_cite,t₆ with its c_b, o_b and rated flag. The columns carry their waves: three from the t₄ week, one from t₆. Descriptive columns of the t₆ re-measurement of P and C\* sit beside them and enter nothing (§9, decision 2). They are the table's `P_S0`, `P_S1`, `Cstar_S0` and `Cstar_S1`, which v1.34's scorer computes from t₆'s coded tables (B1), S0 on every model with a search-off answer and S1 on the Anthropic and OpenAI models. All four are carried, because v1.34's primary legs HG1 and HG2 read both conditions and a verdict needs both; this plan picks neither as a headline, and none enters a statistic here except through PG2, which recomputes both conditions' legs.

There is no AIAS headline number. Presence stays the anchor of the profile (P is defined for every unit), and no part is weighted, ranked or averaged into another in the profile.

### 2.4 Combination rule (E4): none adopted

AIAS 2.0 and AIAS 3.0 each looked for a combined score and adopted none. This plan does the same, in two steps.

1. **Weight.** Grounding gets no weight. The profile has none to give.
2. **Calibration table (a declared calibration; it tests no hypothesis).** Two candidates are computed once and printed whatever the outcome: **ADD4** (the mean of the rated scores among P, C\*, Cov\*, G\*_cite; P is always present) and **MOD4** (P · Π over C\*, Cov\*, G\*_cite of (0.5 + 0.5 · X/100), with factor 0.5 for a part not rated). They are the two composite forms of the locked AIAS 4.0 text (§4.3 there), with every score as released: Cov\* as AIAS 3.0 released it (its unadopted SHRINK variant is not a released score), and G\*_cite at FLOOR only (c_b at least 6). v1.34 r3's table carries c_b and o_b, so a SHRINK variant could now be built, but it is not a released score and decision 3 fixes ADD4 and MOD4 only. A candidate passes if it meets all three constraints of §3.3. A candidate that passes is reported as a candidate and is not adopted, for AIAS 3.0's reason and the locked AIAS 4.0 text's (§4.6 there): Coverage has no second wave, so no candidate that contains it can be confirmed on re-measured data.

**ADD3 comparison and the ADD4 caveat (decision D1, 16:42 CT).** E5, ADD4, MOD4 and D-Z stay as locked. Beside them the table prints ADD3, the mean of the rated scores among the three released parts (P, C\*, Cov\*), with K2_4 and K3_4 computed on it exactly as for the other candidates and with ρ_w(ADD4, ADD3). K1_4 concerns Grounding and does not apply to ADD3. ADD3 is a comparison row: it is never a candidate, never adopted and never changes the outcome. The fixed caveat is printed in the table JSON, in the release record and beside every ADD4 figure (the primary, D-S and D-Z): "ADD4 averages the parts each brand is rated on, each on its own 0 to 100 scale. Grounding sits far lower on its scale than the other parts, so a brand rated on Grounding scores lower than an unrated brand with the same other scores. The same average without Grounding [passes / doesn't pass] these constraints." The slot reads "passes" when the ADD3 of the same analysis set meets K2_4 and K3_4, and "doesn't pass" otherwise; the scorer fills it from the computed result.

MOD4 gives a rated zero and a NOT RATED part the same factor, 0.5, because 0.5 + 0.5 · 0/100 = 0.5. That is declared here so that nobody reads it as a finding. MOD4 is expected to fail K2_4 whatever Grounding shows, because its factor stays between 0.5 and 0.64 at the values seen so far, so a MOD4 failure says nothing about Grounding.

### 2.5 Missing data (E5)

- **NOT RATED** is never imputed and never shown as zero. The row says "not rated" with the reason: no own domain (no D_b; v1.34's table leaves o_b blank), no answer with a resolved cited source (c_b of 0), or fewer than six cited answers (c_b from 1 to 5).
- **A rated zero is a value.** It shows as 0.0 and counts in every statistic.
- In ADD4 a NOT RATED part drops out of the mean. In MOD4 it takes factor 0.5 (§2.4).
- A statistic needs 30 units, 5 units in each category it uses and 3 categories (R5 of the locked AIAS 4.0 text); below that the value is printed, labelled "below the floor, descriptive", and the reading is UNDETERMINED.
- Expected rated count: the archive shows 41 units rated at t₄ and 44 at t₅ on the two providers (v1.34 §1.5). The plan sets no minimum of its own, because v1.34's gate already needs 30 rated units for a PASS.

### 2.6 Name and wording (E6)

The part is called "Grounding" in prose, defined at first use as "the share of the sources an AI answer cites for a brand that sit on the brand's own website", and written G\*_cite in tables. It is never called G\*, which is v1.13's retrieved-set score and a different estimand (v1.34 §2.4). Wording rules W5 to W9 of the locked AIAS 4.0 text carry over: Grounding is a "released component", never "validated"; no unregistered statistic stands in a confirmatory sentence; sensitivities and descriptives never change a row of §4. First prominent mentions carry ™ after "Third System" and "AIAS", once per document.

---

## §3 The pre-calibration check and the calibration table

### 3.1 What is carried, and what is computed here

v1.34 already tests G\*_cite against the t₆ values of Presence (HG1, both conditions), Consistency (HG2, both conditions) and Coverage (HG4, downgrade only). Those results are carried as issued, printed beside this plan's rows, and never recomputed with other settings. A PASS needs HG1 and HG2 CONFIRMED and HG4 not FALSIFIED, so the within-wave pairs cannot be FALSIFIED in a PASS.

### 3.2 The pre-calibration check (PCC): the clause of v1.16 §8

v1.16 §8 and v1.34 §6 require, before any calibration that combines Grounding with another part, that part's ρ_w with the frozen Grounding values on the same units, read against the single-estimate bands. This plan computes it on the release profile, which is the pairing the calibration uses.

| Leg | x | y | Notes |
|---|---|---|---|
| PCC1 | G\*_cite,t₆ (frozen) | P, AIAS 3.0 profile | cross-wave (t₆ and t₄ week) |
| PCC2 | G\*_cite,t₆ (frozen) | C\*, AIAS 3.0 profile | cross-wave |
| PCC3 | G\*_cite,t₆ (frozen) | Cov\*, AIAS 3.0 profile | cross-time, as HG4 is |

Statistic: ρ_w of v1.13 (`rho_w`, `sep_leg`, imported by git blob `7ac062d998fb7f3c3c38d8138af7bab041b2ab58`, SHA-256 `fee2e5530030730ca964bb080840db4ca3b66b68b8c1d1ae3bb988dbd17a8641`): within-category average ranks centred on each category's mean rank, Pearson over the pooled centred ranks, categories with fewer than 5 units in the pair dropped. The PCC uses v1.13's floors, as v1.34's own legs do (30 units, 5 per category); the three-category floor of §2.5 applies to D-J and the descriptives, not to the PCC. Units: pairwise complete. Bands (v1.10's single-estimate bands as v1.13 reads them): CONFIRMED |ρ_w| at most 0.30; FALSIFIED |ρ_w| of 0.50 or more with at least 30 units; MARGINAL between; UNDETERMINED below 30 units. No permutation draw, no bootstrap draw, no seed: the verdict reads the band and the floor only. v1.34's seed 134006 belongs to its t₄ to t₆ descriptive retest, and this plan uses none of v1.34's seeds.

**PCC3 and HG4.** PCC3 reproduces HG4 when v1.34 records HG4 legs (PG2 checks that they match), so on a PASS only PCC1 and PCC2 can turn the PASS into FAIL. PCC3 can be FALSIFIED only if v1.34 has no HG4 legs.

**PCC rule.** If any of PCC1 to PCC3 is FALSIFIED, the PASS turns into FAIL for this plan and the FAIL row of §4 applies (v1.34 §6, "the next row applies"). Any other reading leaves the PASS in place, and every leg is printed with its label and n. A leg below the floor is UNDETERMINED and changes nothing.

**Parity gates (before any PCC statistic; any failure refuses and is logged first).**

- **PG1.** The per-unit table passes the schema guard (every column of §2.2 present; exactly 112 units; each unit key equal to its substrate column plus a registry id that v1.13's `brand_domains_v1_13.csv` maps to a unit of AIAS 3.0's profile; no duplicate; rated flag 0 or 1; every rated unit with a value; no non-numeric value), and it reproduces v1.34's Stage 1 rated count (`results.rated_t6`) and every unit's rated flag (c_b at least 6 with a value). G\*_cite equals 100 · o_b / c_b within 10⁻⁹. A failure refuses and is logged.
- **PG2.** v1.34's HG1 and HG2 legs (S1 first, then S0) and HG4 if Stage 1 has it, recomputed from the table's G\*_cite and comparator columns (HG4: AIAS 3.0's released Cov\*) with `sep_leg`, equal Stage 1's n and equal its ρ_w within 5 × 10⁻⁵ plus 10⁻¹², each leg matched by its `condition` field (S1, S0, Cov\*). The tolerance is the rounding of v1.34's JSON, which writes ρ_w to four decimals (`_leg_brief`); the values are compared as written and never after rounding, because two values 10⁻¹⁶ apart can round differently; the 10⁻⁹ tolerance of the locked AIAS 4.0 text (R1) applies to the per-unit values of PG1.
- **PG3.** AIAS 3.0's profile file equals its SHA-256; its Cov\* equals v1.12's `cov_star_N3` for the 51 rated units within 10⁻⁹ (as AIAS 3.0's MQ_Parity did); 112 keys join 1:1 with v1.13's `coder_key` map.

### 3.3 The calibration table (declared; reported whatever it reads)

Candidates ADD4 and MOD4 (§2.4). Constraints, from the locked AIAS 4.0 text §4.4, each on the release profile:

- **K1_4 (separation).** |ρ_w(G\*_cite, P)|, |ρ_w(G\*_cite, C\*)| and |ρ_w(G\*_cite, Cov\*)| each at most 0.50 (these are PCC1 to PCC3; the value is read once; a leg with no value fails K1_4, and a leg below the floor is read at its value and printed with its label).
- **K2_4 (adds information).** |ρ_w(A, P)| at most 0.95 over all 112 units, where A is the candidate's score.
- **K3_4 (no windfall).** The mean of A over units with one or two N3 search-off recall mentions at t₄, minus its mean over units with none, is at most the same difference in P plus 5 points. Mention counts: column `t4_mentions_N3_S0` of v1.12's unit table at `949be61` (SHA-256 `06b7875042ee5f5c17676cab604a9d58ffd1a15102f1edc5d5f075bfd16e97b0`).

- **ADD3 comparison (D1).** K2_4 and K3_4 of the three-part average, and ρ_w(ADD4, ADD3), over the same analysis set, with the fixed caveat of §2.4 beside ADD4. ADD3 is not a candidate and does not enter the outcome.

Outcome: **NO COMPOSITE** (no candidate meets all three), or **CANDIDATE COMPOSITE** (one or both do), each "not adopted". Fixed sentences (from the locked AIAS 4.0 text, W1):

- NO COMPOSITE: "No combination of the four scores both adds information to Presence and keeps each part separate, so AIAS 4.0 reports four scores side by side."
- CANDIDATE COMPOSITE: "One combined score ([candidate]) passed the calibration's constraints on the release profile (three t₄-week scores and Grounding from t₆); it is reported as a candidate and is not adopted until a wave that re-measures every part confirms it." (The locked text's sentence said "on one wave of answers"; this profile pairs two waves, so the words are changed here.)
- TWO CANDIDATES: "Two combined scores (ADD4 and MOD4) passed the calibration's constraints on the release profile (three t₄-week scores and Grounding from t₆); they are reported as candidates and are not adopted until a wave that re-measures every part confirms them."

Output fields name the candidate they describe (R3 of the locked text): `composite.selected` is always null (the plan selects nothing, and the candidates that pass are listed in `passing_candidates`), and the smallest |ρ_w(A, P)| of the two candidates is printed as `composite.min_abs_rho_A_P` with its candidate named. No field is called `best`. With two candidates there is no selection rule and no tie order.

### 3.4 Descriptives (no verdict, no class)

D-J (decision 5): the joint statistic of the locked AIAS 4.0 text §5.2 (G\*_cite's centred ranks regressed on those of P, C\* and Cov\*, R²_adj and R_adj) on the units rated on all four, computed and printed with n, categories and the floor reading; no band is read and no class follows. D-S: S-COI, PCC and the calibration table without the brands of the declared relationships of §11 (six units: Denon and the five agency brands, matched by the registry's display name), printed beside the primary. D-W: v1.34's within-wave legs as issued. D-P: P and C\* as re-measured at t₆ (the four comparator columns of the table) beside the released columns, with t₆'s labels. D-Z (added at r2, §7.2): the mass of G\*_cite at exactly zero and what it does to ADD4 and MOD4, with the calibration repeated with rated zeros read as NOT RATED; descriptive, changes no bar and no row.

---

## §4 What happens on every v1.34 outcome

Read GR from v1.34's Stage 1 output (E1) and apply exactly one row. The row is chosen mechanically, before any chart or text, and written to the release record (§6). AIAS 4.0 is released on the first row only (§9, decision 1).

### 4.1 The rows

| GR (v1.34 §5) | This plan runs | Grounding | AIAS 4.0 | Where the record goes |
|---|---|---|---|---|
| **PASS** and PCC not FALSIFIED | §2 and §3 | admitted as the fourth component, as G\*_cite,t₆, with v1.34's labels | **released**: Presence, Consistency, Coverage and Grounding side by side; calibration table reported, not adopted | the AIAS 4.0 paper, report and website entry: the v1.34 verdicts, the PCC legs, the calibration table, the labels, the limits of §10 |
| **PASS** and any PCC leg FALSIFIED | PCC (§3.2) only, then stops | closed as a separate part (v1.34 §6, FAIL row) | **no AIAS 4.0 release**; AIAS 3.0 stays the current version | t₆'s own paper (the re-measurement); v1.34's paper (the closure, naming the PCC leg that turned the PASS, with v1.34's PASS and every statistic) |
| **MARGINAL** | nothing about Grounding | closed as a separate part; reported beside Presence; G\* and G\*_cite remain descriptions | **no AIAS 4.0 release**; AIAS 3.0 stays the current version | t₆'s own paper (the re-measurement); v1.34's paper (the v1.34 verdicts and labels, with the prominence of a pass, v1.16 §8 wording) |
| **FAIL** | as MARGINAL | as MARGINAL | as MARGINAL | as MARGINAL |
| **UNDETERMINED** | as MARGINAL | as MARGINAL (v1.34 §6: a floor shortfall at t₆ is a result) | as MARGINAL | as MARGINAL, with the cause (floor, MQ5, empty provider slots, or a Stage 1 refusal or lock slip recorded by v1.34 under its §10) |
| **NOT RUN** (t₆ never collected: v1.34's own NOT RUN record) | nothing | "not tested"; nothing closes (v1.34 §6) | **no AIAS 4.0 release**; nothing is released | t₆'s own paper if t₆ ran; v1.34's paper carries the NOT RUN record with its date, and the pre-registrant decides what follows for Grounding |

If v1.34's Stage 1 file is v1.34's own NOT RUN record, the row is NOT RUN. If it is v1.34's UNDETERMINED record of a Stage 1 refusal or a lock slip (`GR` UNDETERMINED with `status` REFUSED or LOCK SLIP, written by `score_v1_34.py --stage 1 --undetermined`, v1.34 §10), the row is UNDETERMINED. That record has no per-unit table and no `units_sha256`; its `prereg_tag` and `score_v1_34_sha256` are checked as for any document, and a table beside it refuses. A missing Stage 1 file is never read as NOT RUN: the scorer refuses (decision D2). It also refuses a file that cannot be read (invalid JSON, no GR word among the five), and a Stage 1 document whose `prereg_tag` or `score_v1_34_sha256` differs from v1.34's lock, that lacks `units_sha256` (other than the two records just named), or whose `units_sha256` differs from the table's hash (§6.2). A refusal (MQ_Gate) writes nothing.

**A refusal of this plan's own scorer.** The pre-registrant accepted this rule as written on Mon 2026-12-14. A refusal that is fixed by correcting an input that is not a rule, a bar or a function of this plan (a ref or a tag given on the command line, or a file not yet pushed to origin) reruns once, with a DEVIATIONS entry that names the correction. Every refusal is logged with its time and message in `refusals_aias_4_0_calibration.log`, which is committed and pushed. Any other refusal after GR reads PASS (a parity gate, the schema guard, MQ_Row, MQ_Lock, or a label that contradicts v1.34 §3.6) means that Grounding is not admitted: there is no AIAS 4.0 release, AIAS 3.0 stays the current version, nothing closes, v1.34's paper reports the PASS with the refusal and its message, and the pre-registrant decides what follows for Grounding, as for NOT RUN. No rule, bar, band, floor or function of §2 and §3 is changed to obtain a run.

### 4.2 What a non-release row publishes

On every row but the first:

1. **No AIAS 4.0 release.** No AIAS 4.0 paper, report, website entry or version number is produced from this plan. The name AIAS 4.0 is kept for the next part that passes its gate (§9, decision 1).
2. **The t₆ re-measurement** of the released parts is reported in t₆'s own paper, as t₆'s scorer issues it and with its labels. This plan recomputes none of it.
3. **The Grounding record** (the closure, or "not tested") goes in v1.34's paper. A closed Grounding is "reported beside Presence": G\*_cite and G\* are described as descriptions of Presence-adjacent behaviour, with no component status.
4. **AIAS 3.0 stays the current version.** Its profile file and hash are unchanged, and nothing is recomputed. No calibration table is produced (the three-score calibration is AIAS 3.0's, as published).
5. **The scorer's output** on these rows is the inputs record, the checks record, the row record and the release record, with `released` false and `where_recorded` naming the two papers. A PASS turned into FAIL also carries the PCC record. No profile and no table are written.

### 4.3 Fixed sentences (locked before any outcome exists)

- **Four-component headline (first row only).** "On the newest models, AI Availability is measured on four components, Presence, Consistency, Coverage and Grounding, reported side by side. Grounding is the share of the sources an AI answer cites for a brand that sit on the brand's own website. It passed a one-time test on a third wave of answers from two providers. It is a released component, and it isn't validated."
- **Closure statement (v1.34's paper; MARGINAL, FAIL, and UNDETERMINED from a scored test).** "Grounding was tested once on a third wave of answers and didn't pass. It is closed as a separate part and reported beside Presence. AIAS 3.0 stays the current version."
- **Closure without a scored test (v1.34's paper; UNDETERMINED from v1.34's REFUSED or LOCK SLIP record).** The pre-registrant accepted this sentence as written on Mon 2026-12-14. "Grounding's one-time test on a third wave of answers was not scored ([cause], recorded by v1.34), so it reads UNDETERMINED. It is closed as a separate part and reported beside Presence. AIAS 3.0 stays the current version." [cause] is "a Stage 1 refusal" for status REFUSED and "a lock slip" for status LOCK SLIP. The row record carries v1.34's status and the cause.
- **Closure after a PASS (v1.34's paper; PASS turned into FAIL by the PCC).** "Grounding passed its one-time test on a third wave of answers but was tied to [part] on the released scores, so it is closed as a separate part and reported beside Presence. AIAS 3.0 stays the current version." [part] is the part of each FALSIFIED leg: Presence (PCC1), Consistency (PCC2), Coverage (PCC3).
- **Not-run statement (v1.34's paper).** "Grounding was not tested. AIAS 3.0 stays the current version."
- **Labels.** Every Grounding sentence on the first row carries v1.34's labels ("model changed", "reduced panel", "P6 arm", "Stage 0 late") where they apply, and the sentence "Grounding's first gate was MARGINAL and was completed on a redesigned score, tested once on a later wave, by a rule fixed in advance" (the W10 of the locked text, reworded for G\*_cite). The words "validated", "confirmed construct" and "predicts" never appear beside Grounding. The release record of the first row carries the labels and this sentence.
- **Continuity (C4 of the locked AIAS 4.0 text; its W11 and W2).** The release record of the first row carries AIAS 3.0's class, headline and bridge sentence verbatim, as AIAS 3.0 publishes them (its §6.2 and §6.3; its data-locked values file, keys `CLASS`, `HEADLINE` and `CAL_BRIDGE_SENTENCE`). Class: A. Headline (W11): the HEADLINE of class A in AIAS 3.0's table of §6.2, byte for byte (its sentence uses two em dashes, which this text does not reproduce; the config constant holds it). Bridge sentence (W2): "AIAS 3.0 publishes its scores on the newest-models panel. On it, Presence keeps the brand order of AIAS 2.0's panel (ρ = 0.828, n = 112; 0.827 with the apostrophe correction), and Consistency keeps it only partly (ρ = 0.310, n = 73; 0.304 corrected); Consistency levels are not comparable with AIAS 2.0's published values, because the scale's maximum depends on the number of models." Beside it the release prints this note, fixed now. The pre-registrant accepted this note as written on Mon 2026-12-14. The note: "Note (December 15, 2026): under the corrections of December 15, 2026 (scores equal in exact arithmetic share a rank, and a brand name written with a typographic apostrophe counts as named in both waves), the values of record are ρ = 0.827 for Presence (n = 112) and ρ = 0.306 for Consistency (n = 73). Both verdicts are unchanged, so the sentence's wording stands." Source: the AIAS 2.0 addendum of December 15, 2026 (§3 and §5) and its recompute table (`osf/aias_2_0/ADDENDUM_2026-12-15_recompute.csv`, rows F01 and F04, column `combined`: 0.8272 and 0.3057), at **[VERIFY AT LOCK]** the commit where the corrections are posted (today `f46f9fa5`, branch `corrections-2026-12-15`). The note never replaces the quoted sentence, which stays word for word as AIAS 3.0 published it (C4). The sentences are fixed in the config (`W11_CLASS`, `W11_HEADLINE`, `W2_BRIDGE_SENTENCE`) and a test compares them with AIAS 3.0's published values. No other row carries them.
- **Prominence.** A closed Grounding is published at the prominence of a pass inside v1.34's paper: same page, same figure size, same abstract line (v1.16 §8).

---

## §5 Parts held inactive

- **Win rate and Accuracy** are INACTIVE candidate parts, by the pre-registrant's decision of Thu 2026-12-10, 12:05 am CT. This plan names no scale, no rating rule, no leg and no slot for either, computes nothing for either, and never reads a value of either. No pre-calibration check includes them (their legs are INACTIVE and carry no verdict, as v1.34 §4.4 says). If either becomes active, it needs its own gate and its own calibration pre-registration, and nothing here pre-empts it. Their release status is "candidate, inactive".
- **Sentiment** has no locked score on t₆'s answers and is outside this plan, as it is outside the locked AIAS 4.0 text (§1.4 there).
- **Ranking** is reported as part of Presence (v1.16 §8) and has no leg.

---

## §6 Release record

### 6.1 Files

All under `osf/aias_4_0_calibration/` on the release branch, written once each (a run refuses to overwrite). Paths use the repository's own folders.

| File | Content | Written when |
|---|---|---|
| `outputs/aias_4_0_calibration_inputs.json` | every input read: ref, git blob, SHA-256, rows read; GR word and v1.34's Stage 1 commit (the commit that added the Stage 1 JSON, with its time, and the commit that added the table) | before any statistic |
| `outputs/aias_4_0_calibration_checks.json` | MQ and PG records (§6.2) | before any statistic |
| `outputs/aias_4_0_calibration_row.json` | the §4 row applied, with GR, labels, PCC status and where the record goes | after the PCC record |
| `outputs/aias_4_0_calibration_profile.csv` | 112 rows; P, C\*, Cov\* (t₄ week), G\*_cite,t₆, c_b, o_b, rated flag and reason, t₆'s P and C\* as descriptive columns (first row only) | after the row |
| `outputs/aias_4_0_calibration_pcc.json` | PCC1 to PCC3 (every PASS), before the row is chosen | after the checks |
| `outputs/aias_4_0_calibration_table.json` | ADD4 and MOD4, K1_4 to K3_4, the ADD3 comparison and the ADD4 caveat (D1), outcome, W1 sentence, D-J, D-S, D-W, D-Z (first row only; D-P is in the profile) | after the profile |
| `outputs/aias_4_0_release_record.json` | the row, `released`, the fixed sentence, the ADD4 caveat and the ADD3 comparison (first row only), where the record goes, every file above with SHA-256, the time and the commit | last |
| `anchor/DEVIATIONS.md` | Entry 0 (ex ante), then dated entries | at the lock, then as needed |

On the first row, the release paper, the Third System brand-format report and the website entry are built from `papers/aias_4_0/` and `reports/` under the programme's ship sequence (CLAUDE.md, step order and website update). The existing pre-build there reads G\*_t4 and the locked text's placeholders and must be retargeted (§14, O3, a post-lock step). On every other row nothing is built from this plan: t₆'s paper and v1.34's paper carry the records of §4.2.

### 6.2 Checks before release (each halts unless marked)

| Id | Check | Coded or manual |
|---|---|---|
| MQ_Lock | this plan's tag on origin; the anchor names the tag's commit; every file the manifest lists equals its line as a git object at the tag, so a DEVIATIONS entry written after the lock does not count against it; the v1.34 tag on the command line is the pinned tag and names the pinned commit, and `--v134-ref` descends from it | coded (halts); t₆'s tags are checked by hand on release day |
| MQ_Gate | GR read from v1.34's Stage 1 file at `--v134-ref` (a commit on origin that descends from v1.34's lock tag); the document's `prereg_tag` equals the tag and its `score_v1_34_sha256` equals v1.34's lock manifest at the tag; refuses any Grounding statistic unless GR is PASS; a missing or unreadable file refuses, and NOT RUN is read only from v1.34's own NOT RUN record (decision D2, §4.1); every other document must carry `units_sha256` equal to the table's SHA-256 (decision D4), except v1.34's UNDETERMINED record of a refusal or a lock slip (`status` REFUSED or LOCK SLIP), which has no table and routes to the UNDETERMINED row (§4.1); each Stage 1 file is committed exactly once after v1.34's lock tag, and a second version of either refuses; a `lock_reading` whose result is not "in time" refuses (v1.34 §10) | coded |
| MQ_Inputs | every input read with `git show` at its commit; ref, blob and SHA-256 of both v1.34 files logged in the inputs record; the other inputs equal the pins of §12 | coded |
| MQ_Join | 112 keys join 1:1 across AIAS 3.0's profile, v1.13's `coder_key` map and the table | coded (PG1, PG3) |
| PG1 to PG3 | §3.2 | coded |
| MQ_Blind | this plan's tag date precedes `stage0_timing.t6_first_call` of v1.34's Stage 1 document; otherwise the plan is labelled "registered after GR" (§8.2) and a DEVIATIONS entry records it (does not halt); not computed when v1.34's record carries no `stage0_timing` (NOT RUN, REFUSED, LOCK SLIP) | coded (records) |
| MQ_Concurrent | no acquisition script is running (the process-list scan of R4 of the locked text) | coded (records; does not halt) |
| MQ_Row | the row applied equals the row of a hand-copied table of §4.1 (`ROWS_TABLE`) and never the routing code's own | coded |
| MQ_Labels | every Stage 1 label is one of the five v1.34 uses; an unknown label is flagged in the checks record | coded (flag) |
| MQ_Wording | the voice check (book voice v1.4) gives 0 HARD findings on every public text, outside quoted source text; the employer is named only in the conflict-of-interest declaration; no local path, no internal process name and no private name in any file of the upload set (r0 to r3 keep their original wording in git history) | manual |
| MQ_Visual | page-by-page visual layout inspection of the rendered report before commit, tag or deposit (CLAUDE.md, pre-flight discipline) | manual |
| MQ_Version | AIAS 4.0 appears as a release only on the first row (§9, decision 1); every other row's record says "no AIAS 4.0 release" and "AIAS 3.0 stays the current version" | coded (the release record) |

Every run from the command line makes the checks above. The tests and the dry run call the scorer's functions directly and skip MQ_Lock, MQ_Blind and MQ_Concurrent.

---

## §7 Calibration checks computed now from archived data (SEEN)

**What was run.** `prereg/seen_checks/seen_checks_aias_4_0_calibration.py` (SHA-256 `ad1ddb2b9bbf6593473b41128b30095051ddb00e291a9e460488cb4cd2704be7`) wrote `seen_checks_aias_4_0_calibration_out.json` (SHA-256 `7bed7f52ab95b4fdfa3fe559543099d9e18b75a8713eca3c44ff62c6d0ff46e6`; a second run reproduced it byte for byte). It makes no model call, no network call and no random draw (no permutation, no bootstrap, so no seed). Inputs, each pinned and hash-checked by the script before use: v1.13's scorer (blob `7ac062d9…`, SHA-256 `fee2e553…8641`, for `rho_w` and `sep_leg`); AIAS 3.0's profile at `9b1bd3b4`; v1.34's Stage 0 rehearsal file at `96c8d040` (per-unit G\*_cite at t₅ on the two providers; SHA-256 `6ff56755…4832`); v1.13's `brand_domains_v1_13.csv` (blob `1143a404…`, for the unit keys). The script's own docstring cites r0's numbering ("section 9") for the declared-seen rules, which are in §7 now; it is left as it was because its SHA-256 is pinned above.

**Declared seen.** These values were computed before this text was fixed. They come from t₅, the wave that v1.34 has already seen (v1.34 §1.5 declares the same data seen), and no bar, band, floor or constraint in §2 to §6 was set or changed because of them. They are descriptive and never enter a row of §4. Git cannot show the order of events inside r0: its text and the seen output were committed together (14:15 CT), and the nine decisions of 14:20 CT were taken with the values of this table available. The pin for this table stays at `96c8d040`; v1.34 r3 regenerated its Stage 0 rehearsal JSON afterwards, and that regenerated file is not the one read here.

| Check | Result (t₅ values on two providers; profile scores from the t₄ week) |
|---|---|
| D1 Units rated on G\*_cite,t₅ | 44 of 112 (v0.19 9, v0.20 9, v0.21 11, v0.22 5, v0.23 10). Reproduces v1.34 §1.5's 44. |
| D1 Share of rated units at zero | 0.636 (28 of 44), the figure of v1.34's MQ5 (limit 0.80) |
| D1 Spread of G\*_cite,t₅ among rated units | min 0.0, quartiles 0.0 / 0.0 / 7.2, max 28.6, mean 5.0, SD 7.9; c_b among rated: min 6, median 13.5, max 32 |
| D2 Spread of the released scores, same units | P (n 112): mean 51.0, SD 19.0. C\* (n 70): mean 91.7, SD 9.3. Cov\* (n 51): mean 23.0, SD 8.7, max 50. |
| D3 ρ_w, G\*_cite,t₅ against P (AIAS 3.0) | 0.151 on 44 units in 5 categories (band reading: CONFIRMED) |
| D3 ρ_w against C\* | 0.088 on 43 units (CONFIRMED) |
| D3 ρ_w against Cov\* | −0.389 on 30 units in 4 categories (v0.22 dropped, 4 units; MARGINAL). Reproduces v1.34 §1.5's HG4-type value, −0.389 on 30. |
| D4 Units rated on all four scores | 34 (v0.19 9, v0.20 6, v0.21 8, v0.22 4, v0.23 7); 30 after v0.22 drops under the 5-unit rule; the 30-unit floor is met by exactly that margin |

**What the plan takes from these, and what it doesn't.**

- The structure of E4 (side by side, no weight, composite reported and not adopted) was fixed from the precedent of AIAS 2.0 and 3.0 and the locked AIAS 4.0 text before D2 was computed. D2 shows that Grounding sits far lower on its scale than the other parts (mean 5.0 against 51.0 for Presence). Its spread barely moves a mean, but its level moves ADD4 a lot, as §7.2 shows, which is a reason the calibration table is a report and not a release rule. It changes no choice.
- D4 shows the four-score overlap sitting at the floor, so the joint statistic (D-J) is a descriptive here and not a test with bands. That was the plan's choice before D4 was computed, and the pre-registrant confirmed it (§9, decision 5).
- D3 shows the Coverage leg is the one nearest a band edge, at the floor in n. At t₆ it can read UNDETERMINED or MARGINAL, and neither moves a PASS. Only FALSIFIED does (§3.2), and when v1.34 records HG4 legs only PCC1 and PCC2 can.
- No t₄ per-unit G\*_cite exists in the archive in a file (v1.34's L3 output holds aggregates); the t₄ values were not recomputed here.

### 7.2 End-to-end run on v1.34 r3's rehearsal table (SEEN, added at r2; D-S corrected at r3)

**What was run.** The scorer of §12 ran its whole PASS path on v1.34 r3's rehearsal copy of the t₅ per-unit table (`osf/methodology/v1_34/prereg/stage0_rehearsal/stage0_t5_units_v1_34.csv` at `4f5d5a16`, SHA-256 `55eabb5bb63dc26a226cc01e687b54aefe61f8efb6fba108c02e0e3272a117dc`, 112 rows, 44 rated), read as if it were t₆'s, with a Stage 1 document built from the table by the scorer's own functions and a PASS label. It makes no model call and no draw. The t₅ table is the wave v1.34 declares seen, so the values below are declared seen too, and no bar, band or floor was set or changed because of them. The test classes `SchemaGuard`, `RehearsalEndToEnd` and `R3Mechanics` run it and pin the numbers.

| Reading | Result |
|---|---|
| Schema guard, PG1, PG2, PG3 | all pass; rated 44 of 112; G\*_cite equals 100 · o_b / c_b |
| G\*_cite among rated units | 28 of 44 at exactly zero (0.636); maximum 28.6; mean 5.0 |
| PCC1 to PCC3 | 0.151 (44 units, CONFIRMED); 0.088 (43, CONFIRMED); −0.389 (30, MARGINAL): the values of §7.1, as they must be, since they use the same G\*_cite |
| ADD4, all 112 units | mean 46.1, SD 13.8, quartiles 33.3 / 46.6 / 53.6; the same mean without G\*_cite is 52.4 |
| MOD4, all 112 units | mean 12.7, SD 8.2; 12.3 without G\*_cite |
| ρ_w(A, P) and K1_4 to K3_4 | ADD4 0.684, passes all three. MOD4 0.965, fails K2_4 (the bar is 0.95) |
| Outcome | CANDIDATE COMPOSITE (ADD4), reported and not adopted |
| ADD3 comparison (added at r3, part b; seen after the run) | ρ_w(ADD3, P) 0.813 on 112 units; K2_4 met; K3_4 met (windfall difference of ADD3 2.092 against 1.745 for P, so the bar 6.745 holds); ρ_w(ADD4, ADD3) 0.851. The caveat's slot reads "passes" |
| ADD3 in D-S and D-Z | D-S (106 units): ρ_w(ADD3, P) 0.828, K2_4 and K3_4 met, ρ_w(ADD4, ADD3) 0.839. D-Z: ADD3 does not use G\*_cite, so it equals the primary; ρ_w(ADD4, ADD3) 0.938 with rated zeros read as NOT RATED |
| D-S (six units left out, 106 analysed) | CANDIDATE COMPOSITE (ADD4, ρ_w 0.698, K1_4 to K3_4 met). PCC3 is −0.424 on 29 units, below the floor, and is read at its value as K1_4 says. MOD4 0.967, fails K2_4 |
| D-J, R_adj | 0.232 on 30 units in 4 categories (R²_adj 0.054); descriptive |

**Correction (r3).** r2 printed "NO COMPOSITE" for D-S and called the candidate outcome fragile to the six units. That was a code artifact. K2_4 compared the number of units with 112 and D-S has 106 by design, so K2_4 was false for every candidate in every world and D-S could never pass. The scorer now compares n with the analysis set. D-S gives the same outcome as the primary, and the fragility finding is withdrawn.

**What the mass at zero does.** Nothing breaks. ρ_w uses average ranks, so 28 tied values carry no error, and every statistic computes. Three effects are worth a reader's attention.

1. **ADD4 treats a rated zero as a value, as E5 says, and the score is thin.** With G\*_cite entering, a unit rated at zero loses 18.1 points of ADD4 on average (28 units), a unit rated above zero loses 12.8 (16 units), and a not-rated unit loses none (68 units). A brand that was rated and sat at the floor therefore ranks below an otherwise identical brand with no rating. This follows from E5 and from the scale mismatch D2 showed (G\*_cite's mean is 5.0 against P's 51.0). It is the declared rule working as written, and the plan keeps it.
2. **MOD4 barely moves with G\*_cite.** A zero and a not-rated part both give factor 0.5 (§2.4), and the largest rated value, 28.6, gives 0.64. MOD4 sits at ρ_w 0.965 with Presence and fails K2_4 on this wave. This is the effect §7.1 foresaw, and §2.4 now says it ex ante.
3. **D-S agrees with the primary.** With the six declared-relationship units left out, the calibration reads the same outcome. Its Coverage leg falls to 29 units, below the floor.

**Does it distort a rule?** It distorts no bar and changes no row. The row depends on GR and the PCC, and the PCC reads ranks. The one place a reader could be misled is effect 1, so D-Z is added as a descriptive: it prints the zero share, the shift above and the calibration with rated zeros read as NOT RATED (K1_4 as in the primary). On this table that variant gives the same outcome, CANDIDATE COMPOSITE, with ADD4 at ρ_w 0.736. D-Z has no verdict and no class and changes no bar and no row. The rule of E5 ("a rated zero is a value") is unchanged.

### 7.3 Rule text and checks written after a seen value

| Item | Written | After which value | Effect on the t₅ readings |
|---|---|---|---|
| The K1_4 sentence on a leg with no value or below the floor | r1 | PCC3 at exactly 30 units | none |
| D-Z, the zero-mass descriptive | r2 | §7.2 | none on any row |
| D-S matched by the registry's display name (six units, not five) | r2 | §7.2 | code brought to the declared six |
| D-S compares n with its analysis set | r3 | §7.2 (the review found the artifact) | D-S now agrees with the primary |
| PG2 tolerance, the schema guard, the refusal of a PASS labelled "one provider" | r2 | none; driven by v1.34's file format and rules | none |
| The MOD4 ex-ante sentence and the CANDIDATE sentence's wording | r3 | §7.2 | none; both fixed before t₆ |
| The ADD3 comparison row (K2_4, K3_4 and ρ_w(ADD4, ADD3) on the three released parts) | r3, part b | §7.2 and a probe by an independent reviewer showing ADD3 at ρ_w 0.813 with K2_4 and K3_4 met | none on any row; ADD3 is not a candidate and enters no outcome. Added after the t₅ rehearsal was seen; the values are in §7.2 |
| The fixed ADD4 caveat and its run-time slot | r3, part b | the same review (ADD4 puts a rated zero below an unrated brand, §7.2 effect 1) | none on any row; wording only, fixed before t₆. Added after the t₅ rehearsal was seen |

---

## §8 Order of events, lock order and the lock-after-GR fallback

### 8.1 Lock order

1. **t₆ locks first** (its locking revision, on the pre-registrant's explicit go with no open item, t₆ r5 decision D3; tag `v0.47-prereg-rN` on `v0.47`, the number provisional). v1.34 and this plan pin t₆'s locked text and tag.
2. **v1.34 locks second** (tag `v1.34-prereg-rN`, N the revision that locks; target the week of Mon 2027-01-11; its lock follows v0.64 §10, and its locking commit pins t₆'s tag names and puts t₆'s locked text in its manifest, v1.34 §14). t₆ records v1.34's tag and never waits for it: its availability record of 2027-02-11 (field `v1_34_prereg`) and its start-of-collection check list every tag on origin that matches `refs/tags/v1.34-prereg-r*` (t₆ r5 §1.2 item 6, decision D1). v1.34's lock-slip rule reads that check (v1.34 §10), and a slip gives v1.34's UNDETERMINED record with status LOCK SLIP (§4.1).
3. **This plan locks third** (tag `aias-4-0-calibration-prereg-r1`, the first revision to lock under that tag name; target the week of Mon 2027-01-18 (§9, decision 8), after v1.34's tag exists, because §12 pins v1.34's tag, its config and its Stage 1 file name).

All three before Fri 2027-02-12 06:00 UTC (= midnight at the end of Thu 2027-02-11, CT; t₆'s earliest first call). The lock steps of this plan start no later than Thu 2027-02-11, 6 pm CT. Each lock needs the pre-registrant's explicit go and no open item, and none locks by the passing of time.

### 8.2 If this plan cannot lock by 2027-02-11, 6 pm CT (the fallback; decided 2026-12-12, 8:38 am CT)

v1.34 runs as locked and GR stays unchanged. This plan then locks after GR is known and says so in its header ("registered after GR; blind to its own outcome, not blind to GR"). The consequences, fixed now:

- GR is an input to this plan, so the plan was never blind to it. What stays blind is every output of §2 and §3: the profile with Grounding, the PCC legs, the calibration table. None may exist before the lock (MQ_Blind).
- If GR is not PASS when the lock happens, only §4 and §5 to §6 matter, and the lock is a record: no release follows and no Grounding statistic is computed.
- The rules of §2 and §3 are the ones in this text, locked unchanged. The fallback allows a lock after GR and forbids changing a rule because GR is known. If a rule changes, the plan says so in a DEVIATIONS entry with its reason and does not use "pre-registered" for that rule.

### 8.3 After the lock

| Step | What | Date (planning figures; the first two are fixed by t₆) |
|---|---|---|
| 1 | t₆ availability record, including v1.34's tag | Thu 2027-02-11 |
| 2 | t₆ first call not before; window closes | Fri 2027-02-12 06:00 UTC; Mon 2027-02-15 05:59:59 UTC |
| 3 | t₆ acquisition-locked tag, coding, scoring | after the window |
| 4 | v1.34 Stage 1 (GR issued) | after t₆'s scored commit is on origin |
| 5 | this plan's single run (checks, row, profile, PCC, table) | right after GR, one run per file |
| 6 | on the first row only: release paper, report, website entry, deposit | after the run and the visual pre-flight; no date fixed (§9, decision 9) |

OSF project `ec6wh` turns read-only on 2027-02-19; outputs written after that go to the programme's Zenodo route (v1.34 §14; **[VERIFY AT LOCK]** the live registration once, as v1.34 does).

---

## §9 Decisions of the pre-registrant

The nine choices of r0 were put to the pre-registrant, who decided them on Sat 2026-12-12, 14:20 CT ("Ok"). Each is recorded below as decided, with its date and time, and in `anchor/pablo_decision_aias_4_0_calibration.json` (same format as v1.34's `pablo_decision_grounding_redesign.json`).

Decisions already taken and carried: the one-redesign rule and the consequence clause (2026-12-10, 12:03 am CT); Win rate and Accuracy INACTIVE (2026-12-10, 12:05 am CT); lock after GR if this plan can't lock by 2027-02-11 (2026-12-12, 8:38 am CT); Google's grounded answers not analysed (v1.34 D2); no automatic lock (v0.64 §11 item 3).

**Decisions of 2026-12-12, 14:20 CT.**

1. **Name and release (decision 1, 2026-12-12, 14:20 CT).** Keep the AIAS 4.0 name for the next part that passes its gate. On any outcome other than PASS (including a PASS turned into FAIL by a FALSIFIED pre-calibration leg) there is no AIAS 4.0 release: the t₆ re-measurement is reported in t₆'s own paper, the Grounding closure or "not tested" record goes in v1.34's paper, and AIAS 3.0 stays the current version. (§1.4, §4.)
2. **Profile (decision 2, 2026-12-12, 14:20 CT).** AIAS 3.0's released P, C\* and Cov\* plus G\*_cite,t₆, with t₆'s re-measured P and C\* as descriptive columns. (§2.3.)
3. **Combination (decision 3, 2026-12-12, 14:20 CT).** ADD4 and MOD4 are computed and reported; neither is adopted. (§2.4, §3.3.)
4. **Scale display (decision 4, 2026-12-12, 14:20 CT).** Raw values only: 0 to 100 as computed, with no percentile column. (§2.2.)
5. **Joint statistic (decision 5, 2026-12-12, 14:20 CT).** R_adj is a descriptive, with no bands. (§3.4.)
6. **NOT RUN (decision 6, 2026-12-12, 14:20 CT).** Nothing is released; Grounding is "not tested". (§4.1.)
7. **Predictive leg (decision 7, 2026-12-12, 14:20 CT).** No predictive leg for Grounding. (§1.1.)
8. **Lock timing (decision 8, 2026-12-12, 14:20 CT).** Lock target the week of 2027-01-18, before 2027-02-12; the fallback of 2026-12-12, 8:38 am stands (§8.2).
9. **Release date (decision 9, 2026-12-12, 14:20 CT).** No release date is fixed. (§8.3.)

**Decisions of 2026-12-12, 16:42 CT (the four calibration defaults).**

10. **ADD3 and the caveat (decision D1, 2026-12-12, 16:42 CT).** E5, ADD4, MOD4 and D-Z stay as locked. An ADD3 comparison row is added (K2_4 and K3_4 on P, C\*, Cov\*, and ρ_w(ADD4, ADD3)), and the fixed caveat of §2.4 is printed in the table JSON, in the release record and beside every ADD4 figure, its slot filled at run time from the computed ADD3 result. Both additions were made after the t₅ rehearsal was seen (§7.3). (§2.4, §3.3, §7.2.)
11. **Missing Stage 1 file (decision D2, 2026-12-12, 16:42 CT).** A missing Stage 1 file refuses. NOT RUN is read only from v1.34's own NOT RUN record. The switch `MISSING_STAGE1_READS_NOT_RUN` is removed from the config. (§2.1, §4.1, §6.2.)
12. **Post-lock steps (decision D3, 2026-12-12, 16:42 CT).** O1's run-time checks and O3 are post-lock steps and no longer count as open items at the lock. O4 is handed over to t₆, whose r5 §1.1 now lists this plan. (§12, §14.)
13. **units_sha256 (decision D4, 2026-12-12, 16:42 CT).** v1.34 adds `units_sha256` to its Stage 1 JSON and writes the table first. The scorer always requires the key and refuses a document without it or with a different hash. The switch `REQUIRE_UNITS_SHA` is removed from the config. (§2.1, §2.2, §6.2.)

**[VERIFY AT LOCK] slots (kept to the minimum).** (a) t₆'s locked tag, text and record fields, against §1.3; (b) v1.34's locked tag name and the commit it names, set in the config and given on the command line, and v1.34's config, and that the Stage 1 keys (including `units_sha256`) and table columns of §2.1 are as v1.34's locked scorer writes them. The Stage 1 commit and the table's SHA-256 can't be known at the lock, so they are checked at run time (§6.2); (c) the deposit route and live registration (§8.3); (d) the AI-use statement, byte for byte against v1.22 Paper B's final (§11). Vendor terms are carried by v1.34's lock-day record and are not repeated here.

---

## §10 Limitations

1. **Two waves in one profile.** Three scores are from the t₄ week and Grounding from t₆, three months and a changed Google slot later. Every pairing is cross-wave, and Coverage is cross-time in any design.
2. **Two providers.** G\*_cite rests on the Anthropic and OpenAI models. A model-specific citing habit moves it more than it moved the three-provider G\*. Google's grounded answers are not analysed (v1.34 §3.3).
3. **A thin score.** At t₅, 64% of rated units sat at zero, the rated maximum was 28.6, and 44 of 112 units were rated (§7). The profile shows many "not rated" and many zeros, and the report says so beside the figure.
4. **Small overlap.** The four-score overlap sat at the 30-unit floor at t₅ (§7). The joint statistic is a descriptive and the PCC legs may read UNDETERMINED.
5. **No behavioural validity.** A PASS makes G\*_cite eligible. It doesn't establish validity against an outcome (v1.34 §13 item 7).
6. **The calibration is a report.** Coverage has no second wave, so no composite is adopted, and the table is read as a description of one wave.
7. **Chosen after seeing data.** v1.34's redesign was chosen after t₄ and t₅ were seen (v1.34 §13 item 9). This plan's own rules were written before t₆ and after §7's t₅ values were computed; §7 says what it did and didn't take from them.
8. **Search tools and vendor terms change.** The vendor-terms record is v1.34's, taken at its lock.
9. **Bands without p-values.** The PCC reads effect-size bands and floors only. A leg near a band edge at about 30 units is a noisy reading, and the report prints n beside it.

---

## §11 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America, and the employment is disclosed here and nowhere else in this document. This plan selects no brands and makes no collection. It reads the registries fixed in v0.19 to v0.23, and each carries its source-phase handling forward unchanged. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work. Acquisition, coding and scoring are automated against locked registries, and this plan locks before any t₆ answer exists unless the fallback of §8.2 applies, in which case its header says so. The relationships, conformed to the source records:

- **Headphones (v0.19).** AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary (Harman, AKG's owner, became a Samsung subsidiary in March 2017; the deal was agreed in November 2016). Source: v0.19 pre-registration §2.3 and Declaration; Entry 1 of the deviations section of the v0.19 paper (§5). Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Sources: the Declaration of interest of the December 2026 revision of the v0.19 paper, quoted word for word; HARMAN press release, Business Wire, September 23, 2025.
- **Automotive (v0.22).** Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment). They were characterized as non-competitive with no brand-level overlap, and no operational restriction on registry composition was imposed. Source: v0.22's locked Declarations; v0.22 DEVIATIONS Entry 0, Part B. The screen of v0.62 DEVIATIONS Entry 0, Part F, found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' USD 16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Source: v0.62 DEVIATIONS Entry 0, Parts F and G, in the wording of v1.26 §10 and the v1.22 Paper B final.
- **Agency work.** The same screen found agency work by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency, for five registry brands: Chevrolet, BMW, Bentley, Jack Daniel's and Eucerin. These are agency relationships with no ownership tie. Agency accounts change and are not fully public, so the screen is not exhaustive.

All of these brands stay in every primary analysis as locked. The sensitivity D-S (§3.4) leaves out six units: Denon and the five agency-tie brands.

**Model developers.** Samsung Electronics has commercial relationships with, or has been reported in talks with, the developers of the models in the panel, as recorded in v0.64 §9 with its sources: Google (Gemini in Galaxy devices; Google, February 25, 2026, https://blog.google/products-and-platforms/platforms/android/samsung-unpacked-2026/), OpenAI (a letter of intent of October 1, 2025 that names Samsung Electronics as a strategic memory partner; Samsung Newsroom, https://news.samsung.com/global/samsung-and-openai-announce-strategic-partnership-to-accelerate-advancements-in-global-ai-infrastructure) and Anthropic (reported foundry talks, July 2026; SamMobile, July 4, 2026, citing The Information, https://www.sammobile.com/2026/07/04/samsung-talks-make-2nm-ai-chips-anthropic-meta/). The author has no role in any of these relationships.

**Financial interests.** Apart from the employment declared above, at the lock the author holds no shares, paid position or patent in any entity whose interests the results could affect. He plans to form a company, Third System, that would offer paid brand diagnostics based on the AIAS measure from 2027; if it is formed before this plan's results are published, the report will declare it. A PASS adds a part to the measure that company would sell, and the author declares that interest. The consequence clause of v1.34 §6 and this plan's rules were fixed before t₆'s answers exist for that reason. **[VERIFY AT LOCK]**: confirm this paragraph, or declare the Third System company instead if it exists by then.

**Funding.** Self-funded.

**Ethics.** Not applicable; no human subjects. This plan makes no model call, collects no data and contacts no seller, brand or person.

**Vendor terms.** The Gemini API Additional Terms, section "Grounding with Google Search" (effective 2026-03-23), are the reason Google's grounded answers are not analysed in v1.34, so they are not analysed here. The terms of the Anthropic and OpenAI search tools are recorded at v1.34's lock (`osf/methodology/v1_34/prereg/vendor_terms_v1_34.txt`, a lock condition of that study). This plan fetches no vendor page.

**Use of AI tools.** *[Carried verbatim from v1.22 Paper B final at lock; the lock-day check compares the text byte for byte.]* **[VERIFY AT LOCK]** During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

---

## §12 Lock procedure and files

The lock follows v0.64-prereg-r3 §10 and v1.34 §14. It starts only on the pre-registrant's explicit go with no open item. The post-lock steps of §14 (O1's run-time checks and O3) are not open items for this purpose (decision D3). No clause locks the plan by the passing of time.

**Files that must exist and be committed before the tag.**

1. This file at its final revision, with the header changed from "r6 DRAFT" (or the revision then current) to the locked revision. Earlier revisions (r0 to r5) are left out of the manifest and the upload set, which records them as `# upload_excluded` lines; they stay in git history.
2. `scripts/score_aias_4_0_calibration.py` (the single scorer), `scripts/config_aias_4_0_calibration.py` (every threshold, pin, file name, label and fixed sentence in one place, no logic), `scripts/world_aias_4_0_calibration.py` and `scripts/dryrun_aias_4_0_calibration.py` (synthetic worlds and the dry run), `scripts/dependencies_aias_4_0_calibration.txt` and `scripts/tests/test_aias_4_0_calibration.py`. All are built (r1) and updated to v1.34 r3's table (r2). At r6 the tests number 87 and all pass. They include the reproduction of §7.1's seen checks (to four decimals, and to 1e-9 against the committed seen output), the routing table over all five GR words with the PASS turned into FAIL case and the refusals (a missing Stage 1 file, a missing, absent or differing `units_sha256`), the ADD4, MOD4, ADD3 and R_adj arithmetic and the caveat in the table, the record and the descriptives, the pins, the manifest checks, the schema guard (missing column, 111 units, unit key off the registry or off its substrate, duplicate, bad flag, rated without a value, non-numeric), the end-to-end run on the rehearsal table (§7.2), and the dry run. The scorer imports no random generator and draws nothing.
3. A dry run on twelve synthetic worlds, each with its expected row written before the run (`EXPECTED` in `dryrun_aias_4_0_calibration.py`): PASS (released, seven files); PASS turned into FAIL by PCC1 (no release, five files); MARGINAL, FAIL, UNDETERMINED, and NOT RUN as v1.34's own record (no release, four files each); a missing Stage 1 file, a PASS without `units_sha256` and a PASS with another hash (refused, no file each); an unreadable Stage 1 file (refused, no file); a PASS carrying "one provider" (refused, no file); and a per-unit table whose rated count differs from Stage 1's by one (refused at PG1, inputs and checks records only). At r6 all twelve match, and the record is `prereg/dry_run/dryrun_aias_4_0_calibration.json`. The worlds write v1.34 r3's table schema and a Stage 1 document in v1.34's shape (ρ_w rounded to four decimals); the unit keys come from AIAS 3.0's released profile and every Grounding value, t₆ value and Stage 1 value is synthetic. A test checks that the row the scorer applies equals the row the text selects (MQ_Row). The dry run is repeated on v1.34's official Stage 1 table once it exists (§14, O1).
4. `prereg/seen_checks/` (script and output of §7, present at r0) and `anchor/DEVIATIONS.md` Entry 0.
5. A pins record listing, for every input, its ref, git blob and SHA-256 (below).
6. `scripts/lock_manifest_aias_4_0_calibration.py` and `scripts/write_anchor_aias_4_0_calibration.py` (modelled on v1.34's and v0.64's; built at r1, unchanged at r2), with `--check` and a check of the upload folder: no design notes, no vendor-page copies, no held-study name, no local user-folder path, no key-like string.
7. `anchor/pablo_decision_aias_4_0_calibration.json` with the dated decisions of §9 (present with `lock_go` null, as v1.34's record has only `lock_go`; the lock-day go is added at the lock).
8. `prereg/LOCK_MANIFEST_aias_4_0_calibration.sha256` listing every file above with its SHA-256.
9. The lock-day check. `lock_manifest_aias_4_0_calibration.py` refuses to write the manifest while `V134_PREREG_TAG`, `V134_LOCK_COMMIT` or `T6_LOCK_TAG` is unset, while the pinned tag names another commit, while the text before §16 still carries its draft status, while a lock-day verification mark is left in the text, or while the decision record holds no lock-day go.

**Pins (hashed in the manifest as frozen inputs).**

| Input | Ref | Pin |
|---|---|---|
| v1.13 scorer | blob `7ac062d998fb7f3c3c38d8138af7bab041b2ab58` | SHA-256 `fee2e5530030730ca964bb080840db4ca3b66b68b8c1d1ae3bb988dbd17a8641` |
| v1.13 `brand_domains_v1_13.csv` | blob `1143a404b00861a215ae848a164d3066658ceccc` | SHA-256 `38198fdfa92ccff58dbba3fcc2e06930310a8df55d5933c9ca6d77646f9a855a` |
| AIAS 3.0 profile | tag `aias-3-0-data-locked`, commit `9b1bd3b4c15374bfb5fa7e6cd07260197aa857e2` | SHA-256 `4dfbc915a229ef3a43313577dd111999c28252385d8db50e2f849e09d7fb77af` |
| v1.12 unit table | commit `949be61` | SHA-256 `06b7875042ee5f5c17676cab604a9d58ffd1a15102f1edc5d5f075bfd16e97b0` |
| v1.34 pre-registration, config, scorer and lock manifest | tag `v1.34-prereg-rN` **[VERIFY AT LOCK]**, and the commit it names, both set in the config (`V134_PREREG_TAG`, `V134_LOCK_COMMIT`) | the SHA-256 of each of the four files as a git object at that commit, written as `frozen_input` lines of this plan's manifest; the scorer refuses a `--v134-tag` other than the pinned tag, or a tag that names another commit (the scorer's SHA-256 is also compared with the Stage 1 document's `score_v1_34_sha256` at run time) |
| v1.34 Stage 1 JSON and per-unit table | `--v134-ref` at run time | ref, blob and SHA-256 logged in the inputs record; no lock-time pin exists because the files are written after t₆; the JSON's `units_sha256` must equal the table's SHA-256 |
| v1.34 r3 rehearsal copy of the t₅ per-unit table (test fixture only) | commit `4f5d5a16` | SHA-256 `55eabb5bb63dc26a226cc01e687b54aefe61f8efb6fba108c02e0e3272a117dc` |
| v1.34 Stage 0 rehearsal JSON (seen-check input only) | commit `96c8d040` | SHA-256 `6ff567525fc66f22bc408236864014c9f6de48626f1de94efe823ab763754832` |
| t₆ pre-registration | t₆'s lock tag `v0.47-prereg-rN` **[VERIFY AT LOCK]**, set in the config (`T6_LOCK_TAG`) | the SHA-256 of t₆'s locked text at that tag, a `frozen_input` line of this plan's manifest. t₆'s scored commit is not pinned: it does not exist at the lock, and this plan reads no t₆ file |

**Order** (v0.64 §10 and v1.34 §14). Pins checked; scorer, tests and dry run passed; the lock-day go recorded in the decision record; manifest written and `--check` passing; commit; tag `aias-4-0-calibration-prereg-r1`; push of branch and tag; anchor written (it refuses unless the tag is on origin) and committed and pushed; `--check-upload` on the upload folder, a staging copy of the files the manifest lists and the anchor file, without r0 to r4 (the scan refuses an earlier revision and an internal process name); deposit uploaded, with a go for each upload, and checked against the manifest file by file; deposit hashes recorded. Deposit route: OSF `ec6wh` until it turns read-only on 2027-02-19 (v1.34 §14), the registration confirmed on the day. Both v1.34 commits pinned in §7 (`96c8d040`, `4f5d5a16`) are v1.34 draft commits; the lock-day check confirms both are ancestors of `v1.34-prereg-rN`. No model call runs at any step.

## §13 Deviations

After the lock, a change to any rule, band, floor, pin or clause needs a new revision of this file and a new explicit go. A change made after t₆'s first call is a deviation recorded in `anchor/DEVIATIONS.md` with its date, its reason and its effect on each row. Nothing is restarted by the passing of time, and a deviation never changes a result already computed. A published correction gets a corrections-log row the same day (as the locked AIAS 4.0 text, §14).

## §14 Open items and conflicts

**Open items.**

- **O1. Per-unit values from v1.34.** Settled in form at r2. v1.34 r3 §9.1 specifies the table (`stage1/stage1_units_v1_34.csv`, `stage0/stage0_t5_units_v1_34.csv`; columns `substrate, unit, G_star_cite, c_b, o_b, rated, P_S0, P_S1, Cstar_S0, Cstar_S1`), and the scorer reads exactly that, behind a schema guard. The official tables do not exist yet (Stage 1 runs after t₆); only the rehearsal copy of the t₅ table does, and r2 ran end to end on it. **Post-lock steps (decision D3):** the run-time checks that v1.34's locked tag, its Stage 1 keys (including `units_sha256`) and its column list (`UNIT_TABLE_COLUMNS`) are as the scorer reads them, and the repeat of the dry run on v1.34's official table once it exists. If a column or key changes, the config and reader are edited in one revision and the dry run is repeated. These steps do not count as open items at the lock.
- **O2. Scorer, tests, dry run and manifest tools.** Closed at r1 (§12 items 2, 3 and 6).
- **O3. The release pre-build** in `papers/aias_4_0/` reads G\*_t4 and the locked text's keys. It must be retargeted to this plan's outputs, and its draft-source guard re-pointed at this tag. A post-lock step (decision D3): needed only on the first row of §4.1, done at release time. Nothing under `papers/aias_4_0/` is touched here.
- **O8. The four decisions of 2026-12-12, 16:42 CT.** Taken and recorded (§9, items 10 to 13): ADD3 and the caveat (D1), the refusal on a missing Stage 1 file (D2), the post-lock steps (D3) and `units_sha256` (D4). Closed at r3, part b. The two config switches they were waiting on are removed.

- **O9. Continuity sentences.** Closed by the rule of §4.3: the first-row release carries AIAS 3.0's class, headline (W11) and bridge sentence (W2) verbatim, because C4 of the locked AIAS 4.0 text carries them unchanged. The bridge sentence is quoted in §4.3 and the headline is cited there by its source, because it holds two em dashes; both are fixed in the config. The dated note of §4.3 sits beside the bridge sentence.
- **O4. t₆'s dependents table.** Closed: t₆ r5 §1.1 lists this plan as a dependent that reads v1.34's Stage 1 table and no t₆ table (decision D3 handed the item to t₆). Nothing here changes t₆.
- **O5, O6, O7.** Closed by decisions 1, 7 and 9 (§9): the release name, no predictive leg, no release date.

**Conflicts and tensions with other records.**

1. **The numbering rule.** Resolved by decision 1 (§9): the name AIAS 4.0 is kept for the next part that passes its gate, and no non-PASS outcome releases an AIAS 4.0. Logged in the change log (§16).
2. **The locked AIAS 4.0 text.** It reads G\*_t4 on three providers in one week, and its calibration selects by a t₅ retest that includes Coverage held fixed. This plan reads G\*_cite,t₆ on two providers across waves and has no selection step. The locked text stays unrun and unchanged; the two never run together.
3. **v1.34's Stage 1 output** lacked per-unit values until v1.34 r3 §9.1. Resolved at r2 in form (O1). Since v1.34's r3 amendment its Stage 1 document records `units_sha256` (v1.34 §9.1), and this plan requires it (decision D4).
4. **t₆ r3.** Search-on comparators at t₆ come from two models, and t₆ collects no Coverage; both are consistent with this plan, which carries v1.34's legs as issued and treats Coverage as cross-time.
5. **Storage.** OSF `ec6wh` turns read-only on 2027-02-19, so every output written after that day uses the Zenodo route (§8.3).

---

## §15 What was read (repository records only; refs at the time of reading)

v1.34 pre-registration at `96c8d040` (branch `grounding-redesign-prereg`, tip at 12:17 CT on 2026-12-12; whole file, with §1.5, §3.6, §4.4, §5, §6, §9, §14 and §16 read for this plan), its decision record and its scorer's Stage 0 and Stage 1 code; t₆'s pre-registration r3 at `c62d5292` (branch `t6-prep-r2`; header, §1.1, §1.2, §2.1, §4.2, §4.5, §8) and r2 at `d4aca911`; the locked AIAS 4.0 pre-registration (tag `aias-4-0-prereg-r1`, commit `fffb9f86`; read at `c7322d9c`, whole file) and its DEVIATIONS Entries 0 to 2; AIAS 3.0's profile and calibration output at `aias-3-0-data-locked`; v1.16 §8 at `v1.16-prereg-r1` (`5afa7d6c`); v0.64 at `v0.64-prereg-r3` (`c5583f1b`, whole file); the programme constitution (`program-docs:CLAUDE.md`, "Version-numbering discipline", build and lock rules) and the roadmap's "Release names" note. For r1 also: v1.34's `config_v1_34.py`, `lock_manifest_v1_34.py` and `write_anchor_v1_34.py` and its Stage 1 code at the same commit (as models for the config, the lock tools and the reader), and a re-fetch of v1.34's branch. For r2: v1.34 r3 at `4f5d5a16` (pre-registration, config and scorer, with §3.2, §3.6, §6, §9.1, §9.2, §14 and §20 read; the rehearsal per-unit table). For r5: v1.34 §10 (the REFUSED and LOCK SLIP records) at `379ccd74` and `47f5ed90`; t₆ r5 §1.1, §1.2 item 6 and decisions D1 and D3 at `52cd05fd`; the v0.19 Declaration of the December 2026 revision, v0.62 DEVIATIONS Entry 0 Parts F and G, v1.26 §10 and the v1.22 Paper B final for the conflict-of-interest wording. No t₆ answer exists and none was read. No model was called, nothing was spent, and nothing was tagged, deposited or published.

## §16 Change log

- **r0** (2026-12-12, branch `aias-4-0-calibration-prereg`). First draft. Seen checks of §7 added with their script and output. Kept unedited in this folder for lineage.
- **r1** (2026-12-12, same branch). The pre-registrant decided the nine choices of r0 at 14:20 CT on 2026-12-12 (§9, `anchor/pablo_decision_aias_4_0_calibration.json`). Changes: (1) Conflict 1, the numbering rule against a three-component AIAS 4.0, is resolved: the name AIAS 4.0 is kept for the next part that passes its gate, and every outcome but PASS (a PASS turned into FAIL included) is "no AIAS 4.0 release", with the t₆ re-measurement in t₆'s paper, the Grounding record in v1.34's paper and AIAS 3.0 current. §0, §1.4, §4 (rows, §4.2, §4.3), §6, §8, §9, §12 and §14 rewritten for this, and r0's three-component release removed. (2) A correction: r0 described the three-component release as following an instruction given for the draft. That instruction was given for the draft, and the pre-registrant had not decided it. Every such attribution is removed. (3) The Stage 1 path of §2.1 is corrected to `osf/methodology/v1_34/stage1/stage1_v1_34.json` (from v1.34's config). (4) The order of outputs of §6.1 changes so that the PCC record precedes the row (the row depends on it), and a Stage 1 file that exists but cannot be read now refuses, where r0 read it as NOT RUN (a missing file still reads NOT RUN). (5) K1_4 gets one sentence on a leg with no value. (6) Built: config, scorer, world builder, dry run, tests (30, all pass), lock manifest tool with `--check` and `--check-upload`, anchor writer, dependencies file, decision record. (7) O1 restated with the expected per-unit schema and a lock-day check; O2, O5, O6 and O7 closed; O3 left open for release time. No locked file is changed.

- **r2** (2026-12-12, same branch). Reads v1.34 r3's per-unit table (head `4f5d5a16`; the pre-registrant's earlier approval covers this step). Changes: (1) the placeholder per-unit file and its columns are replaced everywhere (text, config, scorer, tests) by `stage1/stage1_units_v1_34.csv` and v1.34's real columns (`unit` for the key; `Cstar_S0` and `Cstar_S1` for C\*); the comparator columns are carried as descriptive and none is picked, because v1.34's primaries HG1 and HG2 read both conditions (§2.3). (2) A schema guard stops on a missing column, a unit count other than 112, or a unit key off the registry (PG1, §3.2). (3) PG2's tolerance for v1.34's Stage 1 legs is 5 × 10⁻⁵ with equal n, where r1 had 10⁻⁹: v1.34's JSON rounds ρ_w to four decimals, so 10⁻⁹ could never hold. The per-unit values keep 10⁻⁹. This is a correction to a check and changes no bar. (4) A PASS carrying "one provider" is refused, and v1.34's own NOT RUN record reads as NOT RUN. (5) The label set follows r3: "reduced panel" on every result, "Stage 0 late" added. (6) The v1.34 tag is `v1.34-prereg-rN` (the revision that locks) and the lock order follows v1.34 r3 B4. (7) The SHRINK sentence of §2.4 is updated: v1.34's table carries c_b and o_b, but decision 3 still fixes ADD4 and MOD4. (8) Zero mass (§7.2): the scorer was run end to end on the rehearsal table. Nothing breaks; ADD4 penalises a rated zero by 18.1 points on average against 0 for a not-rated unit. No bar or rule is changed. D-Z is added as a descriptive (zero share, the shift, and the calibration with rated zeros read as NOT RATED), which gives the same outcome on this table, and is proposed for the pre-registrant's confirmation. (9) A defect fixed: D-S matched brands by the profile's name, which missed Jack Daniel's (the v0.23 profile names units by their coder keys). It now matches the registry's display name and leaves out six units. (10) The decision record gains `lock_go` null, following v1.34's `lock_go` key. (11) Rebuilt: 49 tests, a ten-world dry run, all pass. No locked file is changed; v1.34's branch was only read.

- **r3, part a** (2026-12-12; same branch). Applies the items of an independent review of r2 that need no decision from the pre-registrant. Changes: (B1) K2_4 now compares n with the analysis set, so D-S can pass; D-S on the rehearsal table reads CANDIDATE COMPOSITE at 106 units, like the primary. r2's statement that the outcome was fragile to the six units was a code artifact and is withdrawn (§7.2). (B2) The scorer requires `--v134-ref`, a commit on origin that descends from v1.34's lock tag, reads both Stage 1 files with `git show` there, logs ref, blob and SHA-256 of both in the inputs record, and checks the Stage 1 document's `prereg_tag` and `score_v1_34_sha256` against v1.34's lock manifest at the tag. The lock-time pin of the table's SHA-256 is dropped (slot (b) rewritten). A missing Stage 1 file still reads NOT RUN (decision pending, O8). (S2) MOD4 ex-ante sentence. (S3) The CANDIDATE sentence names the release profile; a fixed variant covers a PASS turned into FAIL, naming the part. (S4) §0, §7 and DEVIATIONS Entry 0 disclose both seen computations and list each rule text written after a seen value (§7.3). (S5) The decision record keeps only `lock_go`. (S6) The COI paragraph is conformed to v1.34 r3 §16 and CLAUDE.md, with the Denon correction's source and the model-developer sources. (S7) The PCC's floors are written as v1.13's. (S8) Not-rated reasons: o_b stays blank for a unit with no own domain, and the reasons follow. (S9) PG2's tolerance is written as 5 × 10⁻⁵ plus 10⁻¹², legs are matched by condition, and v1.34's own L3 legs pass PG2 (a test). (S10) The lock order follows v0.64 §10 and v1.34 §14. (S11) MQ_Blind, MQ_Concurrent and most of MQ_Lock are coded; t₆'s tags and the wording and visual checks are marked manual; the anchor writer scans every worktree and the refs for t₆ files. (N1 to N10) Text and code tidy-ups: header wording, table row of D-Z, label list, MQ_Row against a hand-copied table, unused constants removed and unknown labels flagged, non-integer counts and profile-spelled keys refused, `composite.selected` described as always null, v1.34 seeds listed as unused, ancestor check for the two v1.34 draft pins. (N11) Internal process names are removed from this text; r0, r1 and r2 are left out of the manifest and the upload set (`# upload_excluded` lines) and stay in git history. (N13) §0 shortened. Held for the pre-registrant: the ADD3 row and fixed caveat, the missing-file refusal, the reclassification of O1 and O3, and any reliance on `units_sha256` (all in O8, with config slots). 66 tests, a ten-world dry run, all pass.

**Reference.** None cited beyond the programme's own records.

- **r3, part b** (2026-12-12; same branch). Applies the four calibration defaults the pre-registrant approved at 16:42 CT (§9, items 10 to 13). Changes: (D1) an ADD3 comparison row (K2_4, K3_4 and ρ_w(ADD4, ADD3) on P, C\*, Cov\*) and the fixed ADD4 caveat, printed in the table JSON, in the release record and beside every ADD4 figure, its slot filled from the computed ADD3 result; both were added after the t₅ rehearsal was seen, and §7.2 and §7.3 show the values (ρ_w(ADD3, P) 0.813, K2_4 and K3_4 met, ρ_w(ADD4, ADD3) 0.851). (D2) A missing Stage 1 file refuses; NOT RUN is read only from v1.34's own NOT RUN record; the switch `MISSING_STAGE1_READS_NOT_RUN` is removed; the dry-run world with no file now expects REFUSED. (D3) O1's run-time checks and O3 are post-lock steps and O4 is handed over to t₆'s r4. (D4) `units_sha256` is always required in Stage 1 documents other than the NOT RUN record; a document without it or with another hash refuses; the switch `REQUIRE_UNITS_SHA` is removed; tests use synthetic documents. The fetch of v1.34's files at a ref is split from the run so that provenance stays testable. 70 tests and a twelve-world dry run, all pass.

- **r4** (2026-12-13; same branch). Accepts v1.34's two new UNDETERMINED records, status REFUSED and status LOCK SLIP (v1.34 §10), which carry no per-unit table and no `units_sha256`. Changes: (1) the scorer checks the tag and the scorer hash of such a record and routes it to the UNDETERMINED row; it refuses one that records `units_sha256` or has a table beside it (`V134_NO_TABLE_STATUSES` in the config; one new test, 71 in all). (2) §4.1, the MQ_Gate and MQ_Blind rows, the UNDETERMINED and NOT RUN rows and the lock order (§8.1) are reworded to match, and §8.1 describes t₆'s and v1.34's lock steps without naming a revision of either. (3) A note under §1.3 says it is re-read against t₆'s locked text on the lock day. (4) r3 joins r0 to r2 in the files left out of the upload set. No bar, band, floor or rule of any outcome row other than the new routing is changed, and no seen value is involved. Each item with its line is in `CHANGES_aias_4_0_calibration_r3_to_r4.md`.
- **r5** (2026-12-13; same branch). Applies the final check of r4: five blocking items, six should-fix items and the nits. Changes: (1) §11 is conformed word for word to the source records (the Denon correction with its clause on the one affiliated brand in the registry, "non-competitive" in the Tesla and Hyundai handling, the v0.19 source). (2) v1.34's lock (tag, commit, text, config, scorer, lock manifest) and t₆'s locked text are pinned in the config and the manifest, the scorer refuses a v1.34 tag other than the pinned one, and the manifest tool refuses to write until the lock-day pins are set (§12 item 9). (3) MQ_Lock halts, checks the manifest's files as git objects at the tag, and always runs from the command line; the `--release` switch is removed; MQ_Blind and MQ_Concurrent are tested. (4) Each Stage 1 file must be committed once after v1.34's tag, and the two commits are logged. (5) The fixed sentence for two passing candidates, the output path `composite.min_abs_rho_A_P`, the W10 sentence and the labels in the first row's record are coded. (6) The upload scan refuses an earlier revision and an internal process name; internal process names are removed from this text and the decision record; the upload folder is defined. (7) §1.3, O4 and the t₆ lines follow t₆ r5. (8) Two rules are written at a proposed default and wait for the pre-registrant's go: the consequence of a refusal of this plan's scorer after a PASS (§4.1) and the sentence for a test that was not scored (§4.3, with the status and cause in the row record). Neither is decided. (9) Nits: rounding in §7.2, stale revision markers, the orientation check named, the pins table, the keys read, `lock_reading`, the financial-interests paragraph, §15, the seen-script note, and tests for K1_4, K3_4, the table beside a NOT RUN record and `lock_reading`. (10) The first-row release record carries AIAS 3.0's class, its W11 headline and its W2 bridge sentence verbatim, as C4 of the locked text requires (§4.3, with a test; O9 is closed). (11) A dated note beside W2 gives the values of record from 2026-12-15 (0.827 and 0.306), taken from the AIAS 2.0 addendum's recompute table, which joins the frozen inputs; the note is a proposed default, waiting for the pre-registrant's go, and the sentence itself stays word for word. Two items are left out: dry-run worlds for v1.34's REFUSED and LOCK SLIP records (they would change the committed dry-run record) and the per-brand attributions of the agency bullet (optional). No bar, band, floor or rule of any outcome row is changed, and no seen value is involved. Each item with its line is in `CHANGES_aias_4_0_calibration_r4_to_r5.md`.
- **r6** (2026-12-14; same branch). Records the pre-registrant's decision of Mon 2026-12-14: the three rules that r5 wrote at a proposed default are accepted as proposed (B3, the refusal of this plan's own scorer after a PASS, §4.1; B4, the fixed sentence for a test that was not scored, §4.3; and the dated note beside the bridge sentence, §4.3). The three lock-day verification marks that stood on them are removed; every other mark stays. No wording of B3's rule, B4's sentence or the note changes, and no bar, band, floor or rule of any outcome row is changed. The scorer, the tests (87), the dry run (twelve of twelve), the seen checks and §7.2 are unchanged; r5 joins the earlier revisions left out of the upload set. Each item with its line is in `CHANGES_aias_4_0_calibration_r5_to_r6.md`.

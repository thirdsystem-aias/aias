# AIAS v1.11 Sentiment, Paper B2: a screened human-label validation of the AI sentiment judge

AIAS™ Measurement Program, Third System™. **Status: DRAFT r0 (2026-12-30), not locked.** Written by the runner after Paper B (`v1.11-paperB-prereg-r1`/`r2`) ended INCONCLUSIVE at its human-agreement gate. Nothing in this draft has been run, no rater has been contacted and no money has been spent. Open decisions for the author are in Section 11; nothing is locked until he says so.

| Field | Value |
|---|---|
| Study | Paper B2: people rate the tone of AI answers toward a named brand; their ratings are compared with the v1.11 AI judge, under a screening rule fixed here |
| Parent | Paper B (OSF `ec6wh`, `methodology/v1_11/paperB/`): verdict INCONCLUSIVE, human–human $\alpha$ 0.27 against a 0.667 gate; students 0.42, Prolific raters 0.03; four of ten online raters near random against the judge (Paper B, Section 3.6, non-registered) |
| What changes from Paper B | (1) every rater passes a qualifying test before the paid packet; (2) attention checks inside the packet, with a fixed exclusion rule; (3) three ratings per answer, not two; (4) a sample with more negative and mixed answers; (5) the quality screen runs before any rater is approved and paid |
| What does not change | the judge (J1, Claude Opus 5.5, locked v1.11 outputs), its rules and scale shown word for word, the four questions, the statistics and the 0.667 line |
| Lock | Before the qualifying test opens and before any unit is shown to a rater |

## 1. Question

Do screened, attentive people rate the tone of AI answers toward a brand the same way as each other, and if they do, does the AI judge rate it the way they do?

## 2. Hypotheses and decision rules (as Paper B r1 §2, with the changes marked)

Valence $v \in \{-2, \dots, +2\}$; "Not about this brand" carries no valence; unit score $u = 25(v+2)$. Krippendorff's $\alpha$, ordinal unless stated; 95% percentile bootstrap over units, 2,000 resamples, seed **111027** (new). The tested $\alpha$ code from Paper B is reused unchanged (`analysis/alpha_v1_11_paperB.py`, SHA-256 recorded at the lock).

- **V0 (gate).** $\alpha_{HH} \ge 0.667$ over all units with at least two human valences, at least 200 such units. Otherwise INCONCLUSIVE.
- **V1 (primary).** $\alpha_{JH} \ge 0.667$ and the lower 95% bound of $\Delta = \alpha_{JH} - \alpha_{HH} \ge -0.10$: CONFIRMED; one of the two: MARGINAL; neither: FAILED. **Change:** with three ratings per unit, $\alpha_{JH}$ is computed on pairs (judge valence, one human valence), as in Paper B; a secondary version compares the judge with the unit's median human valence.
- **V2 (bias).** $B$ = mean over units of $u_{J1} - \bar u_{human}$; no bias if the 95% interval lies within $\pm 5$ points. **Change:** reported overall and on the negative-and-mixed stratum (Section 4) separately; the overall figure is the decision.
- **V3 (secondary).** Nominal $\alpha$ on the evaluative flag, threshold 0.667.

Only V1 CONFIRMED with V0 passed removes the "provisional" label from the judge's ratings. Sentiment stays outside the AIAS score in every case (Paper A).

## 3. Raters and screening

**Who.** Raters recruited on Prolific with the Paper B r2 filters (United States, fluent English, approval 95–100%, at least 100 earlier submissions, desktop or laptop), excluding everyone who took part in Paper B. [Open decision 1: whether to add SVA students or other brand-trained raters as a second group.]

**Stage 1: qualifying test (paid, about 8 minutes).** Every applicant reads the guide and rates 10 practice answers that are not in the study sample, written so that each has one clearly correct tone under the guide's rules (two at each scale point, including two clearly negative ones), plus the guide's own rule check ("No judgment" requires a neutral tone). The practice answers and their keys are fixed at the lock. **Pass:** at least 8 of 10 tones correct or within one step, with at most one more than one step away, and no rule break. Only those who pass are invited to Stage 2.

**Stage 2: the labelling packet (paid, about 50 minutes).** As in Paper B, with three attention checks placed at fixed positions: items whose text tells the rater which answer to choose ("For this item, choose −1 · Unfavorable"), worded so that a careful reader cannot miss them.

**Exclusion rule (fixed here, applied before any rater is approved).** A packet is excluded, and on Prolific rejected for failed attention checks, if it fails two or more of the three attention checks. A packet is also excluded, but approved and paid, if it shows any of the following: the same answer to question 1, 2 or 3 on 95% or more of its items; a guide-rule break on 25% or more of items; a completion time under half the median completion time of all packets. These criteria use neither the judge nor the other raters. Excluded packets are replaced from the passed pool until every unit has three ratings or the budget cap is reached.

**Consent and withdrawal** as in Paper B r2 (Prolific text, no names or emails, coded data on OSF, withdrawal by Prolific message until a date set at the lock, labels deleted before analysis).

## 4. Units

400 mention windows from the frozen v1.11 unit table, none of them in Paper B's 518, drawn with seed **111028**:

- **Stratum A, 240 units:** a simple random draw from all judged mention windows (blocks F and E), so the sample looks like the AI answers the score is built on.
- **Stratum N, 160 units:** windows more likely to carry negative or mixed tone, to test the scale's full range. [Open decision 2: how to find them. Option (a): windows that J2 (GPT-6.1 Sol) rated at 0 or below, or marked mixed; this ties the sample to an AI judge, though not the one being tested. Option (b): windows containing words from a fixed list of contrast and criticism terms ("but", "however", "although", "criticized", "complaints", "drawback", "expensive", "recall", "lawsuit" and similar), with the list fixed at the lock. Option (b) does not use any judge and is the runner's recommendation.]

Results are reported for the whole sample (the decision) and per stratum. The AKG/JBL screen of Paper B is repeated on the new draw and any Samsung-group target brand is replaced by the Entry 1 rule before the lock.

## 5. Packets

Three different raters per unit: 400 × 3 = 1,200 labels; 60 items per packet (57 study items + 3 attention checks), so 21 packets at full coverage (1,200 / 57, rounded up). The packet script of Paper B is reused with the triple-coding option and the new seed; every pair of raters shares as few units as possible.

## 6. Procedure

1. Lock: tag `v1.11-paperB2-prereg-r1`, pushed, OSF deposit (this file, qualifying test and key, attention checks, packets, scripts).
2. Qualifying test on Prolific, open until about 40 applicants have passed or 7 days, whichever comes first.
3. Packets to passed raters, one each, as separate Prolific studies excluding each other's participants.
4. Within 7 days of each submission and before approving anyone: run the exclusion rule (Section 3), approve or reject on Prolific, replace excluded packets.
5. After the last packet and the withdrawal date: freeze the label file (SHA-256), then score once.

## 7. Analysis

The Paper B script (`analyze_v1_11_paperB_r2.py`) is reused, with three changes fixed here: three human labels per unit; the stratum column; the median-human version of V1. Secondary analyses as Paper B r1 §11 and r2 §C, plus: agreement among raters who passed Stage 1 with the highest scores (top half) versus the rest, descriptive. Paper B's 518 units and labels are not pooled with B2's.

## 8. Budget (estimate; spending needs the author's yes on the amount)

| Item | Count | Pay each | Subtotal |
|---|---|---|---|
| Qualifying test, about 8 min | ~80 applicants | $1.60 | ~$128 |
| Labelling packet, about 50 min | 21 + up to 4 replacements | $11.62 | ~$244 to $291 |
| Prolific platform fee | about one third of payments | | ~$125 to $140 |
| **Total** | | | **about $500 to $560** |

Pay per packet matches Paper B as run ($11.62). [Open decision 3: the cap.]

## 9. What would count as success

If V0 passes, the human benchmark exists and the judge can be tested against it. If V0 fails again with screened, attentive raters on a sample with the full range of tone, the reading is that tone toward a brand in short AI answers is not a quantity people rate reliably on a five-point scale. The next step would then be a coarser scale (for example favourable / neutral / unfavourable), registered as a new study, not a change to this one.

## 10. Conflict of interest, funding, AI use

As in Paper B's Declarations; the COI screen of the new draw is recorded before the lock. Self-funded; Prolific raters paid by the author. AI-use statement verbatim as in the program's standard.

## 11. Open decisions for the author

1. Raters: Prolific only (screened), or Prolific plus a brand-trained group (SVA students or others)?
2. Stratum N: J2-based selection (a) or a fixed word list (b)? Runner recommends (b).
3. Budget cap: about $500 to $560 as estimated, or a different figure.
4. Timing: run in January, or after Paper B is posted?

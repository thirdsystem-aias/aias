# AIAS v1.11 Sentiment Paper B: amendment r2 (dated, before any label exists)

AIAS™ Measurement Program, Third System™. **Status: r2, locked (Wed 2026-12-02).** Drafted 2026-12-01, 10:50 pm CT (control chat); locked on the author's decision of 2026-12-02, 12:01 am CT. Lock target: tag `v1.11-paperB-prereg-r2` on branch `v1.11-paperB`, pushed, with the OSF deposit under `methodology/v1_11/paperB/`, before any personal labelling form or Prolific study is sent or published. r1 (`v1.11-paperB-prereg-r1`, locked 2026-11-11) stays as it is; this file lists every change and its reason. Where this file and r1 differ, this file governs.

**No label exists when this is written.** Sign-up for students closed on 2026-12-01. No labelling form has been created or sent, no Prolific study has been published, and no J1 output for these units has been compared with any human label.

## A. Why the amendment

1. **Too few student volunteers.** r1 §6 needs at least 12 labellers (200 double-coded units at a cap of 60 items each) and plans full double coding at 18 or more. After the invitation (Tue 11-17), five reminders (Pablo 11-19, 11-20, 11-23 and 11-29; the program chair 11-29; the program office 11-30 and 12-01) and two extensions, 7 of 18 students signed up. The author declined to make the exercise mandatory (the program office offered it on 12-01): taking part stays voluntary, as the statement promises.
2. **Part 2** (author, 2026-11-17: "Just add that part to the study") was added to the guide, video and sign-up text after r1 and before any data. It is recorded here.
3. **Dates** moved twice, before any label: on 11-23 (sign-up extended) and on 11-30 (sign-up until 12-01).

## B. Labellers (replaces r1 §3 "Labellers" in the header and the first sentence of §3)

- **Students:** the 7 SVA MPS Branding Class of 2027 students who signed up and consented under the r1 statement (as updated in D): codes R01 to R07, assigned by the author.
- **Prolific raters:** 11 adults recruited on Prolific: codes R08 to R18. Screening: resident in the United States, fluent in English, approval rate 95 to 100%, at least 100 previous submissions, desktop or laptop. Paid $10.00 for an estimated 50 minutes ($12.00 per hour, Prolific's recommended minimum). One packet per person: 11 studies with one place each, each excluding participants of the other ten. Consent: starting the study after reading the Prolific guide page 1 and the study description (E).
- **N = 18.** r1 §6 applies unchanged: full double coding (60 × 18 ≥ 2 × 518). Packets regenerated with `make_packets_v1_11_paperB.py --n 18 --variant b` (seed 111023): 1,036 labels, 57 or 58 items per labeller, every unit labelled by two different people.
- Students and Prolific raters get packets from the same rule. The script assigns R01 to R18 without regard to rater type; the author assigns the 7 student codes first (R01 to R07) in sign-up order, then R08 to R18 to the Prolific studies.

## C. Analysis (adds to r1 §2 and §11; no verdict rule changes)

- **"Human" in V0 to V3 means all 18 labellers**, students and Prolific raters together. α_HH, α_JH, Δ and the other r1 statistics are computed as in r1 on the pooled human labels. Thresholds, margins, seeds and exclusions are unchanged.
- **Rater type is recorded** (student or Prolific) for every code. **Added descriptive analyses (no verdict changes):** α_HH within students, within Prolific raters and across types (pairs of one student and one Prolific rater); α_JH by rater type; mean valence by rater type. These are reported next to the pooled results. If the within-type α values differ from each other by more than 0.10, the paper says so in the limitations.
- **Exclusions (r1 §10):** the cut-off for students is the end of **Mon 2026-12-14**, New York time (replaces 12-04). For Prolific raters, a submission counts if it is completed within Prolific's time limit and before the end of 12-14; Prolific submissions are approved or rejected only under Prolific's rules, and the r1 straight-lining rule (≥ 95% the same tone) applies to both types alike.

## D. Dates (replaces r1 header "Timeline", §8 items 2 and 4, §9 and §10 (a))

| Step | r1 | r2 |
|---|---|---|
| Sign-up closes | Fri 11-20 | Tue 12-01 (students; extended on 11-23 and 11-30, before any label) |
| Personal forms out (students) | Mon 11-23 | Thu 12-03 |
| Prolific studies published | not planned | after this lock, from Thu 12-03 |
| Labels due | Fri 12-04 | Mon 12-14 |
| Withdrawal until | Fri 12-18 | Mon 12-28 (students by email; Prolific raters by Prolific message) |
| Label file frozen, analysis may start | after 12-18 | after 12-28 |
| Day-1 discussion | 2027-04-21 | unchanged |

## E. Statements, guide and forms (replaces the files r1 §3 and §5 name)

- **Student statement:** r1's statement stands, with the dates and time updated: "about 50 minutes" (r1: 45; Part 2 adds about 5), due December 14 (r1: 4), withdraw until December 28 (r1: 18). The live sign-up form text was updated on 2026-11-30 to "Sign up by Tuesday, December 1", "due December 14" and "withdraw your answers until December 28".
- **Student guide v4** (three pages: page 1, rules, Part 2): Drive file `15In6pw41jxpsro1rfRse3BOIy-ar8KmN`, 278,163 bytes, SHA-256 `16a7b6965370bbcff7674a37b9ff98ba0de0d4a1486733ab483f421d14a7d058`. Changes from the r1 two-page guide: Part 2 added as page 3 (2026-11-17, v3 SHA-256 `709d57ba9357f061328b1f250ec4eb8a5dfaffa69e410290bb9c03693d4eb23d`); page 1 dates (sign up Dec 1, form arrives Dec 3, labels due Dec 14, withdraw until December 28) on 2026-12-01. Page 2 (the judge's rules and scale, word for word) is unchanged, so r1 §5's 14-of-14 line check still holds.
- **Guide for Prolific raters** (three pages): Drive file `1wHBWokvbpFMQMVsYJIRH4AGBAK6YG5tb`, 221,897 bytes, SHA-256 `1ed88b53d2f790fa737358d28e04161c1c3735c1a6618e882e64778d1dbf1fcf`. Page 1: the same four questions and examples as the student guide; no SVA, class or thanks by name; time, pay, number of answers and withdrawal date; the consent box below. Pages 2 and 3: the student guide v4 pages with two lines changed ("don't compare with classmates before April 21" → "don't compare answers with anyone"; contact line → "message us on Prolific"). The judge's rules and scale are unchanged.
- **Prolific consent text** (study description and Prolific guide page 1): no name or email collected; the Prolific ID is replaced by a code before analysis; AI tools (Claude) help analyze the coded data; coded answers without Prolific IDs go on OSF; summary results appear in a research paper and on thirdsystem.ai and may appear in Third System talks; stop at any time; withdraw until December 28, 2026 by Prolific message, answers deleted before analysis. The full study text is in `prolific/prolific_study_text_r2.md`.
- **Video v3** (the intro, with Part 2): `labeling_intro_video.mp4`, 94 s, SHA-256 `0cf94378729fd1860c9aba87b6de72e11c45692aa62757f87f04e8e71fcd26fc`. Shown to students only.
- **Forms (`forms/Code.gs`):** student forms as r1, with Part 2 after Part 1 and the confirmation "Thank you. Your labels are in. See you on April 21."; Prolific forms identical in items, order and wording, except that the first page asks for the Prolific ID instead of collecting a name, the April 21 line is removed, and the last page shows the study's completion code.

## F. Part 2 (new; exploratory, no verdict)

After Part 1, each labeller sees the brands met in their packet, one at a time: A "Do you know this brand?" (Yes · Only the name · No; No skips to the next brand); B "Buying this brand says something about who I am."; C "Buying this brand tells other people something about the buyer." B and C are rated 1 Not at all, 2 A little, 3 Somewhat, 4 Quite a lot, 5 Very much. Optional; skipping it does not affect Part 1.

**Analysis (descriptive):** for brands rated by at least 3 labellers, the mean of B and C per brand; Spearman ρ between the human identity score (mean of B and C) and the brand's AI Identity Load from the locked v1.6 pathway, with a permutation p (10,000 permutations, seed 111026); if fewer than 10 brands qualify, report the brand means only. Reported by rater type as well. No verdict depends on Part 2.

## G. Budget and conflict of interest

Prolific: 11 × $10.00 plus Prolific's platform fee, about $147 to $157; paid by the author (self-funded). This is over the program's per-paper cap and was approved by the author on 2026-12-01. The Declarations of r1 are unchanged; the funding line adds: "Prolific raters were paid $10 each by the author." No brand, company or institution paid for any part of the study.

## H. Files changed or added at this lock

`prereg/AMENDMENT_r2_v1_11_paperB.md` (this file); `packets/packet_design_N18_b.json` (rebuilt byte-identical by `--n 18 --variant b`); `guide/` the two PDFs above with their SHA-256; `prolific/prolific_study_text_r2.md`; `forms/Code.gs` (Prolific variant and Part 2); `lock/paperB_lock_v1_11.py --check` updated to the r2 statement, dates and guides.

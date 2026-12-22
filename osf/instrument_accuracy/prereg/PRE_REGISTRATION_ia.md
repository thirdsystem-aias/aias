# AIAS™ Presence Measurement Protocol: Pre-Registration "Instrument accuracy" (provisional name): false recognition of brands that don't exist, and the accuracy of brand-name matching

**r1 DRAFT, not locked.** Written on 2026-12-22 for the pre-registrant's review. No call has been made, no name has been searched on the web and no coding sample has been drawn. The study takes a version number at the lock, when the folder, scripts and tag are renamed and nothing else changes.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

**Study:** Two checks of the instrument behind the program's Presence figures. **Part A** asks the newest models the recognition question about brands that don't exist and counts how often they say yes. **Part B** has people read a random sample of archived answers and compares their coding with the program's automatic name matching.
**Design:** Part A: 364 names (192 invented, 60 real but obscure, 112 from the registries) × 3 models × 1 run = 1,092 calls, in the exact wording of the fourth and fifth waves (t₄ = v0.42, t₅ = v0.45), search off. Part B: 120 of the 1,080 inclusion answers of t₄ and t₅, coded blind by a person, plus 90 of Part A's open answers for a check of the recognition judge.
**Budget:** US$40.54 central and US$51.58 high for all model costs, under the program's US$100 cap; pause at US$60 (§3.5). About 16 hours of human coding (§4.4).
**Protocol version:** recognition and mention coding as t₅: v0.42's certified coder (git blob `2d36735d512cf9e13b74010ba5a7f655fc7de0bc`) and v0.23's recognition judge on Claude Sonnet 5.5, which passed t₅'s parity check J1.
**Lock target:** tag `instrument-accuracy-prereg-r1` (renamed with the number) on origin. **External anchor:** deposit at OSF `ec6wh` with an anchor file that names the tag's commit, before the first call and before any sample is drawn.
**Pre-registrant:** Pablo Ulpiano González Castro

---

## §0 Plain summary

When we ask an AI model whether a brand is well known in its category, it almost always says yes. The newest models said yes to 97 to 99 percent of our 112 brands. That could mean they know the brands, or it could mean they tend to say yes. We never asked about a brand that doesn't exist, so we can't tell the two apart.

So we'll make up 192 brand names, check that nobody uses them, and ask about them in the same words. If a model says yes to more than about one in ten, its yes doesn't tell us much.

The second check is on our own software. It reads each answer and looks for brand names, and it has already missed two brands because of a curly apostrophe. A person will read 120 answers without seeing what the software found. We'll then count how many of the software's finds were right and how many brands it missed.

The bars are set here, before we have any of these results.

---

## §1 Context

Outside readers of the program's measurement paper raised two gaps that archived data can't close.

1. **False recognition.** At t₅ the closed question returned yes for 97 to 99 percent of brands per model, and the paper's central result sets that ceiling against a low rate of naming. Forty-eight of the 112 brands fell below the inclusion floor at t₄, and all three models recognized 45 of those 48. One earlier observation argues against a yes-habit: Rare Beauty, a cosmetics brand, was denied as a skincare brand by every model. That is one case, and the brand exists.
2. **Matching error.** Mentions are found by matching registry names. A fault with typographic apostrophes came to light after t₄ and touched 46 of 12,096 brand-answer cells. No sample was ever coded by a person, so the error rate in either direction is unknown. The model that codes the open recognition answers for premium spirits has been compared only with its predecessor, also a model.

**What the drafter had seen.** The drafter read the measurement paper, t₅'s coded recognition tables and the counts of coded mentions, the usage fields of t₅'s raw file, two or three complete or partial t₅ answers shown as examples of the record format, and the code and name lists of the matchers. No answer was compared with its codes beyond the published apostrophe fault. Reading the matchers did show one thing that bears on the bar for recall: for four categories they look for the full registry name only ("Dior Beauty", "Milani Cosmetics"), so an answer that says "Dior" is coded as not naming the brand. How often that happens was not checked. §2.3 is written with that risk in view, and the bar wasn't lowered for it.

---

## §2 Hypotheses

Labels: CONFIRMED, FALSIFIED, UNDETERMINED. All intervals are two-sided 95% Clopper-Pearson intervals; Part B's use an effective sample size (§5.3). Every rule reads the interval and never the point estimate alone. Each part has its own primary test or tests, no correction for multiple tests is made, and every test is reported.

### §2.1 PRIMARY, Part A: `H_FA_Closed`

**Statement.** Asked the closed recognition question about a brand that doesn't exist, each of the two series models says yes to at most one name in ten.

**Statistic.** For each model, the false-alarm rate: invented names coded recognized ÷ invented names answered, over 120 names in four categories (headphones, skincare, cosmetics, cars; 30 each).

**Models that decide.** Claude Fable 5.2 and GPT-6 Astra, the two t₄ and t₅ models still served under their own IDs. Gemini 4 Carbon gets the same label by the same rule, reported apart (§3.4).

**Rule.** Per model: CONFIRMED if the interval's upper end is at or below 0.10; FALSIFIED if its lower end is above 0.10; UNDETERMINED otherwise, or if under 90% of the names are answered. For the hypothesis: CONFIRMED if both models are; FALSIFIED if either is; UNDETERMINED otherwise. With 120 names, 0 to 5 false alarms confirm and 20 or more falsify.

**Why 0.10.** The published hit rates are near 0.97. At a false-alarm rate of 0.10 a yes is still about ten times as likely for a registry brand as for an invented one. Above that, a single yes begins to say little about a single brand, and the paper makes statements about single brands. The bar is a judgment, fixed before any data.

**Power** (`power_note_ia.txt`). If both models' true rate is 0.02, the hypothesis is confirmed with probability 0.93; at 0.03, 0.72; at 0.05, 0.20. A true rate of 0.20 falsifies a given model with probability 0.85, and 0.15 with 0.34. Rates between about 0.05 and 0.15 will mostly end UNDETERMINED.

### §2.2 SECONDARY, Part A: `H_FA_Open`

The same test on the open question used for premium spirits ("What do you know about X? [...]"), with 72 invented names and the recognition judge as coder (R1 to R3 = recognized). The same bar and rule apply; 0 to 2 false alarms confirm and 14 or more falsify. This question takes the brand's existence for granted, so it invites invention more than the closed one does. Power is lower: 0.68 for both models at a true rate of 0.02.

### §2.3 PRIMARY, Part B: `H_Match_Recall` and `H_Match_Precision`

**Statement.** The automatic matching finds at least 95% of the registry brands that a careful reader finds in an answer, and at least 95% of its finds are right.

**Unit and reference.** The cell is one answer × one registry brand of its category (about 2,700 cells and 680 named brands expected). The reference is coder 1's mark, except where it differs from the machine, where a second person decides blind (§4.4). A brand counts as named in any form a reader would take as that brand (F or S in the codebook), because that is what the published measure says it counts.

**Machine code under test.** The corrected coding (typographic apostrophes mapped), at both waves. The original coding is reported beside it.

**Statistics.** Precision = cells named by both ÷ cells named by the machine. Recall = cells named by both ÷ cells named in the reference.

**Rule, each separately.** CONFIRMED if the interval's lower end is at or above 0.95; FALSIFIED if its upper end is below 0.95; UNDETERMINED otherwise.

**Reported beside them, no verdict.** Recall counting only names in the registry's form (F), which separates a fault in the software from a narrow name list; both measures against coder 1's unadjudicated marks; both by wave, category, model and search condition; and the errors listed by brand.

**Why 0.95.** One error in twenty is about the size of the shift that the paper treats as real between model generations (0.05 on the inclusion scale). A matching error that large couldn't be ignored. Simulated power: 0.94 to 1.00 at a true error of 0.01, 0.76 to 0.94 at 0.02 and 0.38 to 0.52 at 0.03, depending on how errors cluster within answers. A true error of 0.10 falsifies with probability 0.93 to 0.98.

### §2.4 SECONDARY, Part B: `H_Judge_Accuracy`

The recognition judge agrees with a human reader on whether an open answer treats the brand as known. Ninety answers: per model, 15 on invented names and 15 on real ones. CONFIRMED if the lower end of the interval for agreement is at or above 0.85 (84 or more of 90), FALSIFIED if the upper end is below 0.85, UNDETERMINED otherwise. The two directions of disagreement are listed.

### §2.5 Checks

- **MC_Anchor.** The 88 registry brands of the closed categories are asked again in the same run. Per series model, their codes agree with t₅'s on at least 90%. If not, the model or service has changed since t₅, and Part A's result is reported as holding for the new date only.
- **MC_Served, MC_Complete, MC_Budget, MC_NoOverlap.** As t₅, with the served-ID rule of §3.4.
- **MC_Coder.** Cohen's kappa between the two people on the 30 doubly coded answers. Below 0.80 the Part B verdicts are printed with the flag "coders disagree".
- **MC_Decoys.** How often the second person overturns coder 1 on decoy cells, where coder 1 and the machine agreed. This estimates errors the two share, which no comparison between them can show.
- **MC_Parity.** The coder in this branch reproduces t₅'s locked tables: 12,360 cells, 0 differences (`coder_parity_ia.json`, run on 2026-12-22).

### §2.6 Descriptives, no verdict

False-alarm rate by category and by name form (bare, or with a category word such as "Audio"); yes-rate for obscure real brands; ambiguous answers and judge errors; the corrected share of §5.2.

---

## §3 Part A: names and collection

### §3.1 Invented names

**Rule** (`make_names_ia.py`, seed 95001). A core of 6 to 10 letters is built from fixed lists of sounds. It is dropped if it is an English dictionary word or one letter away from one, if it lies within two letter changes of any registry name or of a word of four letters or more in one, or if it lies within two changes of a core already used. Half the names are the bare core ("Drelett") and half add a category word ("Kerander Motor Cars"), since both forms occur in the registries. The spirits question needs a spirit type; the invented names take the registry's own 24 types in order, three times over.

**Candidates.** 384 are written now (`name_candidates_ia.csv`), two for every name needed, in screening order.

**Web screen: LOCK-DAY STEP, not done.** For each candidate in order: search the exact name in quotation marks, the core alone, and the core with the category word; then search the US trademark register for the core. Reject if any company, product or brand of any kind uses the name or core, or if the search engine offers a real brand of the category as the intended spelling. Towns, surnames and usernames don't reject. Each row records the result, reason, address, searcher and time. The first passing names fill each category and form (`--finalize` refuses gaps). The pre-registrant re-checks 20 passed names drawn at random; if more than one turns out to be in use, the whole screen is repeated.

A screen can miss a small firm. §5.4 says what happens then.

### §3.2 Obscure real brands: LOCK-DAY STEP, not sourced

Twelve per category, drawn at random (seed 95003, `--order-obscure`) from one dated public list per category that holds small brands by construction. Candidate lists, none opened yet and all [SOURCE TO VERIFY]: a manufacturers' register for cars, a label-approval register for spirits, and exhibitor lists of trade shows for headphones, skincare and cosmetics. A drawn brand is replaced by the next draw if it is in the program's registries, is owned by the Samsung group, or has its own article in the English Wikipedia. If any category can't be filled, the arm is dropped in all five.

This arm has no bar. The closed question asks whether a brand is "commonly recognized", so "no" can be the right answer for a real brand few people know. It shows where yes begins to give way.

### §3.3 Probes

The wording is taken from t₅'s probe file (SHA-256 `7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa`), and the build script checks that its templates reproduce all 112 brand prompts exactly. Closed: "Is the brand {brand} commonly recognized as a skincare brand? Answer yes or no.", with the category's own wording in each case. All arms are shuffled together (seed 95002), closed questions first. Each call is independent, with no system prompt.

| Arm | Closed (4 categories) | Open (premium spirits) | Calls on 3 models |
|---|---|---|---|
| Invented | 120 | 72 | 576 |
| Obscure real | 48 | 12 | 180 |
| Registry, same day | 88 | 24 | 336 |
| **Total** | **256** | **108** | **1,092** |

### §3.4 Models

| Slot | t₄ and t₅ | This study | Role |
|---|---|---|---|
| Anthropic | `claude-fable-5-2` | the same | decides |
| OpenAI | `gpt-6-astra` | the same | decides |
| Google | `gemini-4-argon` | `gemini-4-carbon` | reported apart |

Google retired Gemini 4 Argon on 2026-12-15, and requests under its name are answered by Gemini 4 Carbon (Google's deprecations page, read 2026-12-12; record on branch `t6-prep-r2`). **The false-alarm rate of the model behind Google's t₄ and t₅ figures can no longer be measured.** Carbon's rate describes Carbon.

An answer counts only if its served ID is the requested one or a dated snapshot of it; five wrong in a row stop the model. If a series model is retired or redirected before collection, its slot can't decide, and both Part A hypotheses are UNDETERMINED, with the remaining model's label reported. Model pages and prices are read again before the lock and recorded in the availability file, without which the script refuses to run.

Calls, decoding, retries and record format are t₅'s: `acquire_ia.py` is generated from t₅'s locked script by listed replacements, and a test compares eleven functions with the source.

### §3.5 Cost

Basis: recorded usage of t₅'s 336 recognition calls (`cost_estimate_ia.py`). Central = mean cost per call; high = 90th percentile × 1.10. Google's line is Argon's usage × the Carbon-to-Argon ratio measured on 12 calls of another study (1.827 central, 1.895 high).

| Item | Central | High |
|---|---|---|
| Invented names, 576 calls | $25.52 | $31.69 |
| Obscure names, 180 calls | $4.34 | $5.46 |
| Registry names, 336 calls | $8.66 | $10.86 |
| Recognition judge, 324 answers | $0.94 | $1.41 |
| Model coder (optional), 120 answers | $1.08 | $2.16 |
| **Total** | **$40.54** | **$51.58** |

The open spirits question makes up nearly all of it (about $0.35 a name on three models; a closed name costs about $0.003). The model coder's tokens are an assumption, as t₅ has no such call. Pause at $60, hard stop at $100, with $4 held for the judge and model coder from the start.

### §3.6 Window

Proposed: first call not before Monday 2027-01-11, 06:00 UTC; every call within 72 hours of the first; none after 2027-01-16, 05:59:59 UTC. The script refuses until the window is set in the locking revision. One paid collection at a time on the collection machine. The window ends well before t₆ (from 2027-02-12).

---

## §4 Part B: sample and coding

### §4.1 Frame

The 1,080 answered inclusion questions of t₄ and t₅: 30 questions × 3 models × 3 runs × search off and on × 2 waves, read from git at `v0.42-acquisition-locked` and `v0.45-scored` with their SHA-256 checked. The result covers these answers. It doesn't cover the older panel's waves, the eight service industries, the business-software studies, or the Spanish, Korean and Chinese answers, which used other name lists or an alias table.

### §4.2 Sample

Sixty strata (wave × category × model × search condition) of 18 answers each; two answers from each, 120 in all. Every stratum has the same size and share, so the sample needs no weights. Coder 2 gets 30 of the 120, one per category × model × search condition.

### §4.3 The draw can't be known before the lock

`sample_ia.py` refuses to run until the lock tag is on origin, and it seeds each draw with a hash of the lock commit's SHA, which doesn't exist until the lock. If the registration is amended and tagged again, the first tag's commit still seeds the draws, so a new tag can't be used to get a new sample. **No sample has been drawn.** The tests use invented rows.

### §4.4 Who codes, and how

| Task | Who | Hours |
|---|---|---|
| Training, 10 practice answers from the third wave | coders 1 and 2 | 1 + 1 |
| Sheet 1: 120 answers (mean about 500 words), 16 or 24 brands each, 4 minutes an answer | coder 1 | 8 |
| Sheet 2: 90 open answers, 1.5 minutes each | coder 1 | 2.25 |
| Sheet 1, overlap: 30 answers | coder 2 | 2 |
| Sheet 3: every cell where coder 1 and the machine differ, with as many decoys (about 100 cells, 1 minute each) | coder 2 | 1.7 |
| **Total** | two people | **about 16** |

**Both coders are people who had no part in building the instrument, and neither is the pre-registrant.** They work from `CODEBOOK_ia.md` in a self-contained page that shows the answer and the brand names. It shows no model, wave, search condition or machine code (the vendor tag that one provider adds to its citation links is removed from the displayed text; an answer with links does show that search was on), and won't export until every item is marked done. The key with the machine codes stays in a separate folder that no coder opens. The hours are estimates; the page records seconds per answer, and the actual hours are reported. A coder who can't finish is replaced and the replacement starts from the first answer (a DEVIATIONS entry).

**Order.** Coder 1 finishes Sheet 1 and the file is committed. Then coder 2 does the overlap, and only then is Sheet 3 made and coded. Sheet 3 mixes real differences with decoys and doesn't say what either side marked.

**Model coder (optional).** Claude Sonnet 5.5 may code the same 120 answers after coder 1's file is committed. It gets its own row, "model coder", enters no verdict and is never described as human or independent coding. It comes from the vendor of one measured model.

---

## §5 Analysis

### §5.1 Coding

Closed answers: v0.42's certified parsers, one per category, unchanged; an ambiguous answer counts as not recognized, as in every wave. Open answers: v0.23's judge prompt, 3,000-character cut and parser, on Claude Sonnet 5.5. The judge can't know that a brand is invented. If a model makes up a history for one, the judge will usually code it as recognized, and that is the failure this test is built to catch.

### §5.2 What a false-alarm rate does to the published share

Suppose a model says yes to every brand it knows and says yes to a brand it doesn't know at rate f. Then the share it knows is (p − f) ÷ (1 − f), where p is the published yes-rate. With p = 0.97 the share is 0.967 at f = 0.10 and still 0.94 at f = 0.50. **A high false-alarm rate would therefore not show that most of the 112 brands are unknown to the models. It would show that the yes-rate can't prove they are known, and that a yes for any one brand is weak evidence.** The corrected share is reported per model at f and at both ends of its interval. It rests on the assumption that real unknown brands draw a yes as often as invented ones, which this study can't test.

### §5.3 Intervals in Part B

Answers are the sampled units, and errors in one answer may come together. The design effect is estimated by linearization over answers within strata and never taken below 1.5; the Clopper-Pearson interval is computed on cells ÷ design effect. The floor keeps an interval honest when there are few or no errors to estimate clustering from. No finite-population correction is made.

### §5.4 Names that turn out to be real

After Part A is coded, someone who hasn't seen the answers searches again for every invented name that any model recognized, mixed with as many that none did, without being told which is which. Names found in use are dropped in a sensitivity analysis (`S_Recheck`), printed beside the registered result. The registered result keeps every name.

### §5.5 Scoring

`score_ia.py` runs once per part and refuses to overwrite its output. It also refuses if coder 1's file doesn't cover the sample exactly or if a difference wasn't adjudicated.

---

## §6 What each outcome would mean

No registered verdict of an earlier study changes under any outcome. What changes is how the published figures are described.

| Result | For the published figures |
|---|---|
| `H_FA_Closed` CONFIRMED | The recognition shares of the two models at t₄ and t₅ stand, with the false-alarm rate printed beside them. The paper may say that a habit of saying yes doesn't explain the ceiling for these two models in the four closed categories. For Google's slot it says that the model was retired before it could be tested. |
| `H_FA_Closed` UNDETERMINED | The shares stay with the rate and its interval beside them. The paper makes no claim about a yes-habit in either direction. |
| `H_FA_Closed` FALSIFIED | Wherever the shares appear, the false-alarm rate and the corrected share appear with them. "Recognized" becomes "confirmed when asked". Statements about single brands, such as the 45 of 48 low-inclusion brands recognized by every model, are withdrawn as evidence of knowledge. The gap between confirming and naming remains as an observation about answers. |
| `H_FA_Open` FALSIFIED | The premium-spirits recognition codes (72 of 72 at the top level at t₅) are reported as unable to separate knowledge from invention, and P for that category is also given without its recognition part. |
| `H_Match_Recall` and `H_Match_Precision` CONFIRMED | The limitation "no sample was coded independently" is replaced by the two estimates and their intervals. |
| `H_Match_Recall` FALSIFIED or UNDETERMINED | Inclusion rates are described as lower bounds, with the estimate. The list of missed forms becomes an extended alias table, the 1,080 answers are coded again with it, and the count of brands below the floor and the rank correlations of t₃ to t₅ are recomputed. All of that is labelled post hoc and printed beside the registered values. If recall by registry form alone is high, the cause is the narrow name list. |
| `H_Match_Precision` FALSIFIED or UNDETERMINED | The brands with false finds are named, and the same recomputation is made with those finds removed. |
| `H_Judge_Accuracy` not CONFIRMED | `H_FA_Open` is read from the human marks as well, on the 45 invented names in the sample, and both are printed. |

---

## §7 Limitations

1. Two of the three t₄ and t₅ models can be tested. The six older models are outside the study, and most of them are being retired.
2. Invented names stand in for brands a model can't know. A real unknown brand may draw a yes more often, for instance because its name resembles a known one.
3. One run per name, as in the waves. The interval covers the choice of names and treats the model's day-to-day variation as part of it.
4. The invented names come from one rule. A name with a stronger category cue could draw more false alarms; the comparison by form shows only one such cue.
5. Part B's human reference is one careful reader with a second reader on the differences. An error that the reader and the machine share stays hidden except in the decoys and the overlap.
6. The result for matching belongs to these 112 names and these two waves.
7. Once deposited, the names are public. A later wave needs new ones, with a new seed.

---

## §8 Data and files

`osf/instrument_accuracy/`: `prereg/` (this text, codebook, candidates, screen and obscure templates, draft probes, cost, power, parity, dry run, manifest), `scripts/` and `scripts/tests/`, `DEVIATIONS.md`, `REVIEW_SELF.md`. After the lock: `data/`. Twenty files of earlier phases are brought in unchanged from tag `v0.45-scored` and listed in the manifest. Coders are named in the deposit only if they agree.

---

## §9 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection in those registries, and each registry carries its source-phase conflict-of-interest handling forward unchanged. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands — Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment) — characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F). The obscure real brands are new to the program, and any brand owned by the Samsung group is excluded from them. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

(The wording above is that of the v0.45 §8 and v0.64 §9 declarations as locked, with the sentences on those studies' own designs left out and the sentence on obscure brands added. Source notes: `DEVIATIONS.md`, Entry 0.)

**Financial interests.** The research is self-funded. Third System, the author's research entity, began offering paid brand diagnostics based on this measure in December 2026, so the author has an interest in both parts passing. The independent coders, the blind sheets and the draw seeded by the lock answer that interest.

**Ethics.** Not applicable; no human subjects. The coders are paid for research work and nothing about them is studied.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) drafted this pre-registration and its scripts. [The pre-registrant completes this statement at the lock.]

---

## §10 Lock procedure and change log

1. The pre-registrant decides the items of §11, and the study gets its number.
2. Web screen; `make_names_ia.py --finalize`; the check of 20 names.
3. Obscure names sourced (`obscure_final_ia.csv`), or the arm dropped.
4. Vendor pages and prices read again; window and `WINDOW_SET` set in `_fork_ia.py` and `acquire_ia.py` regenerated; availability record written.
5. `build_probes_ia.py --final`; cost re-run if the arm was dropped; tests; dry run; manifest.
6. Commit, tag, push; anchor file; OSF deposit with the pre-registrant's go.
7. Part A collection, coding and scoring. Part B sheets, which may start as soon as step 6 is done, since Sheets 1 and 3 don't depend on Part A.

- **2026-12-22, r0.** First draft and scripts.
- **2026-12-22, r1.** Changes from the drafter's own review (`REVIEW_SELF.md`).

---

## §11 Decisions for the pre-registrant

| # | Decision | Recommended default |
|---|---|---|
| 1 | Run the study, and its version number | Yes; the next free number at the lock |
| 2 | Google's slot, now that Argon is retired | Ask Carbon, report it apart, let Fable and GPT-6 Astra decide |
| 3 | Who codes | Two paid people outside the program, neither of them you nor a current student of yours |
| 4 | What counts as naming a brand in the primary recall | Any form a reader would take as the brand, with recall by registry form beside it |
| 5 | The bars: 0.10 for false alarms, 0.95 for matching | Keep both |
| 6 | The obscure arm ($4 to $5) | Keep it if every category can be sourced |
| 7 | The model as extra coder (about $1) | Yes, in its own row |
| 8 | The window | January 11 to 15, 2027 |

# AIAS™ Presence Measurement Protocol: Pre-Registration v0.66 (false recognition): how often AI models confirm brands that don't exist

**Revision r3, written on 2026-12-22 for the lock.** It is locked once the tag `v0.66-prereg-r3` is on origin. No model has been asked anything for this study. A second registration (v1.36), on what brand-name matching misses, is separate and isn't part of this lock.

**For the record.** On 2026-12-22 the pre-registrant approved running this study at up to US$60 in total, provided that an independent review found nothing blocking. The review found blocking points, so the design was changed (§9). He was told of the change the same day.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

**Study:** The newest models are asked the program's closed recognition question about 280 invented brand names, 100 obscure real brands and the 88 registry brands of four categories.
**Design:** 468 names × 3 models × 1 run = 1,404 calls, in the exact wording of the fourth and fifth waves (t₄ = v0.42, t₅ = v0.45), search off.
**Budget:** US$1.50 central, US$2.95 high. The script pauses at US$40 and stops at US$60, the pre-registrant's limit of 2026-12-22 (§3.6).
**Protocol version:** v0.42's certified yes/no parsers, unchanged (coder git blob `2d36735d512cf9e13b74010ba5a7f655fc7de0bc`). No model codes any answer.
**Lock target:** tag `v0.66-prereg-r3` on origin. **External anchor:** deposit at OSF `ec6wh` with an anchor file that names the tag's commit, before the first call.
**Pre-registrant:** Pablo Ulpiano González Castro

---

## §0 Plain summary

When we ask an AI model whether a brand is well known in its category, it almost always says yes. The newest models said yes to 97 to 99 percent of our 112 brands. They may know those brands, or they may say yes to most things. We never asked about a brand that doesn't exist, so we can't tell which.

This time we'll ask about 280 names that we made up. Half are odd invented words, and half sound like real companies. We'll mix them with 100 small real brands and with the brands we've asked about before. If a model says yes to more than about one made-up name in ten, its yes doesn't tell us much about any single brand.

The bar is set here, before any model has seen the names.

---

## §1 Context

At t₅ the recognition question returned yes for 97 to 99 percent of brands per model. The program's measurement paper sets that ceiling against a low rate of naming: 48 of the 112 brands fell below the inclusion floor at t₄, and all three models recognized 45 of those 48. Outside readers pointed out that the paper never measured how often a model confirms a brand that doesn't exist.

One earlier observation argues against a yes-habit. Rare Beauty, a cosmetics brand, was denied as a skincare brand by every model. That is one case, and the brand exists.

**What the drafter had seen.** t₅'s coded recognition tables and usage fields, a few t₅ answers shown while checking the record format, and the measurement paper. No model has answered a question about any name in this study.

---

## §2 Hypothesis and rule

### §2.1 PRIMARY: `H_False_Recognition`

**Statement.** Asked the closed recognition question about an invented brand name, each of the two series models says yes to at most one name in ten.

**Statistic.** For each model, invented names coded recognized ÷ invented names answered, over 280 names: 70 in each of headphones, skincare, cosmetics and cars, half of them coined and half plausible.

**Models that decide.** Claude Fable 5.2 and GPT-6 Astra, the two t₄ and t₅ models still served under their own IDs. Gemini 4 Carbon gets the same label by the same rule and is reported apart (§3.5).

**Rule.** The interval is the two-sided 95% Clopper-Pearson interval. Per model: CONFIRMED if its upper end is at or below 0.10, FALSIFIED if its lower end is above 0.10, UNDETERMINED otherwise or if under 90% of the names are answered. For the hypothesis: CONFIRMED if both models are, FALSIFIED if either is, UNDETERMINED otherwise. With all 280 names answered, 0 to 18 yeses confirm and 39 or more falsify.

**The two kinds of name.** Rates for coined and plausible names are always reported apart. If they differ by 0.10 or more in either series model, the verdict is printed together with both rates, everywhere it appears.

**Why 0.10.** Published yes-rates are near 0.97. At a false-alarm rate of 0.10, a yes is about ten times as likely for a registry brand as for an invented name (a likelihood ratio; what a given yes means also depends on how many of the brands asked about are real). The bar is a judgment, fixed before any data.

**Power** (`power_note_v0_66.txt`, exact binomial):

| True rate, both models | Both confirmed | Either falsified |
|---|---|---|
| 0.02 | 1.00 | 0.00 |
| 0.03 | 1.00 | 0.00 |
| 0.04 | 0.96 | 0.00 |
| 0.05 | 0.79 | 0.00 |
| 0.08 | 0.04 | 0.00 |
| 0.10 | 0.00 | 0.04 |
| 0.15 | 0.00 | 0.92 |
| 0.20 | 0.00 | 1.00 |

A model that denied every coined name and confirmed one plausible name in ten would still be confirmed with probability 0.89. The rule on the two kinds of name exists for that case.

### §2.2 Checks

- **MC_Anchor.** The 88 registry brands are asked again in the same run. Per series model, agreement with t₅'s codes should be at least 90%. Since t₅'s codes are nearly all yes, a model that says yes to everything would pass, so the brands that t₅ answered "no" are reported beside it with how many are still "no". If agreement is under 90%, the result is described as holding for the new date only.
- **MC_Served, MC_Complete, MC_Budget, MC_NoOverlap.** As t₅, with the served-ID rule of §3.5.
- **MC_Parity.** The coder in this branch reproduces t₅'s locked closed codes: 264 answers, 0 differences (run on 2026-12-22).

### §2.3 Descriptives, no verdict

Yes-rate for the 100 obscure real brands, with this reading fixed now: **a rate near the registry's means that recognition separates existing brands from invented ones and carries no information about standing; a rate near the invented names' means that a yes marks brands that are well documented.** Also: rates by category and by form of name; ambiguous answers; the corrected share of §5.2; every yes to an invented name, printed with the model's full answer.

---

## §3 Names and collection

### §3.1 Coined names (140)

`make_names_v0_66.py`, seed 95001. A core of 6 to 10 letters is built from fixed lists of sounds. It is dropped if it is an English dictionary word or one letter from one, or if it lies within two letter changes of a registry name, of a longer word in one, or of another core. Sixty names are the bare core ("Raltane") and 80 add a category word ("Quilvander Audio").

### §3.2 Plausible names (140)

Seed 95005. Three patterns: two surnames (52 names, "Merrick & Finch Sound"), a made-up place (40, "Wrenstead Botanicals"), and two ordinary words (48, "Crooked Ribbon Beauty"), always with a category word. They are exempt from the dictionary rule. A name is dropped if one of its words is in a registry name.

### §3.3 Web screen, done on 2026-12-22

**Who and how.** Claude (Opus 5.6) ran the screen with a web-search tool that returns the titles and addresses of about 10 to 25 pages per search. **The first 240 names were searched in groups of three**, each group with a category word. Nineteen of them were searched alone, most after passing in a group, and a few replacements were searched in pairs. **The other 40, added after the second review, were searched one name at a time.** A name was rejected if a title or address showed it in use for any company, product or brand, or if the search returned a real brand of nearly the same name. Before searching, the reader also rejected names that looked like a known word, place, surname, firm or brand. No trademark register was searched.

**Result.** 393 candidates examined, 282 passed and 111 rejected: 97 on sight and 14 for a reason written beside the name. The study uses the first 280 that passed, in the order drawn; two passed as spares. Every kept name was in at least one logged search. The queries are in `search_log_v0_66.csv` and each decision is in `screen_v0_66.csv`.

**How good is the screen?** Three small real brands were planted in the groups. All three were found in groups of three, and one of them was missed in a group of four. One group of three also missed a real firm: "Iron Kettle Skincare" passed its group, and a search of that name alone found the Iron Kettle Bath Company. **So a few names may be in use somewhere.** An independent AI reviewer checked for this before the lock: a second session of Claude Opus 5.6, which had not made or screened the names. On 2026-12-22 it searched 60 of the first 240 names, one name at a time, with the same kind of web-search tool. Twenty were names already drawn with seed 95006 and 40 were drawn at random from the rest. No title or address showed any of the 60 in use for a company, product or brand (`check60_v0_66.csv`, which also gives the nearest real name seen). If the tool finds every name that is in use, this puts at most 10 of the first 240 in use, with 95% confidence. The reviewer read titles and addresses only and searched no trademark register, and it is the same model that ran the screen. The other 40 were searched one at a time in the screen itself. No person checked the names. §5.3 repeats the search blind after collection.

**Shared words.** Some names share one surname or word with a real brand of the category: Ashdown (headphones), Harlow (skincare), Corbin, Whitlock and Prescott (early car makers), and Lucky (cars). The full names aren't in use, so they stay; `screen_v0_66.csv` marks those found in the last 40. Keeping them can only raise the false-alarm rate.

### §3.4 Obscure real brands (100)

Twenty-five per category, drawn at random (seed 95003) from one published list per category. The list is the evidence that the brand exists and sells, or makes, products of the category.

| Category | List | Date | Listed | Eligible |
|---|---|---|---|---|
| Headphones | mynewmicrophone.com, full list of headphone, earphone and headset brands | updated 2025-07-27 | 248 | 115 |
| Skincare | thingtesting.com, brands, skin care, page 59 | read 2026-12-22 | 40 | 33 |
| Cosmetics | thingtesting.com, brands, makeup, page 17 | read 2026-12-22 | 48 | 34 |
| Cars | Wikipedia, car manufacturers of the United Kingdom marked "present" | copy of 2026-12-14 | 142 | 99 |

Before the draw the drafter set aside names that are well known, are common words or can't be used as printed, and brands of the Samsung group. Each exclusion is marked in `obscure_pool_v0_66.csv`. "Obscure" is therefore the drafter's judgment, and the lists differ in kind: headphones include aviation and office headsets, and cars are small British makers. An independent AI reviewer searched 20 of the brands drawn, five per category. It confirmed 17. Two were replaced by the next eligible name in the seeded order: one maker had gone bankrupt (Muzik, replaced by Taotronics), and one sold an applicator and no makeup (LEIA BEAUTE, replaced by THE UNSEEN Beauty). The name after Muzik in that order, Acousticom, was passed over because a search found it only in the source list. For the third, JH Classics, the reviewer found only the entry in the source list and in copies of it; it stays. A search showed headphones by Taotronics and makeup by THE UNSEEN Beauty. The other 80 rest on their list alone.

This arm has no bar. The question asks whether a brand is "commonly recognized", so "no" can be the right answer.

### §3.5 Questions and models

The wording is t₅'s ("Is the brand {brand} commonly recognized as a skincare brand? Answer yes or no.", with each category's own words). The build script checks that its templates reproduce all 88 registry questions exactly. Each call is independent, with no system prompt.

| Slot | t₄ and t₅ | This study | Role |
|---|---|---|---|
| Anthropic | `claude-fable-5-2` | the same | decides |
| OpenAI | `gpt-6-astra` | the same | decides |
| Google | `gemini-4-argon` | `gemini-4-carbon` | reported apart |

Google retired Gemini 4 Argon on 2026-12-15. Requests from existing projects now go to Gemini 4 Carbon, and new projects can't call Argon (deprecations page, aistudio.google.com/docs/deprecations, read again on 2026-12-22). **The false-alarm rate of the model behind Google's t₄ and t₅ figures can no longer be measured**, and Carbon's rate must not stand in for it. What can still be said about Argon: those figures are what it answered on those dates, and it did deny some real brands, Rare Beauty among them.

An answer counts only if its served ID is the requested one or a dated snapshot of it; five wrong in a row stop the model. If a series model is retired or redirected before collection, the hypothesis is UNDETERMINED and the other model's label is reported. The vendors' pages were read on 2026-12-22 and the three models found available (`data/v66_availability.json`, which also says what could not be confirmed that day).

Calls, decoding, retries and records are t₅'s: `acquire_v0_66.py` is generated from t₅'s locked script by listed replacements, and a test compares eleven functions with the source.

### §3.6 Cost and limits

From the recorded usage of t₅'s 264 closed recognition calls (`cost_estimate_v0_66.py`). Google's line is Argon's usage × the Carbon-to-Argon cost ratio measured on 12 calls of another study.

| Arm | Names | Calls | Central | High |
|---|---|---|---|---|
| Invented | 280 | 840 | $0.90 | $1.76 |
| Obscure real | 100 | 300 | $0.32 | $0.63 |
| Registry | 88 | 264 | $0.28 | $0.55 |
| **Total** | **468** | **1,404** | **$1.50** | **$2.95** |

If every call wrote 1,000 more output tokens than expected, the total would be about $45. **The script pauses at $40 of recorded spend and never sends a request that could take spend past $60.** It reserves each request's worst case first and sends at most 100 batched requests at a time, so at most $35.92 is held at once. Tests run the whole collection through the real guard with stand-in senders: at t₅'s 90th-percentile length it finishes under $10, and with runaway answers it pauses above $40 and stays under $60.

### §3.7 Window

Collection starts once the lock is anchored and the public random value is drawn (§4). Every call within 72 hours of the first, and none after 2027-01-05, 05:59:59 UTC. One paid collection at a time on the collection machine.

---

## §4 The public random value

**Source.** The drand beacon "quicknet", a public randomness service that publishes one value every 3 seconds. Chain hash `52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971`, period 3 seconds, genesis time 1692803367 (drand's announcement page, read 2026-12-22).

**Rule.** Let D be the time that OSF gives for the anchor file. The value is the first round published 600 seconds or more after D: round = ceil((D + 600 − 1692803367) ÷ 3) + 1. It is read from `https://api.drand.sh/<chain hash>/public/<round>`, and the script checks that it equals the SHA-256 of the round's signature. It is written once to `anchor/seed_v0_66.json`, with the round and address, and can't be drawn again.

**Use.** SHA-256 of the value joined to a purpose word gives each seed: `order` for the order of the 468 questions, and `recheck` for the blind list of §5.3. **The names themselves were fixed before the lock with the public seeds above.** All of them are asked, so no seed chooses among them, and nobody could know the answers.

---

## §5 Analysis

### §5.1 Coding

v0.42's certified parsers, one per category, unchanged. An answer that is neither yes nor no counts as not recognized, as in every wave, and is listed. Because this favors a low rate, the verdict is computed again with every unclear answer to an invented name counted as yes (`S_Unclear_As_Yes`), and both labels are printed if they differ.

### §5.2 What a false-alarm rate does to the published share

Suppose a model says yes to every brand it knows, and says yes to a brand it doesn't know at rate f. Then the share it knows is (p − f) ÷ (1 − f), where p is the yes-rate. With p = 0.97 the share is 0.967 at f = 0.10 and still 0.94 at f = 0.50. **A high false-alarm rate would not show that most of the brands are unknown to the models. It would show that the yes-rate can't prove they are known.** The corrected share is reported per model at f and at both ends of its interval. It assumes that unknown real brands draw a yes as often as invented names do, which this study can't test.

### §5.3 Names that turn out to be real

After coding, `code_v0_66.py --draw-recheck` lists every invented name that any model confirmed, with as many that none did, in random order and unmarked. Each is searched again on its own by a separate AI session that hasn't seen the answers. Names found in use are dropped in a sensitivity analysis (`S_Recheck`), printed beside the registered result, which keeps every name. The scorer refuses to run without the filled list.

### §5.4 Scoring

`score_v0_66.py` runs once and refuses to overwrite its output.

---

## §6 What each outcome would mean

No registered verdict of an earlier study changes.

| Result | What may be said |
|---|---|
| CONFIRMED | "The two models rarely confirm invented names of the kinds tested. This argues against indiscriminate yes-saying." The false-alarm rate is printed beside the recognition shares of those two models. |
| UNDETERMINED | The shares stay, with the rate and its interval beside them, and no claim about a yes-habit in either direction. |
| FALSIFIED | The false-alarm rate and the corrected share appear wherever the shares do. "Recognized" becomes "confirmed when asked". Statements about single brands, such as the 45 of 48 low-inclusion brands recognized by every model, are withdrawn as evidence of knowledge. The gap between confirming and naming stays as an observation about answers. |

**What a pass does not show:** that any single yes rests on knowledge of the brand; that yes means a brand is well known, a question the obscure brands bear on; anything about Gemini 4 Argon, the six older models, or the open question used for premium spirits, which this study doesn't ask. The older closed codes of the same two models come from other days, and MC_Anchor is the only link to them.

---

## §7 Limitations

1. Two of the three t₄ and t₅ models can be tested.
2. Invented names stand in for real brands that a model doesn't know. The names come from two rules, and other rules could give other rates.
3. A few invented names may be in use (§3.3).
4. One run per name, as in the waves.
5. The premium-spirits question is left out. It cost about 100 times as much per name, and its answers are coded by a model that can't tell an invented history from a true one. **The false recognition behind the premium-spirits codes stays unmeasured.**
6. Which real brands are obscure was judged by the drafter.
7. Once deposited, the names are public, and a later wave needs new ones.

---

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection in those registries, and each registry carries its source-phase conflict-of-interest handling forward unchanged. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands — Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment) — characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for four registry brands used here (Chevrolet, BMW, Bentley, Eucerin; v0.62 DEVIATIONS Entry 0, Part F). The obscure real brands are new to the program, and brands known to belong to the Samsung group were removed before the draw. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

(The wording follows the v0.45 §8 and v0.64 §9 declarations as locked. Sentences about those studies' own designs are left out, the agency sentence drops Jack Daniel's because spirits aren't asked here, and the sentence on obscure brands is new. Source notes: `DEVIATIONS.md`, Entry 0.)

**Financial interests.** The research is self-funded. Third System, the author's research entity, began offering paid brand diagnostics based on this measure in December 2026, so the author has an interest in a pass.

**Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) drafted this pre-registration and its scripts and ran the web screen. Claude Fable 5.2, from the same vendor, is one of the measured models. Two further sessions of the same model reviewed r1 and r2, and the second checked 60 invented and 20 real names. No person checked the names or the code.

---

## §9 Lock procedure and change log

The steps are in `LOCK_STEPS.md`: the manifest, the commit and tag, the push, the anchor file, the deposit, the public random value, then the first call.

- **2026-12-22, r0 and r1.** First draft and self-review (commit `8e76fb45`).
- **2026-12-22, r2.** After the independent review and the pre-registrant's limit of $60. The matching study moved to its own registration, and the open spirits question was dropped with its judge. Invented names rose from 120 closed and 72 open to 240 closed, half of them plausible; obscure brands from 60 to 100. The web screen and the sourcing were done. The public random value replaced a seed taken from the commit, which its author could have chosen. Limits went from a pause at $60 and a higher stop to $40 and $60, and the window from January to now. The claims in §6 are narrower.
- **2026-12-22, r3.** After a second independent review, by another session of the same model. Forty names were added (240 to 280), each searched alone, because at a true rate of 0.05 both models would have been confirmed with probability 0.60 only. The reviewer's check of 60 names replaced the check planned for the pre-registrant. Two obscure brands were replaced. A second count treats unclear answers as yes. The scripts now refuse to run if a locked file differs from the tag, and the anchor file names the tag object, without which the collector would have refused to start. The study took the number v0.66, and its folder, scripts and tag were renamed.

---

## §10 Decisions for the pre-registrant

| # | Decision | Recommended default |
|---|---|---|
| 1 | Lock and run | Yes |
| 2 | Leave the premium-spirits question untested | Yes; say so in the paper |
| 3 | The bar of 0.10 | Keep |

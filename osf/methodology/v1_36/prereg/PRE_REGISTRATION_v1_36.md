# AIAS™ Presence Measurement Protocol: Pre-Registration v1.36 (matching check): how much brand-name matching misses, by an exhaustive rule-based check

**Revision r2, written on 2026-12-22 for the lock.** It is locked once the tag `v1.36-prereg-r2` is on origin. It is separate from the false-recognition study (v0.66) and isn't part of that study's lock. No answer of the fourth or fifth wave has been searched for the forms listed here; the few that were seen are in `DEVIATIONS.md`, Entry 1.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

**Cost:** nothing. No model and no person codes any answer. Written rules are applied to every archived answer, and no step after the lock needs a person's judgment.

**Lock target:** tag `v1.36-prereg-r2` on origin. **External anchor:** deposit at OSF `ec6wh`, folder `v1_36`, before the run.
**Pre-registrant:** Pablo Ulpiano González Castro

---

## §0 Plain summary

The program counts a brand as named in an answer when a script finds its registry name in the text. If a model writes "Mercedes" and the registry says "Mercedes-Benz", the script finds nothing and the brand's count is too low. This study applies a fixed list of other spellings and short names to all 1,080 archived answers of the fourth and fifth waves, lists every hit in public, and prints the published figures again with the misses added.

It gives a floor on what the script missed. A form nobody listed stays unseen.

## §1 What was known before the rules were written

1. **Faults found on invented strings.** An independent reviewer tested the matcher on made-up sentences. The non-breaking hyphen (U+2011), which some models use inside names, hides Mercedes-Benz, Rolls-Royce, La Roche-Posay, Audio-Technica and Fernet-Branca. The first four are also missed when written with a space. In premium spirits, "Rémy Martin" and "Patrón" are missed when the accent is a separate character. In the other four categories only the full registry name is matched, so short names such as Dior, Chanel, NYX, VW, Chevy and ZMF aren't found.
2. **An earlier fault, already corrected.** Typographic apostrophes were found and corrected in the published fifth-wave sensitivity analysis. "Corrected coding" below means that version; "original coding" means the locked one.
3. **The rules were tried on the third wave.** That wave has 180 answers from six older models, in which the script had found 909 names. The rules changed twice after the first try.
   - *First change.* "AT" was dropped as a form of Audio-Technica, and ambiguous forms and near misses were made to need a capital letter, because "grade" was counting for Grado. Those two changes left classes 1 and 2 as they were (1.0% before and after). They cut the share with doubtful classes from 4.6% to 2.4%, and in headphones from 14.2% to 3.1%, mostly near misses in lower case.
   - *Second change, after an independent review.* Nine forms, plural endings and the three-way result were added; none of them changed a share. Eight product names and descriptions left the list (§2.2). That cut the share with doubtful classes from 2.4% to 2.0%, and in cars from 1.8% to 0.5%.
   - *With the final rules* the result on that wave would be MET, narrowly: 9 names missed (1.0%) and 2.0% with the doubtful classes. Cosmetics is the closest to the bar, at 1.8% and 4.9%, and seven of the ten doubtful hits there and elsewhere are "MAC" and "L'Oréal". The hits are in `third_wave_hits_v1_36.csv`. The third wave is descriptive only.
   - The first reviewer's shorter pilot, with a different list, had found 19 more names beside 911 on the same wave, about 2%.
4. **Unknown until the run:** every count for the fourth and fifth waves. Those models are newer and may write names differently, so the third wave is weak evidence about them.

## §2 The check

### §2.1 Material

All 1,080 inclusion answers: 30 questions × 3 models × 3 runs × search off and on, in two waves (t₄ = v0.42, t₅ = v0.45). The models were Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon. The script checks the sha256 of both raw files and stops at any difference. Web addresses are removed first with the published coder's own function. The registries hold 112 brands.

### §2.2 Classes

| Class | What it catches | How it counts |
|---|---|---|
| 1. Typography | The registry name with another dash, space, apostrophe, accent or Markdown mark inside it, or a plural or possessive ending | Miss, both shares |
| 2. Other form | A listed form that points to one brand: "Mercedes", "VW", "Dior", "NYX" (95 forms) | Miss, both shares |
| 3. Ambiguous form | A listed form with other meanings: "MAC", "Final", "Armani", "Bombay" (37 forms); needs a capital, except "elf" | Upper share only |
| 4. Near miss | One letter off, or two for names of ten letters or more; needs a capital | Upper share only |
| 5. Unmatched names | Bold or list-leading text with no registry name or listed form | Listed with counts |
| 6. Doubtful find | A brand the script did find whose name is also a word or a place (19 brands, such as Mercury, Focal and Rhode), in lower case or before a telltale word; and "Estée Lauder" where it names the parent company | Listed with counts |

A brand counts at most once an answer, in the first class that fits. The forms are in `forms_v1_36.csv` and the code in `audit_v1_36.py`; both are fixed at the lock. The list was completed from the rules above and from public knowledge of the brands, without looking at an answer of the fourth or fifth wave.

**Products.** A product or sub-brand named without its brand ("a Civic", "the HD 600", "a Mustang", "Maybach") doesn't count as naming the brand, here or in the published measure. The first list held seven of these and a description, and left out many others; all eight were removed so that every brand is treated alike. A sentence that names a parent company ("owned by Estée Lauder Companies") is counted by the published measure as naming the brand; class 6 lists these.

A form thought of later goes into a separate, labelled table and never enters the rule.

### §2.3 The rule

`share = misses ÷ (names the script found + those misses)`

Two shares are computed on the corrected coding, overall and in each of the five categories. The **lower share** counts classes 1 and 2. The **upper share** adds classes 3 and 4. The result is:

- **MET** if the upper share is at most 0.05 overall and in every category;
- **NOT MET** if the lower share is above 0.05 overall or in any category;
- **BETWEEN** otherwise.

All 1,080 answers are read, so the shares are counts and carry no confidence interval. The bar of 0.05 is a judgment, fixed before the run. The original coding is reported beside it with no result.

### §2.4 Published figures, recomputed

Each figure is printed as published, with class 1 and 2 misses added, and with classes 1 to 4 added:

- every brand's inclusion rate, search off, in each wave; every brand that moves by 0.05 or more is named;
- the brands below one mention in six at t₄ (48 of 112), how many of them are still on the market (42 of 106) and how many all three models recognized (45), how many are still below at t₅ (46) and how many are new there (3);
- the pooled within-category rank correlations, t₄ with t₅ (0.968) and t₃ with t₄ (0.827).

Before this registration the script reproduced those seven published figures from the published coded tables, without opening an answer (`gate_v1_36.json`). Misses can only raise a rate. Class 6 finds are listed and never subtracted. No verdict of an earlier study changes. What the measurement paper must say is fixed in §2.6.

### §2.5 Output

`hits_v1_36.csv` lists every hit with its answer id, class, form and 60 characters either side (class 4 gives the words only). The others are `unmatched_names_v1_36.csv`, `rates_v1_36.csv` and `audit_v1_36.json`. `paper_text_v1_36.md` holds the text of §2.6, filled in by the script. The check runs once. The script refuses to start without this registration's tag on origin, if a locked file differs from the tag, without the anchor file, or if a result exists.

### §2.6 What the measurement paper must say

This holds for every result. "The measurement paper" is the program's paper on the inclusion rate, which prints the figures of §2.4. If it isn't yet submitted, the change is made before submission; if it is, at the first revision or in a dated note, whichever comes first. **The author has no discretion over it.**

1. *Always.* Section 3.3 of the paper gives the lower and upper share overall and by category, and the web appendix prints this table, filled in from `audit_v1_36.json`:

| Figure | Published | Misses added (classes 1, 2) | Upper (classes 1 to 4) |
|---|---|---|---|
| Brands below the inclusion floor, fourth wave, of 112 | 48 | from the run | from the run |
| Of these, still on the market, of 106 | 42 | from the run | from the run |
| Of these, recognized by all three models | 45 | from the run | from the run |
| Still below the floor at the fifth wave | 46 | from the run | from the run |
| Newly below the floor at the fifth wave | 3 | from the run | from the run |
| Rank correlation, fourth with fifth wave | 0.968 | from the run | from the run |
| Rank correlation, third with fourth wave | 0.827 | from the run | from the run |

2. *A count changes.* If any of the five counts differs from its published value with class 1 and 2 misses added, the recomputed count replaces it wherever the paper prints it, abstract included, and the published count follows in parentheses at first mention in each section. This applies under MET as well.
3. *A correlation changes.* If a correlation differs at two decimals, the text prints both. If it falls below the registered bar of 0.70 with class 1 and 2 misses added, the abstract and the discussion say that this result doesn't hold once known missed names are added. The registered verdict stays on record with that note. The published intervals aren't recomputed, and the text says so.
4. *Sentence by result, in Section 3.3:*
   - **MET:** "A registered rule-based check of all 1,080 answers of the fourth and fifth waves found that known spelling variants and short names, doubtful ones included, account for at most 5 percent of brand mentions in every category (lower share [a], upper share [b])."
   - **BETWEEN:** "A registered rule-based check of all 1,080 answers of the fourth and fifth waves found that clear variants account for [a] percent of brand mentions and that doubtful ones could raise this to [b] percent, above the 5 percent bar in [categories with their shares]. Inclusion rates of brands with short or ambiguous names are therefore low estimates."
   - **NOT MET:** "A registered rule-based check of all 1,080 answers of the fourth and fifth waves found that the published counts leave out [a] percent of brand mentions overall, above the 5 percent bar in [categories with their shares]. The rates printed here are the recomputed ones, and the published ones are in the web appendix."

   Here [a] and [b] are the shares over all categories.
5. *Brands.* Every brand whose rate moves by 0.05 or more in either wave is named in the web appendix with both rates. If a brand named in the paper as recognized but rarely mentioned is no longer below the floor, that example is removed.
6. *Limit, always printed:* "The check finds only the forms on its list, so it gives a floor on misses. No person coded a sample."

## §3 What was left out

A second part with AI models as coders was drafted and removed. It has no budget, and its last step asked the author to decide cells. If model coders are wanted later, they get their own registration.

## §4 What may not be said

| Result | May not be said |
|---|---|
| MET | That the matching is accurate or validated, or that at most 5% of all mentions were missed |
| BETWEEN | That the bar was met, or that the doubtful forms were all misses |
| NOT MET | That the published rankings are wrong, unless the recomputed figures show it |

The words "accurate", "recall", "precision", "independent coders" and "human-validated" aren't used for this check.

## §5 Limitations

- The share missed is a floor. Class 5 shows some of what was left out, and nobody codes it.
- The forms were listed by the AI model that drafted this study, which knew the matcher's faults. Another list would give another number. The two independent reviewers were sessions of the same model.
- Classes 1 and 2 can be wrong too. "Mercedes" in a list of first names would count. The public hit list lets a reader check.
- "Giorgio Armani" and "Dior" may mean the fashion house. In answers about beauty products they're taken as the beauty line.
- Doubtful hits can be false ("Grade" at the start of a line for Grado, "Krave Beauty" for Rare Beauty). They count in the upper share, which makes MET harder.
- Whether a brand was *recommended* or only mentioned isn't checked.
- The recognition answers aren't checked here.

## §6 Lock procedure and change log

The steps are in `LOCK_STEPS.md`: manifest, commit and tag, push, anchor file, deposit, then `audit_v1_36.py --run`. The third-wave table is in the lock. Nothing uses a random draw. A run that stops before `audit_v1_36.json` is written is logged in DEVIATIONS with its cause before it is repeated.

- **2026-12-22, r1.** First draft, with an optional part on model coders.
- **2026-12-22, r2.** After an independent review. The result became three-way, so that likely misses such as "MAC" count in the decision. The measurement paper's wording was fixed for every result (§2.6). The part on model coders was removed. Forms were completed, and products named without their brand were removed. The manifest, the anchor step and the guards were added. The study took the number v1.36.

## §7 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study recounts archived answers against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection in those registries, and each registry carries its source-phase conflict-of-interest handling forward unchanged. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands — Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment) — characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F). Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

(The wording follows the false-recognition study's declaration of the same date. Jack Daniel's is back in the agency sentence because premium spirits are counted here, and the sentence on obscure brands is out. Source notes: `DEVIATIONS.md`, Entry 0.)

**Financial interests.** The research is self-funded. Third System, the author's research entity, began offering paid brand diagnostics based on this measure in December 2026, so the author has an interest in a pass.

**Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) drafted this pre-registration, the forms and the scripts. Two independent sessions of the same model reviewed it; the first proposed the design of the check and the second the three-way result and the wording of §2.6. No person checked the forms or the code. Claude Fable 5.2, from the same vendor, wrote a third of the answers.

## §8 Decision for the pre-registrant

Lock and run: yes or no.

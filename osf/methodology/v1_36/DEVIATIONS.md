# v1.36 (matching check): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on inference.

## Entry 0 (ex ante, 2026-12-22): conflict-of-interest handling

**Carried forward.** The study recounts archived answers about the 112 registry brands of v0.19 to v0.23 and adds none. The handling of record is carried unchanged; the full declaration is §7 of the pre-registration.

| Item | Text of record | Source, as read on 2026-12-22 |
|---|---|---|
| Headphones, AKG and Denon | "AKG is Samsung-owned since 2016. The author's COI declaration names Samsung; including AKG would invite the kind of reviewer suspicion AIAS™ 1.0 does not need to absorb." AKG was removed from the short list and Denon substituted before the v0.19 lock. | `osf/v19/PRE_REGISTRATION_v0_19.md` §2.3 and Declaration of interest, at tag `v0.45-scored` |
| Headphones, correction of 2026-11-10 | "Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025 [...] the v0.19 headphones registry therefore includes one Samsung-group brand." | v0.45 pre-registration §8, at tag `v0.45-prereg-r1` |
| Cars, tier-2/3 supply | Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment); "non-competitive supply relationships"; "no operational restriction on registry composition was imposed" | v0.22 paper, Declarations (`papers/v0_22/v0_22_ssrn_paper_draft.md`), and the conflict-of-interest note of `prereg/v0_22_automotive_content.py`, both at tag `v0.45-scored` |
| Supply ties found since (Tesla, Hyundai) and agency ties (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin) | Disclosed; non-competitive or agency only; no restriction on registry composition | v0.64 pre-registration §9, at tag `v0.64-prereg-r3` |

**Record note.** The program's standing instructions place the AKG substitution in "v0.19 DEVIATIONS Entry 1". The file `osf/v19/DEVIATIONS.md` read at tag `v0.45-scored` has one entry, on recognition saturation, and doesn't mention AKG. This study therefore cites the v0.19 pre-registration. The v0.22 "DEVIATIONS Entry 0 (Part B)" was not found as a separate file at that tag and is cited only through the v0.22 paper.

**New in this study.**
1. *Denon and the agency brands.* They stay in the counts. A miss can only raise a brand's rate, so `rates_v1_36.csv` shows every change for them as for any other brand.
2. *Whose interest.* The author has an interest in a pass, since published figures and a paid service rest on this matching. The rule and the forms are fixed before any fourth- or fifth-wave answer is searched, and every hit is public.
3. *Model vendors.* Nothing compares vendors. The hit list shows the model behind each answer.

## Entry 1 (ex ante, 2026-12-22): what was seen before the lock

- The matcher's faults were found by a reviewer on invented strings (pre-registration §1, item 1).
- The drafting session had seen a few fifth-wave answers while checking the record format, and the first reviewer had seen the opening lines of one, about headphones in general. The reviewer had also used the published coded tables to list low-rate brands with a short name (Dior Beauty, Chanel Beauty, Clé de Peau Beauté, Tom Ford Beauty, Milani Cosmetics), and those forms are on the list. Earlier analyses of the program ran the registry matcher over both waves. None of them searched for the forms listed here, as far as the records read show.
- The rules were tried on the third wave's 180 answers and changed twice after that. The numbers before and after are in the pre-registration, §1, item 3.
- For a part since removed, a script measured the length of the fourth- and fifth-wave answers in characters. It searched no text and showed none.
- The published coded tables of both waves were read to reproduce seven published figures.

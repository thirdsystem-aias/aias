# Instrument-accuracy study (provisional name): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on inference.

## Entry 0 (ex ante, written with the draft on 2026-12-22): conflict-of-interest handling

**Carried forward.** The study asks about the 112 registry brands of v0.19 to v0.23 again and re-reads archived answers about them. It selects no new registry brand. The handling of record is carried unchanged from the source records below; the full declaration is §9 of the pre-registration.

| Item | Text of record | Source, as read on 2026-12-22 |
|---|---|---|
| Headphones, AKG and Denon | "AKG is Samsung-owned since 2016. The author's COI declaration names Samsung; including AKG would invite the kind of reviewer suspicion AIAS™ 1.0 does not need to absorb." AKG was removed from the short list and Denon substituted before the v0.19 lock. | `osf/v19/PRE_REGISTRATION_v0_19.md` §2.3 and Declaration of interest, at tag `v0.45-scored` |
| Headphones, correction of 2026-11-10 | "Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025 [...] the v0.19 headphones registry therefore includes one Samsung-group brand." | v0.45 pre-registration §8, at tag `v0.45-prereg-r1` |
| Cars, tier-2/3 supply | Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment); "non-competitive supply relationships"; "no operational restriction on registry composition was imposed" | v0.22 paper, Declarations (`papers/v0_22/v0_22_ssrn_paper_draft.md`), and the conflict-of-interest note of `prereg/v0_22_automotive_content.py`, both at tag `v0.45-scored` |
| Supply ties found since (Tesla, Hyundai) and agency ties (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin) | Disclosed; non-competitive or agency only; no restriction on registry composition | v0.64 pre-registration §9, at tag `v0.64-prereg-r3` |

**Record note.** The program's standing instructions place the AKG substitution in "v0.19 DEVIATIONS Entry 1". The file `osf/v19/DEVIATIONS.md` read at tag `v0.45-scored` has one entry, on recognition saturation, and doesn't mention AKG. This study therefore cites the v0.19 pre-registration. The v0.22 "DEVIATIONS Entry 0 (Part B)" was not found as a separate file at that tag and is cited only through the v0.22 paper.

**New in this study.**
1. *Invented names* belong to no company. The lock-day web screen rejects any name found in use.
2. *Obscure real brands* are new brands in the program. The lock-day list excludes any brand owned by the Samsung group, Harman International included, and each row records that check (`declared_group` must read "no"; the build script refuses otherwise).
3. *What could favor whom.* Part A scores the models, and Part B scores the program's own software. No outcome ranks a brand against another. The author has an interest in both parts passing, since the program's published figures and a paid service rest on this instrument. For that reason the coders are independent of the author and see no machine code, and the coding samples can't be known before the lock (pre-registration §4.3).
4. *Model vendors.* Samsung Electronics has commercial relationships with, or has been reported in talks with, the developers of the measured models (v0.64 pre-registration §9). No comparison between vendors is tested.

## Contingencies declared before any call

Using one of these is logged here before its effect: the obscure arm dropped because it couldn't be sourced; a series model retired or served by another model (§3.4); an invented name found to be real after collection (§5.4); a coder replaced (§4.4).

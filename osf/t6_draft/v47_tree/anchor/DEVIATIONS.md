# v0.47 (t6 wave): DEVIATIONS

Every change after the lock gets an entry: id, date, ex ante or ex post, what, why, effect on inference. Hypotheses, thresholds, tests and seeds do not change after the lock; anything added later is exploratory.

## Entry 0 (ex ante, written with the locking revision of the pre-registration)

**Conflict-of-interest handling carried forward.** v0.47 re-asks t₄'s and t₅'s questions against the registries fixed in v0.19–v0.23 and performs no new brand selection. The handling of record for each registry is carried forward from its source phase and set out in the pre-registration's §8: the v0.19 substitution of AKG by Denon (v0.19 DEVIATIONS Entry 1) and the November 10, 2026 correction on Denon's ownership; the v0.22 tier-2/3 supply-chain screen (v0.22 DEVIATIONS Entry 0, Part B) and the two supply ties found since (v0.46 DEVIATIONS Entry 0); and the six brands of Part F of v0.62's Entry 0, for which the sensitivity S-COI (§2.9) reports every Presence result without them. The wording follows v0.64 §9 at tag `v0.64-prereg-r3`. No registry, probe or rule changes. The handling is not a finding that no brand carries a disclosed relationship; §8 lists those that do.

**Contingencies declared before any t₆ call** (pre-registration §4.3, §4.5, §5.1): the replacement rule for a model retired or no longer served under its ID, with GPT-6.3 Astra as rule 2's replacement for GPT-6 Astra; the projection pause and the $80 and $100 rules with the answers declared in advance for each pause; the collection guards of §4.4; the carried J1 judge. Using any of them is logged here as an entry before its effect, with the record that triggered it.

## Entry 1 (ex ante, written with the locking revision): the provider slot is the unit of the t₄ → t₆ tests (decision D12)

v0.45 §4.3 rule 3 keeps a replacement model out of every t₄ → t₆ test. The pre-registrant decided on 2026-12-12 to read the provider slot as the unit: Google's slot is compared across waves (Gemini 4 Argon at t₄ and t₅, Gemini 4 Carbon at t₆) and every verdict that includes it is labelled "model changed (Google slot)", the rule of study v1.34's D3. This departs from rule 3. Effect on inference: `H_Stab3m_Consistency` is measurable; a sensitivity without the slot is reported as a descriptive (§2.9 item 4). No threshold or seed changes.

## Entry 2 (ex ante, written with the locking revision): Google's search-on calls are not made (D15)

Budget decision R2-D (2026-12-12): Gemini 4 Carbon is asked in the search-off condition S0 only (202 calls); the search-on tests use Claude Fable 5.2 and GPT-6 Astra and carry the label "reduced panel". Effect on inference: `H_Stab3m_Search_Presence` runs on Claude Fable 5.2 and GPT-6 Astra at both waves (the models common to t₄ and t₆), and no series test runs on search-on answers (the S1 ρ₄₅ in §2.9 item 4 is descriptive). Only study v1.22's carried Grounding verdict has three models at t₄ against two at t₆, and it carries the label "reduced panel at t6".

## Entry 3 (ex ante, written with the locking revision): availability record carries study v1.34's tag, record only (D17, D1)

The availability record written on 2027-02-11 carries the field `v1_34_prereg` (tag and whether it is on origin). The field is recorded and never enforced: t₆ collects on schedule whether it is true or false, and MC_Available reports it. Effect on inference: none.

## Entry 4 (carried; ex ante): sensitivity S-Q, typographic quotes normalised

Carried from v0.45 DEVIATIONS Entry 2 and run on t₆ as on t₄ and t₅, as a sensitivity beside the primary coding (`sensitivity/quotes_v0_47.py`). The locked coding stays primary and S-Q never replaces a primary verdict.

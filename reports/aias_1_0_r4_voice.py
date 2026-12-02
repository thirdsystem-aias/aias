"""
AIAS 1.0 report r4 (TS-SY-AIAS1.0-r4): the wording changes to Pablo's voice (book voice guide v1.4;
Pablo, Sun Nov 29, 2026, 8:12 am, and his go for r4 at 10:29 pm). No em dashes, no flagged words,
no "X, not Y" / "not only" contrasts. Every number is unchanged.
The last block (Pablo, Tue Dec 1, 2026) adds the v0.21 post-attrition δ and n beside the all-brand
δ; it removes or changes no number.

The published r3 text stays as it is in aias_1_0_content.py (tag aias-1-0-report-locked-r3, fd89ee6),
in build_report_aias_1_0.py's HERO_FIGURE_CAPTIONS and in the shared boilerplate; the r4 builder
applies these rewrites to copies at build time. Each entry is (old, new, n): `old` must occur in
exactly n of the report's strings, once in each, or the build stops, so a change to the source
text can never be rewritten silently. This list is the complete record of r4's wording changes
to r3's text (the dated What's next line and the design v2 page furniture are in the builder).
"""

REWRITES = [
    # --- standfirst, lead deck and summary -------------------------------------------------
    ("AIAS™ measures AI Availability — the probability that an AI intermediary retrieves, recommends, "
     "or selects a brand in a category-anchored decision context — as a third measurable channel",
     "AIAS™ measures AI Availability (the probability that an AI intermediary retrieves, recommends, "
     "or selects a brand in a category-anchored decision context) as a third measurable channel", 2),
    ("anchored across five substrate families — kitchenware, indie fragrance, audiophile electronics, "
     "skincare, and cosmetics — as a measurable third channel",
     "anchored across five substrate families (kitchenware, indie fragrance, audiophile electronics, "
     "skincare, and cosmetics) as a measurable third channel", 1),
    ("their channel signature tracks Identity Load — Estée Lauder and Clinique canonical-pure",
     "their channel signature tracks Identity Load: Estée Lauder and Clinique canonical-pure", 1),
    ("comparability discipline — verdicts are properties", "comparability discipline: verdicts are properties", 1),
    ("its channel signature tracks Identity Load — Estée Lauder and Clinique surface canonical-pure",
     "its channel signature tracks Identity Load: Estée Lauder and Clinique surface canonical-pure", 1),
    ("can be managed separately — Rare Beauty’s 1:17 R_cat:R_cult split is the textbook diagnostic.",
     "can be managed separately; Rare Beauty’s 1:17 R_cat:R_cult split is the textbook diagnostic.", 1),
    ("(three Cell B cases — Rare Beauty, Huda Beauty, Kylie Cosmetics)",
     "(three Cell B cases: Rare Beauty, Huda Beauty, Kylie Cosmetics)", 1),
    ("The channel signature tracks Identity Load — prestige and heritage cosmetics",
     "The channel signature tracks Identity Load: prestige and heritage cosmetics", 1),
    ("Recall is 17/18 — a 1:17 split", "Recall is 17/18, a 1:17 split", 1),
    ("Canonical Recall responds to authority surfaces — editorial coverage",
     "Canonical Recall responds to authority surfaces: editorial coverage", 1),
    ("Cultural Recall responds to discourse density — social-media volume",
     "Cultural Recall responds to discourse density: social-media volume", 1),
    ("AIAS™ 1.0 names the Presence component of the AIAS construct, not the full six-component composite.",
     "AIAS™ 1.0 names the Presence component of the AIAS construct. It does not name the full "
     "six-component composite.", 1),
    ("The consumer-behavior correlate of AI Availability — whether AI Availability scores predict "
     "consideration, search, or purchase behavior — is plausible",
     "The consumer-behavior correlate of AI Availability (whether AI Availability scores predict "
     "consideration, search, or purchase behavior) is plausible", 1),
    # --- What we measured -----------------------------------------------------------------------
    ("comparability discipline — verdicts produced in any one phase",
     "comparability discipline: verdicts produced in any one phase", 2),
    ("<b>Phase A — Recognition.</b>", "<b>Phase A: Recognition.</b>", 1),
    ("Recognition component of AI Availability — a brand with C_P = 6",
     "Recognition component of AI Availability: a brand with C_P = 6", 1),
    ("<b>Phase B — Recall, two-channel decomposition.</b>", "<b>Phase B: Recall, two-channel decomposition.</b>", 1),
    ("(R_cat — best brands", "(R_cat: best brands", 1),
    ("(R_cult — most popular brands", "(R_cult: most popular brands", 1),
    ("(C_P ≥ 5 ∧ R_cat ≤ 2) — named after", "(C_P ≥ 5 ∧ R_cat ≤ 2), named after", 1),
    ("(R_cat ≥ 5 ∧ R_cult ≤ 2) — prestige and authority-anchored brands cluster here.",
     "(R_cat ≥ 5 ∧ R_cult ≤ 2); prestige and authority-anchored brands cluster here.", 1),
    ("(R_cat ≤ 2 ∧ R_cult ≥ 5) — celebrity-DTC and discourse-driven brands cluster here.",
     "(R_cat ≤ 2 ∧ R_cult ≥ 5); celebrity-DTC and discourse-driven brands cluster here.", 1),
    ("<b>Methodology v1.6 — three increments.</b>", "<b>Methodology v1.6: three increments.</b>", 1),
    ("(kitchenware family — Cell A heritage", "(kitchenware family: Cell A heritage", 1),
    ("(two-cell uniform-IL design — Heritage and Boutique", "(two-cell uniform-IL design: Heritage and Boutique", 1),
    ("locked its 24-brand panel — eight brands per cell × three cells, or twelve per cell × two cells "
     "for v0.19 — at pre-registration",
     "locked its 24-brand panel (eight brands per cell × three cells, or twelve per cell × two cells "
     "for v0.19) at pre-registration", 1),
    ("All artifacts — pre-registrations, acquisition data, scoring code, verdict outputs, reference "
     "vocabularies — are deposited",
     "All artifacts (pre-registrations, acquisition data, scoring code, verdict outputs, reference "
     "vocabularies) are deposited", 1),
    # --- Finding 01 -------------------------------------------------------------------------------
    ("AI Availability is anchored, not provisional.", "AI Availability is anchored and no longer provisional.", 1),
    ("dissociation pattern — named Iwachu after the Japanese kitchenware brand that anchored the first "
     "case — and surfaced",
     "dissociation pattern (named Iwachu after the Japanese kitchenware brand that anchored the first "
     "case) and surfaced", 1),
    ("was the substrate-shape case — a uniform-Identity-Load substrate",
     "was the substrate-shape case: a uniform-Identity-Load substrate", 1),
    ("The Type 2 dissociation pattern — cultural-channel-preferred Recall, defined as R_cat ≤ 2 and "
     "R_cult ≥ 5 — was pre-registered",
     "The Type 2 dissociation pattern (cultural-channel-preferred Recall, defined as R_cat ≤ 2 and "
     "R_cult ≥ 5) was pre-registered", 1),
    ("(v0.20 skincare, Cell A — prestige;", "(v0.20 skincare, Cell A, prestige;", 1),
    ("(v0.21 cosmetics, Cell C — drugstore/mass;", "(v0.21 cosmetics, Cell C, drugstore/mass;", 1),
    ("the panel-design cell it was placed in — supply-side tier classification",
     "the panel-design cell it was placed in; supply-side tier classification", 1),
    ("candidates for prospective measurement — v0.22 and successor phases under the same v1.6 lock — and",
     "candidates for prospective measurement (v0.22 and successor phases under the same v1.6 lock), and", 1),
    ("Construct validity — whether AI Availability scores predict downstream consumer behavior such as "
     "consideration, search, or purchase — is Phase 3",
     "Construct validity (whether AI Availability scores predict downstream consumer behavior such as "
     "consideration, search, or purchase) is Phase 3", 1),
    # --- Finding 02 -------------------------------------------------------------------------------
    ("absent from the v0.21 panel — the panel was tier-balanced at 8 brands per cell × 3 cells = 24 "
     "brands, drawn from prestige, celebrity-DTC/cult, and drugstore/mass tiers — but appeared",
     "absent from the v0.21 panel (the panel was tier-balanced at 8 brands per cell × 3 cells = 24 "
     "brands, drawn from prestige, celebrity-DTC/cult, and drugstore/mass tiers) but appeared", 1),
    ("sort the brands by Identity Load — prestige and heritage cosmetics",
     "sort the brands by Identity Load: prestige and heritage cosmetics", 1),
    ("The phantom layer is not panel-incidental; it is substrate-structural.",
     "The phantom layer is substrate-structural and isn’t an incidental product of the panel.", 1),
    ("cross-validated by the market-share list — designed to break",
     "cross-validated by the market-share list, designed to break", 1),
    ("is calibrated on cosmetics, not yet replicated across substrates.",
     "is calibrated on cosmetics and hasn’t yet been replicated across substrates.", 1),
    ("that test is v0.22+ future work — prospective phases", "that test is v0.22+ future work: prospective phases", 2),
    # --- Finding 03 -------------------------------------------------------------------------------
    ("R_cat responds to authority surfaces — editorial coverage, expert recommendation, category-best "
     "curation, professional certification, dermatologist endorsement, makeup-artist recommendation.",
     "R_cat responds to authority surfaces (editorial coverage, expert recommendation, category-best "
     "curation, professional certification, dermatologist endorsement, makeup-artist recommendation).", 1),
    ("R_cult responds to discourse density — social-media volume, celebrity endorsement, viral content, "
     "community-curated cult-tier discourse, founder-identity association.",
     "R_cult responds to discourse density (social-media volume, celebrity endorsement, viral content, "
     "community-curated cult-tier discourse, founder-identity association).", 1),
    ("With Recognition saturated at C_P = 6/6 — universally categorized as a cosmetics brand by every "
     "panel intermediary — the brand’s",
     "With Recognition saturated at C_P = 6/6 (universally categorized as a cosmetics brand by every "
     "panel intermediary), the brand’s", 1),
    ("share a brand-positioning profile — celebrity-DTC cosmetics with founder-identity association at "
     "the substrate’s high-Identity-Load tier — and the Type 2",
     "share a brand-positioning profile (celebrity-DTC cosmetics with founder-identity association at "
     "the substrate’s high-Identity-Load tier), and the Type 2", 1),
    ("The audit is the diagnostic, not the prescription — but the audit surfaces a structural distinction",
     "The audit is the diagnostic, and the prescription comes after it. What the audit surfaces is a "
     "structural distinction", 1),
    ("The Type 1 pattern — canonical-channel-preferred Recall, R_cat ≥ 5 and R_cult ≤ 2 — surfaces",
     "The Type 1 pattern (canonical-channel-preferred Recall, R_cat ≥ 5 and R_cult ≤ 2) surfaces", 1),
    ("a brand near the Iwachu region — high Recognition with low Recall in both channels — has a "
     "different question — why the categorical",
     "a brand near the Iwachu region (high Recognition with low Recall in both channels) has a "
     "different question, namely why the categorical", 1),
    # --- Finding 04 -------------------------------------------------------------------------------
    ("(Cell A, medium IL — established", "(Cell A, medium IL: established", 1),
    ("(Cell B, high IL — strong", "(Cell B, high IL: strong", 1),
    ("(Cell C, low IL — distribution-led", "(Cell C, low IL: distribution-led", 1),
    ("Regime 4 conditions — a separation", "Regime 4 conditions, a separation", 1),
    ("CI [+4.75, +10.25] — the program’s strongest", "CI [+4.75, +10.25], the program’s strongest", 1),
    ("CI [−6.00, −0.25] — the canonical channel leads", "CI [−6.00, −0.25]: the canonical channel leads", 1),
    ("CI [−0.50, +3.25] — between Cell A and Cell B", "CI [−0.50, +3.25], between Cell A and Cell B", 1),
    ("overlapping zero — clinical and heritage", "overlapping zero: clinical and heritage", 1),
    ("coherent cross-phase question — the v1.5 two-channel decomposition",
     "coherent cross-phase question; the v1.5 two-channel decomposition", 1),
    ("itself diagnostic information — the brand is operating", "itself diagnostic information: the brand is operating", 1),
    ("social-media leverage uncharacteristic", "social-media strength uncharacteristic", 1),
    ("Identity Load is operationalized through the substrate’s panel design, not through "
     "independently-measured consumer perceptions of the brand. The moderator operates on the "
     "panel-design construction, not on a separately-measured consumer-side construct of brand identity.",
     "Identity Load is operationalized through the substrate’s panel design; it isn’t drawn from "
     "independently-measured consumer perceptions of the brand. The moderator operates on the "
     "panel-design construction and uses no separately-measured consumer-side construct of brand identity.", 2),
    # --- Finding 05 -------------------------------------------------------------------------------
    ("uniformly saturated — every brand recognized as a category member by every panel intermediary, "
     "in every cell — is routed",
     "uniformly saturated (every brand recognized as a category member by every panel intermediary, "
     "in every cell) is routed", 1),
    ("in Cell A, Cell B, and Cell C — a substrate where", "in Cell A, Cell B, and Cell C, a substrate where", 1),
    ("would have collapsed the verdict — Increment 1 preserves", "would have collapsed the verdict: Increment 1 preserves", 2),
    ("lives entirely in Recall — a vocabulary distinction", "lives entirely in Recall, a vocabulary distinction", 1),
    ("makes Identity-Load asymmetry an audit input, not an inferred property — the audit returns",
     "makes Identity-Load asymmetry a measured audit input: the audit returns", 1),
    ("the operational layer is what each new prospective phase consumes, not what each new phase has to "
     "first redefine.",
     "the operational layer is what each new prospective phase consumes, so no new phase has to "
     "redefine it first.", 1),
    ("AIAS™ 1.0 names the Presence component of the AIAS construct, not the full multi-component composite. ",
     "AIAS™ 1.0 names the Presence component of the AIAS construct. It does not name the full "
     "multi-component composite. ", 1),
    ("six measurable dimensions — Presence, Ranking, Consistency, Coverage, Grounding, Sentiment — and positions",
     "six measurable dimensions (Presence, Ranking, Consistency, Coverage, Grounding, Sentiment) and positions", 1),
    ("the boundary is the program’s credibility asset — what AIAS 1.0 measures is what it claims to "
     "measure, and the multi-year roadmap is signposted, not over-claimed.",
     "the boundary is the program’s credibility asset: what AIAS 1.0 measures is what it claims to "
     "measure, and the multi-year roadmap is signposted without being over-claimed.", 1),
    # --- Five propositions, anchored, and Proposition interpretation ---------------------------
    ("The detailed interpretation of each — what it means, what it does not mean — follows",
     "The detailed interpretation of each (what it means, what it does not mean) follows", 1),
    ("by 7.13 mentions on average — the strongest", "by 7.13 mentions on average, the strongest", 1),
    ("The synthesis claims measurability — that AI Availability can be measured under a falsifiable "
     "pre-registered protocol with cross-substrate replicability — not predictive validity against "
     "behavioral outcomes.",
     "The synthesis claims measurability: that AI Availability can be measured under a falsifiable "
     "pre-registered protocol with cross-substrate replicability. It does not claim predictive validity "
     "against behavioral outcomes.", 1),
    ("is itself a moving question — emerging brands", "is itself a moving question: emerging brands", 1),
    ("is the calibration anchor — the substrate where", "is the calibration anchor: the substrate where", 1),
    ("the diagnostic is the audit surface, not the prescription.",
     "the diagnostic is the audit surface, and the prescription is a separate step.", 1),
    ("Identity Load — operationalized through the substrate’s panel design — empirically predicts",
     "Identity Load, operationalized through the substrate’s panel design, empirically predicts", 1),
    ("expected asymmetry directly — deviation from expectation", "expected asymmetry directly; deviation from expectation", 1),
    ("surfaced substrate-specific architecture — the cell where canonical authority concentrates is "
     "substrate-dependent, not panel-design-invariant.",
     "surfaced substrate-specific architecture: the cell where canonical authority concentrates is "
     "substrate-dependent, and the panel design alone doesn’t fix it.", 1),
    ("would extend the protocol further — the program’s methodology arc is ongoing, not closed.",
     "would extend the protocol further; the program’s methodology arc is still ongoing.", 1),
    ("AIAS™ 1.0 names the Presence component of the AIAS construct, not the full multi-component "
     "composite — and the version-number arc",
     "AIAS™ 1.0 names the Presence component of the AIAS construct. It does not name the full "
     "multi-component composite, and the version-number arc", 1),
    # --- Limitations --------------------------------------------------------------------------------
    ("evaluated at acquisition time, not permanent properties of the substrate.",
     "evaluated at acquisition time. They aren’t permanent properties of the substrate.", 1),
    ("carryforward at v0.16 — where Japanese-language category-bound discourse surfaced different brand "
     "mention patterns than English-language responses for the same substrate — is the program’s",
     "carryforward at v0.16 (where Japanese-language category-bound discourse surfaced different brand "
     "mention patterns than English-language responses for the same substrate) is the program’s", 1),
    ("supply-side tier classification — a drugstore/mass brand should sit in Cell C, a celebrity-DTC "
     "brand in Cell B, a prestige brand in Cell A — and a brand",
     "supply-side tier classification (a drugstore/mass brand should sit in Cell C, a celebrity-DTC "
     "brand in Cell B, a prestige brand in Cell A), and a brand", 1),
    ("useful at the aggregate level — the IL gradient holds for cell-typical brands — but brand managers",
     "useful at the aggregate level (the IL gradient holds for cell-typical brands), but brand managers", 1),
    ("bounded to v0.20 and v0.21 — the only phases", "bounded to v0.20 and v0.21, the only phases", 1),
    ("The boundary is methodology discipline, not data — extending Increments 2 and 3",
     "The boundary is set by methodology discipline: extending Increments 2 and 3", 1),
    ("plausible on theoretical grounds — the Ehrenberg-Bass canon’s logic implies that availability "
     "constructs should be load-bearing for category buying — but the present program",
     "plausible on theoretical grounds (the Ehrenberg-Bass canon’s logic implies that availability "
     "constructs should be load-bearing for category buying), but the present program", 1),
    ("with anchored measurability and bounded scope, not as a predictor of downstream consumer behavior",
     "with anchored measurability and bounded scope, and shouldn’t use it as a predictor of downstream "
     "consumer behavior", 1),
    # --- What's next ------------------------------------------------------------------------------
    ("a different IL-gradient shape — brand identity carries", "a different IL-gradient shape: brand identity carries", 1),
    ("Predictive validity against behavioral outcomes — whether AI Availability scores predict consumer "
     "behavior such as consideration, search, or purchase — is the discipline’s",
     "Predictive validity against behavioral outcomes (whether AI Availability scores predict consumer "
     "behavior such as consideration, search, or purchase) is the discipline’s", 1),
    ("substrate phases — Japanese, Spanish, Mandarin, and others selected on substrate-availability "
     "grounds — will test",
     "substrate phases (Japanese, Spanish, Mandarin, and others selected on substrate-availability "
     "grounds) will test", 1),
    ("varying the panel — substituting providers, varying panel size, testing single-provider panels "
     "against multi-provider panels — will supply",
     "varying the panel (substituting providers, varying panel size, testing single-provider panels "
     "against multi-provider panels) will supply", 1),
    ("downstream consumer behavior — until that work ships, brand managers",
     "downstream consumer behavior. Until that work ships, brand managers", 1),
    # --- figure captions (build_report_aias_1_0.HERO_FIGURE_CAPTIONS) ----------------------------
    ("appear exclusively in canonical-channel frames — the authority pathway: prestige and heritage cosmetics.",
     "appear exclusively in canonical-channel frames (the authority pathway: prestige and heritage cosmetics).", 1),
    ("appears exclusively in cultural-channel frames — the discourse pathway: celebrity, DTC, and cult brands.",
     "appears exclusively in cultural-channel frames (the discourse pathway: celebrity, DTC, and cult brands).", 1),
    ("(R_cat = 1, R_cult = 17 — the program's textbook", "(R_cat = 1, R_cult = 17; the program's textbook", 1),
    ("Type 2 anchors — La Mer (v0.20 Cell A) and e.l.f. Cosmetics (v0.21 Cell C) — establish",
     "Type 2 anchors, La Mer (v0.20 Cell A) and e.l.f. Cosmetics (v0.21 Cell C), establish", 1),
    ("(clinical authority lives in mass tier, not prestige).",
     "(clinical authority lives in mass tier; prestige doesn’t carry it).", 1),
    # --- shared boilerplate (same rewrites as the AIAS 2.0 r4 report and branch report-boilerplate-voice)
    ("brands compete not only for human attention but for inclusion within AI-generated outputs.",
     "brands compete for human attention and also for inclusion within AI-generated outputs.", 1),
    ("Construct validity — the correlation between AI Availability and consumer behavior — has not yet "
     "been established",
     "Construct validity, the correlation between AI Availability and consumer behavior, has not yet "
     "been established", 1),
    # --- post-attrition delta beside the all-brand delta (Pablo, Tue Dec 1, 2026, 4:41 am) ----------
    # The locked rule (v1.6 section 3.3) first drops brands with zero Phase B mentions. v0.21 numbers
    # from osf/v21/v21_verdicts.json, delta = mean(R_cult) - mean(R_cat): Cell A -3.125 on 8 brands,
    # -3.571 on 7 (Chantecaille 0/0 dropped); Cell C +1.000 on 8, +2.000 on 4 (n < 5, not evaluable);
    # Cell B +7.125 on 8 either way. Additions only: every r3 number and verdict stays as printed.
    ("Cell A δ = −3.13 with CI [−6.00, −0.25]: the canonical channel leads in the medium-IL prestige "
     "cell, as the IL gradient predicts. Cell C δ = +1.00 with CI [−0.50, +3.25], between Cell A and "
     "Cell B, satisfying the monotonic-gradient check.",
     "Cell A δ = −3.13 on all 8 brands, with CI [−6.00, −0.25]: the canonical channel leads in the "
     "medium-IL prestige cell, as the IL gradient predicts. The locked rule first drops brands with "
     "zero mentions. Chantecaille had none, so Cell A δ = −3.57 on the other 7, with CI [−6.57, "
     "−0.57]. Cell C δ = +1.00 on all 8 brands, with CI [−0.50, +3.25], between Cell A and Cell B, "
     "satisfying the monotonic-gradient check on all eight brands. After the drop Cell C keeps four brands "
     "(δ = +2.00), too few for the rule to evaluate.", 1),
    ("Cell A δ = −3.13 (CI [−6.00, −0.25]), Cell C δ = +1.00 (CI [−0.50, +3.25]), monotonic-gradient "
     "check satisfied.",
     "Cell A δ = −3.13 (CI [−6.00, −0.25]) on all 8 brands and −3.57 (CI [−6.57, −0.57]) after the "
     "locked rule drops zero-mention brands (n 7), Cell C δ = +1.00 (CI [−0.50, +3.25]) on all 8 "
     "brands and +2.00 after the drop (n 4), monotonic-gradient check satisfied on all eight brands; after "
     "the locked attrition Cell C keeps four brands, so the check is not evaluable and the verdict rests "
     "on Cells A and B.", 1),
    # P4 row (r5 fix, Tue Dec 1, 2026): Cell C's post-attrition CI [−1.25, +6.25] includes zero, so the
    # closing sentence names Cells A and B; the signed CI is labelled as δ's (the row prints magnitudes).
    ("Cell A canonical-led by 3.13; Cell C balanced. All three cells matched the IL-gradient prediction "
     "with confidence-interval margin.",
     "Cell A canonical-led by 3.13 on all 8 brands and by 3.57 after zero-mention brands drop (n 7, δ CI "
     "[−6.57, −0.57]); Cell C balanced (n 4 after the drop, not evaluable). Cells A and B matched the "
     "IL-gradient prediction with confidence intervals excluding zero.", 1),
    ("Cell A δ = −3.13 with CI [−6.00, −0.25]; Cell C δ = +1.00 with CI [−0.50, +3.25]; all in "
     "IL-predicted regions",
     "Cell A δ = −3.13 with CI [−6.00, −0.25] on all 8 brands, −3.57 with CI [−6.57, −0.57] after "
     "the locked rule drops zero-mention brands (n 7); Cell C δ = +1.00 with CI [−0.50, +3.25] on all "
     "8 brands, +2.00 after the drop (n 4, not evaluable); all in IL-predicted regions", 1),
    ("δ = −3.13 (CI [−6.00, −0.25]) excludes zero in opposite direction as IL gradient predicts; "
     "Cell C δ = +1.00 (CI [−0.50, +3.25]) between Cell A and Cell B, satisfying monotonic-gradient "
     "check.",
     "δ = −3.13 (CI [−6.00, −0.25]) on all 8 brands excludes zero in opposite direction as IL gradient "
     "predicts (−3.57, CI [−6.57, −0.57], after the locked rule drops zero-mention brands, n 7); Cell C "
     "δ = +1.00 (CI [−0.50, +3.25]) between Cell A and Cell B, satisfying monotonic-gradient check on "
     "all eight brands; after the locked attrition Cell C keeps four brands (δ = +2.00), so the check is not "
     "evaluable and the verdict rests on Cells A and B.", 1),
    # --- gradient check on all brands; post-attrition Cell C not evaluable (Tue Dec 1, 2026) --------
    # Attrition rule: methodology/v1_6/aias_v1_6_outline.md l. 65 (zero mentions across all 18 canonical
    # and 18 cultural Phase B frames). Cell C shortfall: papers/v1_6/v1_6_ssrn_paper_draft.md l. 168
    # (INDETERMINATE bullet: the gradient check defaults to "not evaluable" and the verdict resolves on
    # focal cells only). Cell A post-attrition CI [−6.571, −0.571]: the locked score_v1_6.py bootstrap
    # (n 10,000, seed 1621 + ord("A")) rerun on the 7 brands left. Verdict stays CONFIRMED.
    ("(95% bootstrap confidence intervals satisfying the monotonic-gradient check across cells)",
     "(95% bootstrap confidence intervals satisfying the monotonic-gradient check across cells on all "
     "eight brands in each cell; after the locked attrition Cell C keeps four brands, so the check is not "
     "evaluable and the verdict rests on Cells A and B)", 1),
    ("with each cell’s δ falling in its predicted region and the monotonic-gradient check satisfied.",
     "with each cell’s δ falling in its predicted region and the monotonic-gradient check satisfied on "
     "all eight brands; after the locked attrition Cell C keeps four brands, so the check is not evaluable and "
     "the verdict rests on Cells A and B.", 1),
    # --- v0.20 H_IdentityLoad_Direct verdict wording (r5 fix, Tue Dec 1, 2026) -------------------
    # Matches the AIAS 1.0 r3 paper (section 4.4 and the Figure 4 caption), the v1.6 corrections
    # (Mon Nov 30, 2026) and IJRM r9: INDETERMINATE under the locked attrition rule (Cell A keeps three
    # brands); PARTIAL is the verdict first reported. The p. 15 chart image is unchanged; its caption
    # explains the chart label. Type 2 emergence PARTIALs are correct and untouched.
    ("v0.20 skincare PARTIAL on the same test with substrate-specific Cell A architecture",
     "v0.20 skincare is INDETERMINATE on the same test under the locked attrition rule (Cell A keeps "
     "three brands); the chart’s label PARTIAL is the verdict first reported. Its Cell A architecture "
     "is substrate-specific", 1),
    ("The skincare measurement (v0.20) returned PARTIAL on the same test, with the substrate’s IL "
     "signal carrying",
     "The skincare measurement (v0.20) is INDETERMINATE on the same test under the locked attrition "
     "rule, because Cell A keeps three brands. PARTIAL is the verdict first reported. The substrate’s "
     "IL signal carried", 1),
    ("v0.20 skincare’s PARTIAL on the same test surfaced substrate-specific architecture",
     "v0.20 skincare is INDETERMINATE on the same test under the locked attrition rule (Cell A keeps "
     "three brands); PARTIAL is the verdict first reported. The test surfaced substrate-specific "
     "architecture", 1),
    # --- r3 alignment (r5, Tue Dec 1, 2026): the AIAS 1.0 r3 paper's notice of revision (Nov 30 audit,
    # items 11-23, and erratum items 1, 7, 8, 9 where they touch the same passages), carried into the
    # report text in r3's wording (papers/aias_1_0/aias_1_0_synthesis_paper_draft.md at c098196,
    # branch aias1-paper-r3). No number changes; every number added here is printed in r3. Chart images
    # are unchanged; where a chart's own label is now wrong, its caption gives the corrected reading.
    # (a) P2: off-panel channel signatures are a descriptive reading (r3 notice; sec 4.5, Fig 6
    #     caption, sec 5.6, sec 6.2; audit item 23). Pablo pre-approved P2 wording that follows r3.
    ("P2: brands not on a measurement panel can still drive AI retrieval, and their channel signature "
     "tracks Identity Load: Estée Lauder and Clinique canonical-pure, Glossier cultural-pure.",
     "P2: brands not on a measurement panel can still drive AI retrieval, and three of the six such "
     "brands in cosmetics have a channel signature consistent with the IL gradient (a descriptive "
     "reading): Estée Lauder and Clinique canonical-pure, Glossier cultural-pure.", 1),
    ("P2: off-panel brand presence is real and its channel signature tracks Identity Load: Estée Lauder "
     "and Clinique surface canonical-pure, Glossier surfaces cultural-pure.",
     "P2: off-panel brand presence is real, and three of the six off-panel brands have a channel "
     "signature consistent with the IL gradient (a descriptive reading): Estée Lauder and Clinique "
     "surface canonical-pure, Glossier surfaces cultural-pure.", 1),
    ("Off-panel brand presence is real and tracks Identity Load. Brands not on a measurement panel can "
     "still drive AI retrieval with auditable channel signatures.",
     "Off-panel brand presence is real. Brands not on a measurement panel can still drive AI retrieval "
     "with auditable channel signatures.", 1),
    ("Glossier cultural-pure (R_cat = 0). Glossier validity anchor",
     "Glossier cultural-pure (R_cat = 0); IL fit is descriptive. Glossier validity anchor", 1),
    ("and off-panel brand presence enters as a measured component with channel signatures that track "
     "the same Identity-Load gradient as panel-internal brands.",
     "and off-panel brand presence enters as a measured component, with three of six channel "
     "signatures consistent with the IL gradient (a descriptive reading).", 1),
    ("The channel signature tracks Identity Load: prestige and heritage cosmetics in the authority "
     "pathway; celebrity, DTC, and cult brands in the discourse pathway.",
     "These three signatures are consistent with the IL gradient: prestige and heritage cosmetics in "
     "the authority pathway; celebrity, DTC, and cult brands in the discourse pathway. The other three "
     "are mixed, and no IL tier was set for off-panel brands in advance, so this reading is descriptive.", 1),
    ("Brand presence in AI retrieval extends beyond the panel. Channel signature tracks Identity Load.",
     "Brand presence in AI retrieval extends beyond the panel. Three of six signatures fit the IL "
     "gradient.", 1),
    ("The channel-pure cases sort the brands by Identity Load: prestige and heritage cosmetics (Estée "
     "Lauder, Clinique) in the authority pathway; cult and DTC cosmetics (Glossier) in the discourse "
     "pathway. The same Identity-Load gradient that operates on the panel-internal brands (Finding 04 "
     "below) operates on the off-panel brands.",
     "The channel-pure cases are consistent with the IL gradient: prestige and heritage cosmetics "
     "(Estée Lauder, Clinique) in the authority pathway; cult and DTC cosmetics (Glossier) in the "
     "discourse pathway. This reading is descriptive: no IL tier was set for off-panel brands in "
     "advance.", 1),
    ("with channel signatures that track the same Identity-Load gradient as the panel-internal brands.",
     "and three of the six cosmetics signatures are consistent with the IL gradient, a descriptive "
     "reading, since no IL tier was set for off-panel brands in advance.", 1),
    ("The channel signature tracks the brands' Identity Load, with the same gradient operating on "
     "off-panel brands as on the panel-internal brands (Finding 04). Glossier was pre-registered as the "
     "validity anchor and passed at R_phantom = 12, well clear of the K = 6 threshold.",
     "Three of the six signatures are consistent with the IL gradient, a descriptive reading, since no "
     "IL tier was assigned to off-panel brands in advance. The Glossier validity check could not fail, "
     "because K = 6 was set from Glossier’s own q6 count; the chart’s “passes” label predates this "
     "correction.", 1),
    # (b) Glossier check circular; (e) the Phantom vocabulary (r3 notice; sec 3, sec 4.5, sec 5.6;
    #     audit item 18; erratum item 9: K = 6 defined in Protocol v1.6 after v0.21 was scored).
    ("(union of the panel, a pre-registered top-50 market-share list, and prior-phase Phase B emergents "
     "cross-validated by the market-share list) with persistence threshold K = 6 and a pre-registered "
     "validity anchor.",
     "(union of the panel, a top-50 market-share list, and prior-phase Phase B emergents "
     "cross-validated by the market-share list) with persistence threshold K = 6. For v0.21, the only "
     "substrate scored, the vocabulary was fixed at the v1.6 lock, after the v0.21 data had been "
     "scored; it lists no cross-validated emergents, so it is the 24 panel brands plus the 50-brand "
     "market-share list. Its Glossier validity check could not fail, because K = 6 was set from "
     "Glossier’s own count.", 1),
    ("The reference vocabulary for v0.21 cosmetics was constructed as the union of the panel, a "
     "pre-registered top-50 market-share list, and prior-phase Phase B emergents cross-validated by the "
     "market-share list, designed to break the endogeneity hazard that discovery-driven vocabulary "
     "expansion would introduce. Glossier was pre-registered as the validity anchor (its strong "
     "off-panel presence in v0.20 skincare and earlier-phase cosmetics observation made it the "
     "program’s a priori expected highest R_phantom) and passed at R_phantom = 12, well clear of the "
     "K = 6 threshold. The construct meets its pre-registered validity check on the calibration "
     "substrate.",
     "The reference vocabulary for v0.21 cosmetics was fixed at the v1.6 lock, after the v0.21 data "
     "had been scored. It lists no cross-validated emergents, so it is the 24 panel brands plus the "
     "50-brand market-share list. Glossier, the validity anchor, has R_phantom = 12, but the check "
     "could not fail: K = 6 was set from Glossier’s own q6 count. So it adds no evidence.", 1),
    ("where the reference vocabulary was constructed, and where the validity anchor passed.",
     "where the reference vocabulary was constructed, and where K = 6 was anchored.", 1),
    ("the Glossier validity anchor passing at R_phantom = 12).",
     "the Glossier validity check, at R_phantom = 12, could not fail, because K = 6 was set from "
     "Glossier’s own count).", 1),
    ("six off-panel brands cleared the K = 6 persistence threshold, and the pre-registered Glossier "
     "validity anchor passed at R_phantom = 12.",
     "six off-panel brands cleared the K = 6 persistence threshold. The Glossier validity check "
     "(R_phantom = 12) adds no evidence, because K = 6 was set from Glossier’s own count.", 1),
    ("Glossier validity anchor passed at R_phantom = 12.",
     "Glossier check (R_phantom = 12) could not fail: K = 6 was set from its own count.", 1),
    ("where the reference vocabulary was constructed, and where the validity anchor (Glossier "
     "R_phantom = 12) passed.",
     "where the reference vocabulary was constructed, and where K = 6 was anchored and the Glossier "
     "check (R_phantom = 12) was first applied. That check could not fail, because K = 6 was set from "
     "Glossier’s own count.", 1),
    ("the substrate where the construct was empirically motivated and where the validity anchor was "
     "anchored.",
     "the substrate where the construct was empirically motivated and where K = 6 was anchored.", 1),
    ("(which would compromise the validity anchor’s pre-registration)",
     "(which would bring back the endogeneity hazard the exogenous vocabulary was built to break)", 1),
    # (c) v0.20 cell labels and the canonical-channel lead (r3 sec 4.4; audit items 11, 12, 13) and
    # (d) the v0.20 overstatements (r3 sec 4.4: Cell A against the predicted direction; INDETERMINATE).
    ("The substrate’s IL signal carried directionally with prediction but with substrate-specific "
     "architecture. Cell B δ = +3.75 with CI [+2.25, +5.25] cleared the IL-predicted direction. Cell A "
     "δ = +0.75 with CI [−0.25, +2.12] carried against prediction with CI overlapping zero: clinical and "
     "heritage skincare brands such as CeraVe, La Roche-Posay, and Eucerin do not concentrate in "
     "canonical-channel Recall the way prestige cosmetics brands do, because skincare’s canonical "
     "authority lives in dermatologist-recommended and clinical-result-anchored discourse rather than "
     "in editorial-prestige curation. Cell C δ = −2.50 with CI [−5.25, +0.38] broke the "
     "monotonic-gradient check with Cell A. The skincare finding is substrate-specific rather than "
     "methodology-disqualifying: the IL-gradient model holds for the substrate, but the cell where "
     "canonical authority concentrates is not the cell that the standard panel-design heuristic "
     "predicts.",
     "Cell B δ = +3.75 with CI [+2.25, +5.25] cleared the IL-predicted direction. Cell A δ = +0.75 with "
     "CI [−0.25, +2.12] runs against the predicted direction, with CI overlapping zero; on the three "
     "Cell A brands left after attrition it stays positive (+2.00). v0.20’s own moderator leg returned "
     "FALSIFIED, and the deposited IL signature check is negative. The skincare finding concerns where "
     "the canonical-channel lead sits. The clinical brands of Cell C carry it: mean R_cat is 10.875 of "
     "18 in Cell C, against 0.375 in Cell A (prestige) and 1.625 in Cell B, with CeraVe and "
     "SkinCeuticals at R_cat = 18, La Roche-Posay at 17 and Eucerin at 3. Skincare’s canonical "
     "authority lives in dermatologist-recommended and clinical-result-anchored discourse. Cell C "
     "δ = −2.50 with CI [−5.25, +0.38] carries that canonical lead and broke the monotonic-gradient "
     "check with Cell A. The finding is substrate-specific: the cell with the strongest "
     "canonical-channel lead is the clinical cell, where the standard panel-design heuristic predicts "
     "the prestige cell.", 1),
    ("The moderator holds for the substrate; the cell-architecture assumption requires substrate-aware "
     "interpretation.",
     "In v0.20 Cell A runs against the predicted direction, so the moderator does not hold there; the "
     "cell-architecture assumption requires substrate-aware interpretation.", 1),
    ("v0.20 skincare (Cell A heritage / clinical, Cell B celebrity-DTC, Cell C mass / drugstore)",
     "v0.20 skincare (Cell A prestige, Cell B celebrity-DTC / cult, Cell C clinical / "
     "dermatologist-recommended)", 1),
    ("plus a skincare-specific Cell A architecture finding (clinical authority lives in a different "
     "place than prestige authority).",
     "plus a skincare-specific cell-architecture finding (the clinical cell, Cell C, carries the "
     "canonical-channel lead; the prestige cell barely registers in it).", 1),
    ("Its Cell A architecture is substrate-specific (clinical authority lives in mass tier; prestige "
     "doesn’t carry it).",
     "Its clinical cell (Cell C) carries the canonical-channel lead. The chart rounds +7.125 and "
     "−3.125 half to even; the text rounds them half up.", 1),
    # Erratum item 9 as worked into r3 (abstract, sec 4.5, sec 5.5): v0.21 H_IdentityLoad_Direct
    # CONFIRMED is retrospective and exploratory; r3 no longer calls it the first CONFIRMED verdict.
    ("with cosmetics returning the program’s first CONFIRMED moderator verdict at any layer.",
     "with cosmetics returning a CONFIRMED moderator verdict (retrospective and exploratory).", 1),
    ("the Identity-Load moderator returned CONFIRMED with the program’s first CONFIRMED moderator "
     "verdict at any layer (",
     "the Identity-Load moderator returned CONFIRMED, a retrospective and exploratory verdict, because "
     "the test was specified in Protocol v1.6 after the v0.21 data had been scored (", 1),
    ("Cosmetics returned the program’s first CONFIRMED moderator verdict.",
     "Cosmetics returned a CONFIRMED moderator verdict, retrospective and exploratory.", 1),
    ("v0.21 is the program’s first CONFIRMED moderator verdict at any layer.",
     "This CONFIRMED is retrospective and exploratory, because the test was specified in Protocol v1.6 "
     "after the v0.21 data had been scored. The moderator test that v0.21 pre-registered, the five-leg "
     "joint, returned NARROWED.", 1),
    ("Increment 2 returned the program’s first CONFIRMED moderator verdict at any layer, with",
     "Increment 2 returned CONFIRMED, a retrospective and exploratory verdict, with", 1),
    ("v0.21 cosmetics returned the program’s first CONFIRMED moderator at any layer.",
     "v0.21 cosmetics returned CONFIRMED, a retrospective and exploratory verdict.", 1),
    ("v0.21 cosmetics is the program’s first CONFIRMED moderator verdict at any layer (",
     "v0.21 cosmetics returned CONFIRMED, a retrospective and exploratory verdict, because the test was "
     "specified after the v0.21 data had been scored (", 1),
    ("v0.21 cosmetics returned the program's first CONFIRMED moderator verdict at any layer:",
     "v0.21 cosmetics returned CONFIRMED (retrospective and exploratory):", 1),
    # Erratum item 1 as worked into r3's abstract: the panel was the same from v0.17 to v0.21.
    ("The reference panel is six LLMs held fixed across the program:",
     "The reference panel is six LLMs, the same from v0.17 to v0.21 (v0.16 used a different six-model "
     "panel):", 1),
    ("under a panel of six LLMs held fixed across the program.",
     "under a panel of six LLMs held fixed from v0.17 to v0.21.", 1),
    ("locked at v0.17 and held constant across the program:",
     "locked at v0.17 and held constant from v0.17 to v0.21 (v0.16 used a different six-model panel):", 1),
    ("held fixed at the v0.17 six-slot specification across all phases of the synthesis:",
     "held fixed at the v0.17 six-slot specification from v0.17 to v0.21 (v0.16 used a different "
     "six-model panel):", 1),
    # The three patterns overlap (r3 sec 1, sec 5.2, sec 5.4; audit item 17).
    ("The three patterns occupy the Recognition × Recall plane and bracket the dissociation construct’s "
     "empirical geometry.",
     "The three patterns overlap: every Type 2 case in v0.20 and v0.21 is also an Iwachu case, so they "
     "are labels on overlapping regions of the Recognition × Recall plane.", 1),
    ("a brand near the Iwachu region (high Recognition with low Recall in both channels) has",
     "a brand with high Recognition and low Recall in both channels has", 1),
    # Type 1 cell list (r3 sec 5.4; audit item 15): the v0.20 case beside the v0.21 ones.
    ("(R_cat ≥ 5 ∧ R_cult ≤ 2); prestige and authority-anchored brands cluster here.",
     "(R_cat ≥ 5 ∧ R_cult ≤ 2); prestige and authority-anchored brands cluster here (v0.21 Cell A: "
     "Bobbi Brown, Laura Mercier; v0.20’s clinical cell: Cetaphil, R_cat = 6, R_cult = 2).", 1),
    # Which phase first pre-registered the Type 2 test (r3 sec 4.5; audit item 19).
    ("was pre-registered to be tested in each phase against the cell where Identity Load is highest "
     "(Cell B in the standard panel design).",
     "was pre-registered to be tested against the cell where Identity Load is highest (Cell B in the "
     "standard panel design), first in v0.20 and then in v0.21.", 1),
    # v0.16 replicated the v0.8 discourse-language finding (r3 sec 4.1; audit item 20).
    ("and surfaced the substrate-language-carryforward phenomenon that constrains panel design for "
     "non-English-language substrates.",
     "and, in v0.16, replicated the discourse-language finding first reported in v0.8 (the "
     "substrate-language carryforward that constrains panel design for non-English-language "
     "substrates).", 1),
]


def apply(strings: dict) -> tuple[dict, list]:
    """strings: {location: text}. Returns ({location: rewritten text}, log). Stops the build when an
    entry does not match exactly n strings, once each."""
    out = dict(strings)
    log = []
    for old, new, n in REWRITES:
        hits = [k for k, s in out.items() if old in s]
        if len(hits) != n or any(out[k].count(old) != 1 for k in hits):
            raise SystemExit(f"voice rewrite does not match {n} string(s) once each "
                             f"({len(hits)} found): {old[:70]!r}")
        for k in hits:
            out[k] = out[k].replace(old, new)
            log.append((k, old, new))
    return out, log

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

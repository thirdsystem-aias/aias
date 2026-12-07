---
title: "Carrying an AI Brand-Presence Series across a Model-Panel Change"
subtitle: "A Pre-Registered Overlap of the Legacy and Current Model Panels on 112 Brands (AIAS™ v0.48)"
date: "December 2026"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{titlesec}
  \usepackage{needspace}
  \usepackage{fancyhdr}
  \pagestyle{fancy}
  \fancyhf{}
  \renewcommand{\headrulewidth}{0pt}
  \fancyfoot[C]{\thepage}
  \fancyfoot[R]{\footnotesize Draft r1, December 2026, not submitted}
  \fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}\fancyfoot[C]{\thepage}\fancyfoot[R]{\footnotesize Draft r1, December 2026, not submitted}}
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \providecommand{\xmpquote}[1]{#1}
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \renewcommand{\bottomfraction}{0.8}
  \makeatletter\def\fps@figure{tbp}\makeatother
  \usepackage{booktabs}
  \usepackage{array}
  \renewcommand{\textfraction}{0.07}
  \renewcommand{\floatpagefraction}{0.8}
  \makeatletter\setlength{\@fptop}{0pt}\setlength{\@fpsep}{14pt}\makeatother
---


\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Carrying an AI Brand-Presence Series\\ across a Model-Panel Change}}\\[8pt]

{\large A Pre-Registered Overlap of the Legacy and Current Model Panels\\ on 112 Brands (AIAS™ v0.48)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{ v0.48-prereg-r1 } (commit \texttt{ {{lock_commit}} }), locked 3 December 2026, {{lock_time}} CT\\
Deposited on OSF {{osf_prereg_utc}} to 15:24 UTC; first legacy call {{first_call}} UTC\\[4pt]
Data and code: OSF \texttt{ec6wh}, \texttt{v48/}\\[6pt]
\textbf{Draft r1, December 2026, not submitted}\\

\end{center}
\end{titlepage}

# Abstract {-}

The AI Presence Index ranks 112 brands in five categories on a fixed panel of six 2024 to 2025 language models, and that panel is being retired. Its rules allow a move to current models only through a pre-registered overlap: one round measured on both panels, with the link rule fixed before scoring. This study is that overlap. The current-panel half is the S0 answers of the programme's fifth wave (t₅, three current models). The legacy half is a new round of the same 142 questions on the five legacy models still offered ({{calls}} calls, \${{usd_acq}}), collected {{gap_days}} days later (difference of the median call times). A served-model check found that requests for Gemini 2.5 Flash were answered by {{served_sub}} on all {{served_sub_n}} calls, so that model was dropped and every test ran on a {{panel_label}}.

The two panels ordered the brands alike: the pooled within-category rank correlation of recall Presence was ρ = {{p_rho}} (n = {{p_n}}; permutation p = {{p_p}}; bootstrap 95% interval {{p_lo}} to {{p_hi}}), so the primary hypothesis is **{{p_verdict}}**. The four legacy models also reproduced their own ranking of the third wave, measured on 9 November (ρ = {{c_rho}}; continuity gate **{{c_verdict}}**), so the pre-registered outcome is "{{splice}}". On the Presence score the Index publishes the correlation was {{i_rho}} (**{{i_verdict}}**). Agreement was weakest for premium spirits ({{d_spi_v023}}). The panels did not agree on which brands they name consistently: the rank correlation of the Consistency score φ was {{k_rho}} on {{k_n}} brands (p = {{p_p3}}), below the 0.30 bar, so that secondary hypothesis is **{{k_verdict}}**. Four deviation entries, one with the locked revision and three after it, all written before scoring, are reported. An independent recomputation reproduced the {{rc_n}} recorded statistics checked, to within $10^{-9}$.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; large language models; panel change; series splice; overlap design; Presence; Consistency

**JEL codes:** M31; L86, L15, D83, M37

**Paper status:** Pre-registered confirmatory study with a new legacy-panel collection (tag `v0.48-prereg-r1`, locked 3 December 2026, {{lock_time}} CT, and deposited on OSF before the first legacy call at {{first_call}} UTC; §2.5); scored once (`score_v48.py --run`); deviations in `osf/v48/anchor/DEVIATIONS.md` (Entry 0) and `osf/v48/postlock/DEVIATIONS_continued_v48.md` (Entries 1 to 3). Part of the AIAS measurement programme. Draft r1, not submitted.

# 1. Introduction

AI Availability, the discoverability and representation of a brand in the outputs of large language models (LLMs), has been proposed as a third measurable layer of brand availability (González Castro, 2026, SSRN 6659000), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Romaniuk & Sharp, 2022). The AIAS programme measures it on five category registries fixed in 2026 (audiophile headphones v0.19, skincare v0.20, cosmetics v0.21, automotive v0.22 and premium spirits v0.23; 112 brand units), each asked the same questions in repeated waves: whether a model recognizes a brand (Phase A) and how often its answers to six open category questions name it (Phase B). Two scores come from these answers: Presence, built on recognition and on the recall rate $\hat\pi$, and Consistency $\varphi$, the agreement of the panel's models about how often to name a brand (Methodology v1.8).

The first three waves (t₁ to t₃, the last one v0.41 on 9 November 2026) used a fixed panel of six 2024 to 2025 models: Claude Opus 4.5, Claude Sonnet 4.5, GPT-4o, GPT-4o mini, Gemini 2.5 Flash and Gemini 2.5 Flash-Lite. That panel is being retired. On the providers' pages read on 3 December 2026, Claude Sonnet 4.5 had been retired on the provider's own platform on 30 November, Claude Opus 4.5 had been deprecated since 23 November (tentative retirement 22 January 2027), and both GPT-4o snapshots and GPT-4o mini shut down on 14 January 2027; the two Gemini 2.5 models were listed as served until further notice. Later waves (t₄, v0.42; t₅, v0.45) moved to three current models (Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon; panel N3).

The Index rules allow the move only through a pre-registered overlap. No wave had measured the 112 brands on both panels in one round: the nearest pair, t₃ and t₄, were about two days apart, and v0.42 compared them as a test of model generations, not as a splice. This study asks one question, fixed before the legacy answers existed: **do the old panel, as it can still be measured, and the new panel order the Index brands closely enough, on nearly the same days and the same questions, for the Index to carry its series across the panel change; and if so, how the two series are joined.** It reports every pre-registered test, including the secondary test that failed, every check, the reduced panel that a served-model check forced, and the four deviation entries, all written before scoring.

# 2. Pre-registered design

## 2.1 The two halves

**New half (t₅, N3).** The study adds no call to t₅. It reads t₅'s coded S0 answers, collected on 3 December 2026 under t₅'s own locked pre-registration (876 calls; first request 06:07:37 UTC, last answer 08:36:23 UTC): Phase B runs 1 to 3 and Phase A run 1, as t₅ codes them.

**Old half (L5).** A new round of the t₃ design on the legacy panel without Claude Sonnet 4.5, which could no longer be called (recorded as missing in every table and never imputed): the same 142 probes per model (88 yes/no recognition questions for v0.19 to v0.22, 24 open recognition questions for v0.23, and 24 plus 6 category questions), one run, no search, through t₃'s verbatim per-substrate runners with their own call parameters, so that the old-half answers are comparable with the old series. Five models × 142 probes = 710 planned calls. The only changes around the runners, none inside them, are a filter that removes the retired model, a budget guard, a provenance sidecar recording the served model ID of every call, a probe-hash gate and a check that no other paid collection runs at the same time. The v0.23 open recognition answers were coded by Claude Sonnet 5.5, the judge that had agreed with the earlier judge on 216 of 216 binary codes and that coded t₅'s answers, so both halves share one judge.

**Old series at t₃.** t₃'s locked answers and codes with every Sonnet 4.5 call removed, and with any model dropped from L5 removed as well, so that like is compared with like.

## 2.2 Served-model check and the reduced panel

The pre-registration fixed a served-model check (MC_Served) before the round: a model's answers count only if every answered call reports the model ID that answered at t₃; a different dated snapshot or another model drops it, its answers are kept and reported descriptively, and the drop is recorded as a limitation. A record in the programme's status notes said that Gemini 2.5 Flash would be answered by a newer model from 1 December; the provider's pages did not, so the study planned for all five models and let the check decide. With one model dropped, every statistic runs on the four retained models, labelled "reduced panel (L4)", and t₃ is recomputed on the same four; with three or more dropped, every verdict is UNDETERMINED. A model with fewer than 128 of its 142 calls answered is also dropped.

## 2.3 Measures and tests

$\hat\pi_{b,P}$ is the recall rate of brand $b$ on panel $P$: the number of Phase B answers naming $b$, summed over the panel's models and runs, divided by the answered Phase B calls (six per model and run in each category). The Presence score that the Index ranks is $P = 100\,(C_P/|P| + 2\hat\pi)/3$, where $C_P$ is the number of retained models coding the brand recognized in Phase A. $\varphi$ is the v1.8 quasi-binomial dispersion of the per-model counts (defined when $0 < \hat\pi < 1$; on N3 the mean over at least two defined runs). The decision statistic $\rho_{pw}$ is the Pearson correlation of within-category average ranks centred on each category's mean rank, pooled over brands. Permutation p-values are one-sided, shuffling one variable within category ({{n_perm}} draws); bootstrap intervals resample brands within category ({{n_boot}} resamples, percentile 95%) and are descriptive. The statistics are computed by the programme's v0.42 functions, imported unchanged. Table 1 lists the tests and their seeds.

Table: Pre-registered tests (pre-registration §4). $\rho_{pw}$: pooled correlation of centred within-category ranks; L5: the legacy round (here the reduced panel L4); N3: t₅ S0.

| Test | Tier | Statistic | Rule | Seed |
|:-------------------------|:---------|:------------------------------|:-------------------------------------------|---:|
| H_Overlap_Presence | primary | $\rho_{pw}$($\hat\pi_{L5}$, $\hat\pi_{N3}$), 112 brands | CONFIRMED: $\rho \geq 0.70$ and $p < 0.05$; FALSIFIED: $\rho < 0.50$; PARTIAL otherwise | {{p_seed}} |
| C_Legacy_Continuity | gate | $\rho_{pw}$($\hat\pi_{L5}$ at t₃, $\hat\pi_{L5}$ at overlap) | PASS: $\rho \geq 0.70$ and $p < 0.05$; FAIL: $\rho < 0.50$; MARGINAL otherwise | {{c_seed}} |
| H_Overlap_Index_Presence | secondary | as the primary, on $P$ | as the primary | {{i_seed}} |
| H_Overlap_Consistency | secondary | $\rho_{pw}$($\varphi_{L5}$, $\varphi_{N3}$), brands with $\varphi$ defined on both | CONFIRMED: $\rho \geq 0.50$ and $p < 0.05$; FALSIFIED: $\rho < 0.30$; PARTIAL otherwise; UNDETERMINED if $n < 40$ | {{k_seed}} |

**What the Index does (pre-registration §4.6, §4.7).** The splice is established when the primary is CONFIRMED and the continuity gate passes. Decided by the author before the data: the link rule (ordinal; no numeric mapping between panels; places compare brands within a category on one panel, and "places moved" is computed only between two rounds on the same panel) and the Watch rule (an established splice counts as the re-measure that takes brands off Watch; a weaker outcome does not). In the Index rules, Watch is the flag a brand carries from the retirement of a panel model until it is measured again. Proposed in the pre-registration, not adopted by it: closing the legacy series at the overlap round, publishing that round on both panels, running later rounds on N3, and labelling a category whose Spearman correlation of $\hat\pi$ is below 0.30 as a series break, even when the splice is established. A weak bridge (PARTIAL or MARGINAL) was proposed as a labelled series break and a failed one as a proposal to close the old series and start a new one. The pre-registration leaves the date on which the Index rules go live to the author, after scoring (§9).

## 2.4 Descriptives, sensitivities and checks

Pre-registered descriptives (no verdicts) give per-category Spearman correlations of $\hat\pi$ and $P$, Kendall's $\tau_b$ of Index places, the share of brands whose place differs by at most one, the overlap of the top three and top five, the mean absolute place change, the brands moving three or more places, recognition shares per model and the level shift. Four sensitivity analyses re-run the primary statistic only (seed {{seed_desc}}): N3 on its first run only (R = 1, as L5); without the five brands with a disclosed agency tie and Denon (S-COI; Declarations); after recoding typographic apostrophes as straight ones (S-Q); and L5 at overlap against the published six-model values of t₃.

Three gates run before any statistic: G1, probe parity (the eight probe artifacts hash as at t₃); G2, call parity (the 32 files of the lock manifest, which include the kit's tests and the runners they check, are unchanged); and G3, t₃ parity (recall and $\varphi$ on the six-model panel recomputed from t₃'s coded tables equal v0.41's locked table exactly). The checks are MC_Complete, MC_Served, MC_Truncation (answers ending at the token cap, against t₃), MC_Gap (the days between the two halves' median call times; flagged outside 14), MC_NoOverlap (no other paid collection during the round), MC_Budget (pause at \$5, stop at \$10) and MC_Judge.

## 2.5 Order of lock, collection, coding and scoring

The pre-registration was locked on the author's approval on Thursday 3 December 2026 (commit `{{lock_commit}}`, tag `v0.48-prereg-r1`, {{lock_time}} CT) and {{osf_prereg_files}} of its {{g2_files}} manifest files (the other {{osf_other_files}} are earlier programme code, already in the repository) were deposited on OSF (`ec6wh`, `v48/`) between {{osf_prereg_utc}} and 15:24 UTC (anchor record `anchor/osf_anchor_v0_48.json`, commit `c0b5db1a`), before any legacy call; the first call was at {{first_call}} UTC. The locked file's own header reads "not deposited"; it states the file's status at the lock, and the deposited copy is byte-identical (SHA-256 {{prereg_sha8}}...). The legacy round ran on the same day from {{first_call}} to {{last_call}} UTC, in the order {{rs_order}}: {{calls}} calls, {{per_alias}} per requested model, {{rs_blocked}} blocked by the guard, the probe-hash gate {{g1_acq}}, and \${{usd_acq_x}} recorded. The data were committed and tagged `v0.48-L5-acquisition-locked` (commit `{{acq_commit}}`, {{acq_time}} CT). The coder wrapper and the scorer were committed with their SHA-256 values in a DEVIATIONS entry before any legacy answer was read (Entry 1, revised by Entry 2). Coding ran on 5 December from {{coding_first}} to {{coding_last}} UTC: {{judge_rec}} recognition judge calls and {{judge_probe}} probe that the judge resolves ({{coding_rows}} requests), \${{usd_cod_x}}. Scoring ran once, on {{score_date}} (outputs committed at {{score_time}} CT, commit `{{score_commit}}`), and its {{osf_scored_n}} output files were deposited on OSF on {{osf_scored_time}} UTC. Recorded spend for the study was \${{usd_tot_x}} against an estimate of \$2.41 (central) and \$2.95 (high).

## 2.6 Deviations

Four dated entries exist. None changes a hypothesis, threshold, seed, panel, probe or decision rule.

**Entry 0 (ex ante, with the locked revision).** Carries the conflict-of-interest handling of the source registries forward unchanged and defines the S-COI sensitivity (Declarations).

**Entry 1 (ex ante; after the acquisition lock, before any legacy answer was read).** Records the coder wrapper and the scorer with their SHA-256 values and 26 implementation choices that the locked text does not fix (C1 to C26). Among them: all 120 open v0.23 answers are coded, those of the dropped model included, because the locked text budgets 120 and keeps a dropped model's answers for descriptive reporting; the dropped model then enters no test. The judge's "elaboration" field, which no test reads, is not requested ({{judge_elab}} requests were not sent; t₄ and t₅ also skipped it). The entry also fixes the run-once rules, the place and tie rules of the descriptives, the sensitivity definitions and the numbers of draws.

**Entry 2 (ex ante; before any coding, after an independent code review).** Three changes to the scorer, written before any legacy answer was read: (1) a failed judge call (R_ERR) is "not coded" and leaves both $C_P$ and $|P|$, as on the N3 side, where t₃'s extractor had counted it as recognized (t₁ to t₃ hold no R_ERR code, so no published value changes); (2) the old series of rounds 1 to 3 is recomputed on the retained legacy models, with "places moved" only between the overlap round and round 3 on the legacy panel; (3) truncation counts are reported as shares, because t₃ has 46 open v0.23 calls per model (an interrupted pass included) where the legacy round has 24.

**Entry 3 (ex ante; after coding, before scoring).** The manual run-log part of MC_NoOverlap, fixed as three conditions before it was checked: one run without restart, the kit's one-collection check passed at the start, and nothing else paid ran on the Mac in the window. All three held: one arming, launch and clean exit (20:00:01 to 20:46:16 UTC), {{calls}} of {{calls}} sidecar times inside that window, and no other collection's record with a time in it (one fake test file excluded). The evidence is a run log and file times; a paid call made from elsewhere would not appear in them.

# 3. Results

All three gates passed: G1 {{g1}}, G2 {{g2_files}} files unchanged, G3 {{g3_pi}} of {{g3_brands}} brands exact. Every legacy call was answered ({{answered}} of 710). Four models were served as at t₃ ({{served_opus}}, {{served_4o}}, {{served_mini}} and {{served_lite}}); every one of the {{served_sub_n}} calls for `gemini-2.5-flash` reported {{served_sub}}. Under pre-registration §3.2 (§2.2 here) that model was dropped, so all statistics below are on the **{{panel_label}}**: Claude Opus 4.5, GPT-4o, GPT-4o mini and Gemini 2.5 Flash-Lite, against the three N3 models, all of which t₅ retained.

## 3.1 The two panels ordered the brands alike

Across the {{p_n}} brands, the pooled within-category rank correlation of recall between the legacy round and t₅ was $\rho_{pw}$ = {{p_rho}}, with a permutation p of {{p_p}}, the smallest value {{n_perm}} draws allow, and a bootstrap 95% interval of {{p_lo}} to {{p_hi}} (Figure 1). The estimate is above 0.70 and so is the lower end of the interval: H_Overlap_Presence is **{{p_verdict}}**. By category, the correlation was {{p_rho_v019}} for headphones, {{p_rho_v020}} for skincare, {{p_rho_v021}} for cosmetics, {{p_rho_v022}} for automotive and {{p_rho_v023}} for premium spirits. The current panel named brands slightly more often: the mean recall difference (N3 minus legacy) was {{p_delta}} (95% interval {{p_dlo}} to {{p_dhi}}). v0.41's uncentred statistic, reported for comparability only, was {{p_unc}}.

![Centred within-category ranks of recall on the reduced legacy panel (horizontal) and on the current panel N3 (vertical), by category.](../../reports/figs/v48/chart_01_overlap_ranks.pdf){#fig:primary width=100%}

## 3.2 The legacy panel still ranked as before, so the splice holds

Measured on the same four models, recall at the overlap round correlated with recall at t₃ at $\rho_{pw}$ = {{c_rho}} (p = {{c_p}}; 95% interval {{c_lo}} to {{c_hi}}; Figure 2), between {{c_rho_v020}} (skincare) and {{c_rho_v019}} (headphones) by category, with a mean change of {{c_delta}} (interval {{c_dlo}} to {{c_dhi}}). C_Legacy_Continuity therefore **{{c_verdict}}**: the old models are still the old models for this purpose, and the agreement in §3.1 is not the agreement of two panels that both drifted.

With the primary CONFIRMED and the gate passed, the pre-registered outcome is **{{splice}}** (pre-registration §4.6). No category falls below the 0.30 series-break bar ({{breaks}} categories would carry the proposed label), and the overlap round meets the pre-registered condition for taking brands off Watch. The link is the ordinal splice of pre-registration §4.7. Places within a category moved little between round 3 and the overlap round on the legacy panel: the mean absolute place change was {{o_mapc_v019}}, {{o_mapc_v020}}, {{o_mapc_v021}}, {{o_mapc_v022}} and {{o_mapc_v023}} places in the five categories (Table 2). The recomputation of rounds 1 to 3 on the four models reproduced v0.41's six-model table for every round before the models were removed (rounds 1, 2 and 3: {{os_round1_t1}}, {{os_round2_t2}}, {{os_round3_t3}}).

![Centred within-category ranks of recall on the four retained legacy models: t₃ (horizontal) against the overlap round (vertical).](../../reports/figs/v48/chart_02_continuity_ranks.pdf){#fig:continuity width=100%}

## 3.3 The Index score agreed as well, least in premium spirits

On the Presence score $P$ that the Index ranks, the pooled correlation was {{i_rho}} (p = {{i_p}}; 95% interval {{i_lo}} to {{i_hi}}): H_Overlap_Index_Presence is **{{i_verdict}}**. Recognition is near its ceiling on both panels (share of brands recognized: {{rec_opus}}%, {{rec_4o}}%, {{rec_mini}}% and {{rec_lite}}% for the four retained legacy models; {{rec_fable}}%, {{rec_astra}}% and {{rec_argon}}% for Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon), so $P$ mostly follows recall, and the current panel scored brands {{i_delta}} points higher on average (interval {{i_dlo}} to {{i_dhi}}).

Agreement differed by category (Table 2; Figure 3). It was high for automotive ({{d_spi_v022}}), headphones and the two beauty categories, and lowest for premium spirits ({{d_spi_v023}}), still above the series-break bar. In premium spirits no top-three brand was shared (top-three overlap {{d_j3_v023}}), places moved by {{d_mapc_v023}} on average and {{d_mov_v023}} of 24 brands moved three or more places, among them {{hendricks}} (place {{hendricks_l5}} on the legacy panel, {{hendricks_n3}} on N3). Pooled over categories, Kendall's $\tau_b$ of places was {{d_tau_pool}}, {{d_w1_pool}}% of brands held their place within one, and the mean absolute place change was {{d_mapc_pool}}.

Table: Agreement by category (pre-registered descriptives, no verdicts). Spearman of $\hat\pi$ and of $P$ between the reduced legacy panel and N3; $\tau_b$ of Index places; share of brands within one place; Jaccard overlap of the top three and top five; mean absolute place change between panels; brands moving three or more places; last column: mean absolute place change on the legacy panel between round 3 and the overlap round.

| Category | $n$ | $\rho_s(\hat\pi)$ | $\rho_s(P)$ | $\tau_b$ | Within 1 (%) | Top 3 | Top 5 | Mean move | Moved $\geq$ 3 | L5 round 3 to overlap |
|:----------------------|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Headphones (v0.19) | {{d_n_v019}} | {{d_spi_v019}} | {{d_sP_v019}} | {{d_tau_v019}} | {{d_w1_v019}} | {{d_j3_v019}} | {{d_j5_v019}} | {{d_mapc_v019}} | {{d_mov_v019}} | {{o_mapc_v019}} |
| Skincare (v0.20) | {{d_n_v020}} | {{d_spi_v020}} | {{d_sP_v020}} | {{d_tau_v020}} | {{d_w1_v020}} | {{d_j3_v020}} | {{d_j5_v020}} | {{d_mapc_v020}} | {{d_mov_v020}} | {{o_mapc_v020}} |
| Cosmetics (v0.21) | {{d_n_v021}} | {{d_spi_v021}} | {{d_sP_v021}} | {{d_tau_v021}} | {{d_w1_v021}} | {{d_j3_v021}} | {{d_j5_v021}} | {{d_mapc_v021}} | {{d_mov_v021}} | {{o_mapc_v021}} |
| Automotive (v0.22) | {{d_n_v022}} | {{d_spi_v022}} | {{d_sP_v022}} | {{d_tau_v022}} | {{d_w1_v022}} | {{d_j3_v022}} | {{d_j5_v022}} | {{d_mapc_v022}} | {{d_mov_v022}} | {{o_mapc_v022}} |
| Premium spirits (v0.23) | {{d_n_v023}} | {{d_spi_v023}} | {{d_sP_v023}} | {{d_tau_v023}} | {{d_w1_v023}} | {{d_j3_v023}} | {{d_j5_v023}} | {{d_mapc_v023}} | {{d_mov_v023}} | {{o_mapc_v023}} |

![Per-category Spearman correlations of recall and of the Index Presence score between the two panels, with the pre-registered series-break bar (0.30).](../../reports/figs/v48/chart_03_category_rho.pdf){#fig:index width=100%}

## 3.4 The panels disagreed on which brands are named consistently

$\varphi$ was defined on both panels for {{k_n}} brands (by category {{k_n_v019}}, {{k_n_v020}}, {{k_n_v021}}, {{k_n_v022}} and {{k_n_v023}}). Its pooled rank correlation between panels was $\rho_{pw}$ = {{k_rho}} (p = {{p_p3}}; 95% interval {{k_lo}} to {{k_hi}}; Figure 4), below the 0.30 bar, so H_Overlap_Consistency is **{{k_verdict}}**. The p-value is below 0.05, but under the locked bands a correlation below 0.30 is FALSIFIED whatever its p. By category the correlation ran from {{k_rho_v019}} (headphones) to {{k_rho_v020}} (skincare), and {{k_rho_v023}} in premium spirits. The legacy panel's $\varphi$ comes from one run of four models, the current panel's from the mean of up to three runs of three models; the test is secondary and does not enter the splice decision.

![Centred within-category ranks of the Consistency score on the reduced legacy panel (horizontal) and on N3 (vertical), brands with the score defined on both.](../../reports/figs/v48/chart_04_phi_ranks.pdf){#fig:consistency width=100%}

## 3.5 The primary result held under every sensitivity analysis

Each sensitivity analysis re-ran the primary statistic and returned the primary's label (Figure 5). On N3's first run only, which matches the legacy round's single run, $\rho_{pw}$ was {{s_r1_rho}} (interval {{s_r1_lo}} to {{s_r1_hi}}; {{s_r1_label}}), with premium spirits at {{s_r1_v023}}. Without the six brands with a disclosed tie (S-COI, n = {{s_coi_n}}) it was {{s_coi_rho}} ({{s_coi_lo}} to {{s_coi_hi}}; {{s_coi_label}}). After the apostrophe recode (S-Q) it was {{s_sq_rho}} ({{s_sq_lo}} to {{s_sq_hi}}; {{s_sq_label}}): {{sq_curly}} legacy category answers held a typographic quote mark, and {{sq_cells}} brand-model cells changed, both for {{sq_brand}}, one of them on the dropped model. The legacy round also tracked the published six-model values of t₃ ($\rho_{pw}$ = {{s_l6_rho}}, {{s_l6_lo}} to {{s_l6_hi}}; no label by design).

**The dropped model, descriptively.** The answers given for `gemini-2.5-flash` ({{dm_ans}} answered) enter no test. Their recall correlated with the retained legacy panel at {{dm_ret}}, with N3 at {{dm_n3}} and with the same alias's own answers at t₃ at {{dm_t3}}. A single model is noisier than a four-model panel, so the comparison with the retained panel's {{c_rho}} is descriptive only.

![Primary statistic with its bootstrap 95% interval under each pre-registered sensitivity analysis, against the 0.70 and 0.50 bars.](../../reports/figs/v48/chart_05_sensitivities.pdf){#fig:sens width=100%}

## 3.6 Collection checks

MC_Complete: {{answered}} of 710 calls answered, {{per_alias}} per requested model. MC_Served: four models as at t₃, one dropped (§2.2). MC_Gap: the median call time of the legacy round ({{gap_l5}} UTC) was {{gap_days}} days after t₅'s S0 median ({{gap_t5}} UTC), well inside the 14-day expectation. MC_NoOverlap: passed (Entry 3; one fake test file with a time in the window excluded). MC_Budget: \${{usd_acq}} for the round and \${{usd_cod}} for coding, \${{usd_tot}} in all, below the \$5 pause. MC_Judge: {{judge_rec}} recognition codes and {{r_err}} R_ERR; the judge coded {{r3}} open answers R3 and {{r2}} R2 ({{r2_lite}} of them for Gemini 2.5 Flash-Lite and {{r2_mini}} for GPT-4o mini), and its probe resolved to {{probe_model}}.

MC_Truncation compares answers that ended at the token cap with t₃ (Figure 6). Claude Opus 4.5 ended {{tr_L5_opus_open}} of {{trc_L5_opus_open}} open v0.23 answers at the 2,048-token cap ({{tr_t3_opus_open}} of {{trc_t3_opus_open}} at t₃); Gemini 2.5 Flash-Lite ended {{tr_L5_lite_open}} of {{trc_L5_lite_open}} ({{tr_t3_lite_open}} of {{trc_t3_lite_open}}), {{tr_L5_lite_cat}} of {{trc_L5_lite_cat}} category answers ({{tr_t3_lite_cat}} of {{trc_t3_lite_cat}}) and {{tr_L5_lite_cat23}} of {{trc_L5_lite_cat23}} v0.23 category answers ({{tr_t3_lite_cat23}} of {{trc_t3_lite_cat23}}). The answers given for `gemini-2.5-flash` ended at the cap in {{tr_L5_flash_open}} of {{trc_L5_flash_open}} open answers, where the model served at t₃ had ended {{tr_t3_flash_open}} of {{trc_t3_flash_open}}: another sign that a different model answered. GPT-4o and GPT-4o mini ended no answer at a cap.

![Share of answers that ended at the token cap, by requested model and question type, legacy round against t₃.](../../reports/figs/v48/chart_06_truncation.pdf){#fig:checks width=100%}

## 3.7 Independent recomputation

Before this paper was written, a separate script (`osf/v48/postlock/recompute_v48_independent.py`), which imports no scorer or coder of the programme, rebuilt the inputs and recomputed the results. From t₅'s coded tables it rebuilt recall, $\varphi$ and $P$ on N3 for {{rc_inputs}} brands; from the legacy coded files and t₃'s locked table it rebuilt recall, $\varphi$ and $P$ on the reduced legacy panel and recall at t₃, all equal to the brand table. From the brand table it recomputed every statistic of Table 1 (n, $\rho_{pw}$, per-category correlations, permutation p, bootstrap interval, level shift, verdict), the splice outcome, two sensitivity analyses and the recorded spend: {{rc_match}} of {{rc_n}} values agree with the scorer's file to within $10^{-9}$ (the permutation and bootstrap draws follow the same seeds when the brands are taken in the scorer's order; in the brand table's alphabetical order the Consistency p is {{rc_k_p_table}}, which changes no verdict). The mention coding of the skincare, cosmetics and automotive answers, which uses each registry's locked text matcher, was not re-implemented; their counts were taken from the brand table.

# 4. Discussion

The overlap answered its question. On nearly the same day and the same questions, four of the legacy models and the three current models ordered the 112 Index brands alike ($\rho_{pw}$ = {{p_rho}}), and the legacy models still ordered them as they had at t₃ ({{c_rho}}), so the agreement is between panels and not an artefact of two drifting series. Under the pre-registered rule the splice condition is met, and places are compared only within a panel (both decided before the data). The pre-registration proposed three consequences for the Index: that the legacy series close at this round, that the round be published on both panels and that later rounds run on N3. After scoring, on 7 December 2026, the author approved applying them at the Index's next update; the pre-registration had left the go-live date to him (§9). The decision note is `osf/v48/postlock/INDEX_DECISION_2026-12-07.md`. The Index score itself agreed at {{i_rho}}.

The agreement was not uniform. In premium spirits the panels shared no top-three brand and places moved by {{d_mapc_v023}} on average, against {{o_mapc_v023}} between two legacy rounds in the same category. The category stays above the 0.30 series-break bar, so the pre-registered rule carries it across; a reader of the Index should still expect premium-spirits places on N3 to differ more from the old series than places in the other four categories.

The secondary Consistency result points the other way. Which brands a panel names consistently did not carry across ($\rho_{pw}$ = {{k_rho}}, FALSIFIED). Part of that may be design: the legacy $\varphi$ rests on one run of four models, the current one on up to three runs of three models with different decoding, and $\varphi$ is a second-order quantity that is noisier than recall. But the test was pre-registered with these designs, and its result is that the Consistency series does not bridge the panel change under this overlap. The splice rule depends on Presence only, as pre-registered, and the splice carries Presence only. Legacy and N3 Consistency did not rank brands alike ($\rho_{pw}$ = {{k_rho}}, {{k_verdict}}), so a $\varphi$ value measured on N3 is not comparable with the legacy $\varphi$ series. The author decided on 7 December 2026, after scoring, that $\varphi$ on N3 starts a new series, and that no places moved on $\varphi$ are computed across the change.

Two facts about the legacy panel matter beyond this study. The served-model check found a request for one model answered by another on every call, which the model name alone would have hidden; and GPT-4o's snapshot ends on 14 January 2027, so this overlap is the last on which the legacy panel can be measured.

# 5. Limitations

1. **Reduced panel.** The legacy half has four models where the published series had six: Claude Sonnet 4.5 was retired and Gemini 2.5 Flash was answered by another model. The old series is recomputed on the same four, so comparisons are like for like, but the published six-model values and the four-model values differ, and both are shown.
2. **Not the same day.** The halves were {{gap_days}} days apart (median call times); the study cannot separate the panel from the days.
3. **Designs differ by panel.** N3 has three runs of the category questions with provider-default decoding and a 16,384-token cap; the legacy round has one run with t₃'s runner settings (64, 1,024 or 2,048 tokens, or no cap for Gemini in v0.20 to v0.22). The contrast is the bundle a user meets, not the model alone; the N3 run-1 sensitivity addresses only the number of runs.
4. **Truncation.** Claude Opus 4.5 ended {{tr_L5_opus_open}} of {{trc_L5_opus_open}} open v0.23 answers at the cap; its recognition codes for those answers rest on cut answers, as at t₃.
5. **Judge change.** The open v0.23 answers were coded by Claude Sonnet 5.5 instead of Sonnet 4.5; the parity check bounds the change (216 of 216 binary codes) but does not remove it.
6. **Same IDs are not proof of same models.** The served-model check sees only what the interface reports.
7. **No human check.** Coding, scoring and the run-log check are automated; the run-log check (Entry 3) rests on a log and file times.
8. **Scope.** One market and language (US English); five categories chosen in May 2026; 16 to 24 brands per category, so per-category figures are imprecise; no multiplicity correction (programme convention).
9. **What is not claimed.** The study compares how two model panels rank the same brands. It does not test whether either ranking predicts awareness, choice or sales; predictive and behavioural validity are not claimed.

# 6. Future research

The first N3-only round after this overlap is where the ordinal splice is first used: places moved are computed between that round and the overlap round on N3. Whether Consistency can be carried across a panel change needs its own pre-registered design, with the same number of runs on both panels. The premium-spirits category, where the panels agreed least, can be studied in its own right before the Index draws conclusions from its place changes.

# Declarations {-}

## Conflict of interest {-}

{{COI}}

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The study analyses answers that large language models gave under their public interfaces.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## Data and code availability {-}

Materials are at OSF (osf.io/ec6wh), `v48/`. The anchor records list the deposit of the locked pre-registration with its scripts, tests and DEVIATIONS Entry 0 (`prereg/`, `anchor/`; checked before the first legacy call) and of the scoring outputs: the verdict file, the brand table, the run log and the run-once marker. The study folder in the repository also holds the legacy answers and their provenance sidecar (`data/`), the coding record (`data/coding/`), the coder wrapper, scorer and their tests (`scripts/`), DEVIATIONS Entries 1 to 3, the independent recomputation and the dated Index decision note (`postlock/`). t₅'s answers are in v0.45's deposit (`v45/`) and t₃'s in v0.41's (`v41/`). The code is in the programme's GitHub repository (github.com/thirdsystem-aias/aias) at tags `v0.48-prereg-r1` and `v0.48-L5-acquisition-locked`; the scripts that fill this paper and draw its figures are on the branch `v0.48-paper`.

# References {-}

González Castro, P. U. (2026). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026). *The AIAS™ Presence Measurement Protocol: Methodological Notes on Construct Validity and the Four-Regime Taxonomy* (v1.2). SSRN 6761698.

González Castro, P. U. (2026). *The AIAS Presence Measurement Protocol: Phase A Pivot-Validation Specification* (v1.3). SSRN 6797679.

González Castro, P. U. (2026). *The AIAS Presence Measurement Protocol v1.4: Recognition × Recall Decomposition and Multi-Component AI Availability*. SSRN 6799479.

González Castro, P. U. (2026). *The AIAS™ Presence Measurement Protocol: Multi-Statistic C2 Specification and Two-Channel Recall Decomposition* (v1.5). SSRN 6810758.

González Castro, P. U. (2026). *Substrate Pre-Screening, Independent Moderator Pathway, and Phantom Brand Persistence Phase B Extension* (AIAS Methodology v1.6). SSRN 6816340.

González Castro, P. U. (2026). *The AIAS Presence Measurement Protocol: CPC Consistency: A Pre-Registered Negative Result* (v1.7). SSRN 6878818.

González Castro, P. U. (2026). *A Mean-Independent Consistency Instrument for Cross-Model AI Presence: Redesigning CPC on a Quasi-Binomial Dispersion Basis* (AIAS Methodology v1.8). SSRN 6963359.

González Castro, P. U. (2026). *Two-Component AIAS Composite Calibration: Presence × Consistency* (AIAS Methodology v1.9). Working paper; OSF `ec6wh/methodology/v1_9`.

González Castro, P. U. (2026). *AI Availability as a Third Measurable Layer of Brand Availability: Five-Substrate Empirical Anchoring of the AIAS™ Presence Measurement Protocol* (AIAS 1.0). SSRN 6817841.

González Castro, P. U. (2026). *AI Presence in Audiophile headphones: AIAS v0.19*. SSRN 6809182.

González Castro, P. U. (2026). *AI Presence in Skincare: AIAS v0.20*. SSRN 6811441.

González Castro, P. U. (2026). *AI Presence in Cosmetics: AIAS v0.21*. SSRN 6815378.

González Castro, P. U. (2026). *AIAS™ v0.22: Automotive Substrate: Phantom Brand Persistence on a Heritage-Saturated Category*. SSRN 6829118.

González Castro, P. U. (2026). *AIAS™ v0.23: Premium Spirits Substrate*. SSRN 6834298.

González Castro, P. U. (2026). *CPC Version-Snapshot Stability: A Two-Arm Cross-Generation Test* (v0.32). SSRN 6898581.

González Castro, P. U. (2026). *Provider-Asymmetric CPC: A Pre-Registered Re-Analysis* (v0.33). SSRN 6909019.

González Castro, P. U. (2026). *Two-Wave Temporal Stability of an AI Brand-Recall Consistency Quantity: A Pre-Registered Longitudinal Re-Acquisition Across Five Product Categories* (v0.34). SSRN 6915458.

González Castro, P. U. (2026). *Control-Dependent Verdicts in a Phantom-Brand Consistency Contrast: A Pre-Registered Control-Flip Result on Frozen Multi-Substrate Inputs* (v0.35). SSRN 6921758.

González Castro, P. U. (2026). *Five-Month Stability of AI Brand Consistency and Presence: A Pre-Registered Third Wave on a Retiring Six-Model Panel* (AIAS v0.41). SSRN 7685100; OSF `ec6wh/v41`.

González Castro, P. U. (2026). *Cross-Generation Stability of AI Brand Presence and Consistency: A Pre-Registered Fourth Wave on the Newest Flagship Model of Each Provider* (AIAS v0.42). OSF only: `ec6wh/v42`.

González Castro, P. U. (2026). *Three-Week Stability of AI Brand Presence on the Newest Flagship Models: A Pre-Registered Retest Wave (t5) of the Five-Category Omnibus* (AIAS v0.45). OSF only: `ec6wh/v45`.

González Castro, P. U. (2026). *Does AI Brand Presence Hold Across Languages?* (AIAS v0.62). Source of the conflict-of-interest screen of the 112 registry units (DEVIATIONS Entry 0, Part F); no SSRN ID in the records.

Romaniuk, J., & Sharp, B. (2022). *How Brands Grow, Part 2* (Revised ed.). Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.

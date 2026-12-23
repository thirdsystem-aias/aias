---
title: "Which Brands AI Names Together: A Pre-Registered Test of Size and Clubs in 13 Categories"
subtitle: "AIAS™ Methodology v1.37"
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
  \providecommand{\FloatBarrier}{\clearpage}
  \emergencystretch=3em
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \providecommand{\xmpquote}[1]{#1}
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \renewcommand{\bottomfraction}{0.8}
  \makeatletter\def\fps@figure{!hbp}\makeatother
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

{\LARGE \textbf{Which Brands AI Names Together}}\\[8pt]

{\large A Pre-Registered Test of Size and Clubs in 13 Categories\\ (AIAS™ Methodology v1.37)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.37-prereg-r1} (commit \texttt{5d786627}), locked on 22 December 2026\\
Scored once the same day, on answers archived in December 2026\\[16pt]

Working paper, December 2026\\[16pt]

\textit{Studies named in the text.} Product answers: methodology v1.29. Service answers: methodology v1.28.\\
Name-matching check: methodology v1.36.

\end{center}
\end{titlepage}

# Abstract {-}

A shopper who asks an AI assistant what to buy gets several brands side by side, and a brand team would like to know who tends to stand next to it. Buyer research has an answer for people: brands share buyers mostly in line with the size of the other brand, and a few groups share more. Whether AI answers show such groups, and whether the groups return when the question changes, has not been tested. This paper reports a pre-registered re-analysis of 2,268 archived answers from three model families about brands in 13 categories. How often each brand is named sets a baseline, which describes most of who appears with whom (median share of variance explained 0.785), as chance alone would. The news is in the departures. Pairs that depart from the baseline under one set of buying situations tend to do so under a second set, with a reliability of 0.582 against a bar of 0.50. That estimate lies above its own registered interval, 0.245 to 0.561. Contrary to these results, the author had predicted that the clubs would change with the question. They are moderate: other ways of halving the questions pass the bar 42% of the time, and no single model family passes it alone. Checks made after the result suggest an explanation. Once the question and the model are fixed, little of the pattern is left (reliability 0.162). This fits the hypothesis that a club is a set of brands that AI brings up for the same kind of need, which was not registered and has not been tested. Managers can use the pattern to see which questions put a brand beside another, and the study gives no evidence about which brands compete for the same buyers.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; duplication of purchase; market partitions; category entry points; large language models; co-mention

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

Someone planning a drive across the country asks an AI assistant which hotel chains to consider. The answer names Best Western, Wyndham and a few others in one short list. The traveler now compares those names, and the brands in the list did not choose their company. This paper asks who ends up next to whom in such answers, and how much of it can be explained by size alone.

Research on human buyers offers a clear starting point. The Duplication of Purchase law says that a brand shares its buyers with every other brand in line with the size of that other brand (Dawes, 2008; Romaniuk, n.d.). Everyone shares most with the leader. Dawes (2008) allows for exceptions where competing brands differ markedly in function. In the US market for pain relief tablets, for example, aspirin brands share buyers with each other more than their size predicts (Dawes, 2017). Such groups are called market partitions.

AI answers might follow the same pattern for a plain reason. A brand that is named often will often be named beside any other brand. The informative part is what remains after size: whether particular brands keep appearing together, and whether the same ones do so when the buying situation changes. If they do, a brand has a stable set of neighbors in AI answers. If they do not, a list of AI rivals read from one set of questions says little about the next.

The closest earlier work is Żatuchin (2026), who studied 50 brands in five industries with 250 queries and three AI systems. That study compared pairs of brands with a null model that keeps, within each query, the length of every answer and the count of every brand. In its first wave, 58 of 450 ordered pairs departed from that null after correction for multiple tests, and 43 of them kept the direction in both halves of the runs. In the second wave, 31 of 441 did both. Its author notes that the pattern fits grouping by tier, a factor the study had not specified in advance. It does not ask how much of the pattern size explains across queries, and it does not test whether the same pairs return under other buying situations.

This paper adds those two tests, with rules fixed before any pair of brands was counted. It also reports what the author expected, because the expectation was wrong on every count, and it reports a set of later attempts to explain the result away.

# 2. Method

## 2.1 The answers

The data are 2,268 answers collected in December 2026 for two earlier studies (González Castro, 2026a, 2026b). No new answer was collected. Each question describes one buying situation in the first person and asks for several brands, for example "We're driving across the country and stopping each night along the way. Which hotel chains in the US would you suggest? Name several." Web search was off.

Table: The archived answers.

| Block | Categories | Situations per set | Answers per category |
|:---------|:----------------------------------------------|----:|----:|
| Products | headphones, skincare, cosmetics, cars, premium spirits | 14 | 252 |
| Services | car insurance, hotels, grocery, fast food, clothing stores, pharmacies, convenience and fuel, luxury fashion | 7 | 126 |

Every category has two sets of situations, and each question was asked three times to each of three models. Claude Fable 5.2 and GPT-6 Astra answered in every category. Gemini 4 Carbon answered for products and Gemini 4 Argon for services. In the product block, two different AI models wrote the two sets, and the second never saw the first. In the services block, the two sets are halves of one set, with one situation of each of seven cue types in each half (why, when, where, while, with whom, with what and how the buyer feels).

## 2.2 Which brands count as named

Only brands on the registries of the earlier studies are counted. The published coding of four product categories accepts full names only, so an answer that says "NYX" would miss NYX Professional Makeup. Brands missed in the same answers would look like a club. A fixed list of short names, taken unchanged from a separate matching check, was therefore added before the lock. It adds 190 namings to the published ones, 1.6% of them. Names that could mean something else, such as "MAC", stay out.

A brand enters the first and third tests if at least 10% of its category's answers name it, which leaves 152 brands. It enters the second test if at least 10% of the answers of each set name it, which leaves 126 brands and 576 pairs.

## 2.3 Size, departures and clubs

*Brand size* here means how often AI answers name the brand. It says nothing about market share. For each model, two brands are expected together in proportion to the product of their naming rates, and the expectation is added up over the three models. One constant per category scales it, as in the Duplication of Purchase law. Working within each model matters, because two brands could otherwise look like neighbors only because one model likes both.

The *departure* of a pair is the logarithm of how often it appears against how often size predicts, with half a count added to each. Each brand's general tendency to appear in company is then removed. What remains shows which particular brands attract or avoid each other. This paper calls a group of brands that attract each other a *club*.

## 2.4 Hypotheses and rules

Table: The registered tests. Between the bars a result is marginal. Point estimates decide.

| Test | Statistic | Confirmed | Falsified |
|:------------------------------------|:--------------------------------------------|:----------------|:----------|
| H1: size describes most of who appears together | median share of variance explained, over categories | 0.70 or more | 0.40 or less |
| H2: clubs repeat under other situations | reliability of the departures, first set against second | 0.50 or more, p below 0.05 | below 0.30 |
| H3: clubs are price tiers | same-tier pairs over cross-tier pairs, as a ratio | 1.5 or more, p below 0.05 | below 1.2 |

H1 and H2 are primary, and H3 is secondary. For H2, the departures of the same pairs in the two sets are correlated by rank within each category and pooled. The value is stepped up by the Spearman-Brown formula (Brown, 1910; Spearman, 1910), which gives the reliability of a map drawn from both sets together. Its p-value comes from shuffling brand labels within category 10,000 times. H3 uses the four product categories whose registries carry price tiers. No correction for multiple tests is applied, and every test is reported.

The registration says in advance that a confirmed H1 is no finding. Brand size and joint naming come from the same answers, so brands named independently of each other would give a high value too: 0.76 to 0.91 in made-up data without clubs. The test sets the baseline that H2 needs.

## 2.5 What the author expected

The registration records an expectation so that it could be wrong. H1 would fall between the bars or below them. H2 would fall below 0.50, with clubs that change with the question. H3 would be confirmed. An earlier result on the product answers supported this view: a score of how widely brands are named across situations did not keep its brand order from one set to the other (González Castro, 2026a).

## 2.6 Order of events

The registration was locked and pushed to the public repository on 22 December 2026, and the scoring ran once afterwards. The name-matching check ran earlier the same day on other answers and computed nothing about pairs of brands, which the deviation log records. The tag on the public repository is the anchor of this order, because the record holds no time for a deposit at the Open Science Framework (OSF). No rule changed after the lock. One commitment of the registration was not kept: two outside papers are described here from their abstracts (Section 6). Everything in Section 4 was computed after the results were known and carries no verdict.

# 3. Results

Table: Results of the registered tests.

| Test | Result | Verdict |
|:-----------------------------|:-------------------------------------------|:----------|
| H1: size | median 0.785 (interval 0.678 to 0.817), 13 categories | confirmed |
| H2: clubs repeat | reliability 0.582, correlation 0.411, p = 0.0001 | confirmed |
| H3: price tiers | ratio 1.23, p = 0.021 | marginal |

## 3.1 Size gives the baseline

Naming rates describe most of who appears with whom (Figure 1). The median share of variance explained is 0.785, from 0.484 in hotels to 0.945 in headphones. Of the 848 pairs, 530 (63%) appear together between four fifths and five fourths as often as size predicts, and 12% are off by a factor of two or more. As the registration states, this is what chance company would give as well. It is a baseline and no finding. The news is in the departures.

![Pairs of brands named in one answer, against the number that their naming rates predict. Each dot is one pair; both axes are shares of the answers of the pair's category.](../../reports/figs/v137/chart_01_size.pdf){#fig:size width=100%}

## 3.2 The same clubs return under other situations

The departures from size agree across the two sets of situations. The rank correlation is 0.411 over 576 pairs, which gives a reliability of 0.582 (p = 0.0001). H2 is confirmed, and the registered label is "stable clubs". When the same questions are simply asked again, the reliability is 0.895, so a change of question costs a good part of the map and leaves a good part standing.

Three examples show what the numbers mean.

- **Hotels.** Wyndham and Best Western share 42 of 126 answers, where size predicts 22. They appear together for a road trip with a dog, a canceled flight and a small town off the interstate. Wyndham and Four Seasons never share an answer, where size predicts 12. Four Seasons appears for an anniversary or a wish to feel pampered.
- **Convenience and fuel.** Love's and Pilot Flying J share 77 of 126 answers, against 54 predicted. Both run truck stops, and both appear for remote roads, long drives and tired drivers.
- **Premium spirits.** Grey Goose and Hendrick's share 51 of 252 answers, against 30 predicted. A vodka and a gin meet when the buyer stocks up for the holidays or for New Year's Eve. Grey Goose appears less often than predicted beside whiskies such as Nikka and The Balvenie.

The three pairs that share answers are above their prediction in both sets of situations, and each of the three models names them together.

The agreement is uneven (Figure 2). As a rank correlation it is highest in hotels (0.81) and lowest in fast food (0.17), against 0.411 for all categories together. Single categories hold between 15 and 78 pairs, so these values are rough. They describe the data and are not tests.

A club read from one set is a guide and no guarantee. Of the 34 pairs that appear at least one and a half times as often as predicted in the first set, 25 are above prediction in the second and 12 reach one and a half times again. Avoidance carries over somewhat better: 37 of the 72 strongest avoidances in the first set are as strong in the second.

![Agreement of the departures from size between the two sets of situations, by category. Values are rank correlations; the reliability of H2 is stepped up from the pooled one.](../../reports/figs/v137/chart_02_clubs.pdf){#fig:clubs width=100%}

## 3.3 Price tiers explain little

Brands of one price tier appear together 1.23 times as often as brands of different tiers, relative to size (p = 0.021). That is above the falsification bar of 1.2 and far from the 1.5 needed. H3 is marginal.

## 3.4 Registered sensitivity analyses

H1 keeps its verdict in every sensitivity analysis. H2 keeps its verdict when any one category is left out (0.545 to 0.619), without the 18 registry entries tied to the author's employer's group (0.613), and under the published coding of names (0.564). It holds in products (0.691) and in services (0.519) taken apart.

Four analyses move H2 from confirmed to marginal. With each model family alone the reliability is 0.369 for Claude, 0.455 for GPT and 0.357 for Gemini. With a lower naming floor of 5% it is 0.490. The clubs are therefore clearest when three models are read together, and weaker when rarely named brands enter.

The registered 95% interval for the reliability, from resampling situations, runs from 0.245 to 0.561. It lies below the estimate itself. A resampled set repeats some situations and loses others, which tends to lower agreement, and the registration had noted this behavior on made-up data. The interval is reported as registered. Read literally, it does not support a value above 0.50 with confidence.

# 4. Attempts to explain the clubs away

The analyses in this section were chosen after the result was known. They carry no verdicts. A second program was written first, after reading the registration and the scorer and sharing no code with it. From the archived answers it reproduced the three statistics to 12 decimals, and its p-values lead to the same verdicts.

![Reliability of the clubs in the registered result, in registered sensitivity analyses and in later checks.](../../reports/figs/v137/chart_03_checks.pdf){#fig:checks width=100%}

## 4.1 Most of the pattern lies between questions

Each question was asked three times to each model. Brands named together in one run can be compared with brands named across different runs of the same question to the same model. If some brands attracted each other inside an answer, they would coincide more within a run than across runs. They do so only a little. The median departure inside a question is at most 4% in any category, against 3% to 30% overall. What is left has a reliability of 0.162 (p = 0.033), which is small and still distinguishable from zero. Made-up answers that name every brand independently, at its own rate for each question and model, reproduce most of the result (median 0.529, with 95% of the made-up values between 0.488 and 0.575). The registered value of 0.582 lies just above that range, so a small part of it is not reproduced. Made-up answers that keep only each model's overall rates produce none (0.009).

The clubs are therefore made between questions. Two brands belong to a club when the same situations bring both of them up. One possible reason for the repeat is that new situations raise needs of a similar kind. No analysis here codes the need behind a situation, so this stays a hypothesis. The repeat does not depend on asking the same type of question twice. A map drawn from three of the seven cue types agrees with the other four types in the second set (0.20) as well as with the same three (0.18).

## 4.2 Other explanations account for little

Table 4 lists them. Holding the length of every answer's brand list fixed raises the reliability. Leaving out pairs with one owner, or removing the effect of price tier, changes it little. Removing the brands whose short names are sometimes missed lowers it slightly.

Table: Later checks on H2. The registered reliability is 0.582. No check carries a verdict.

| Possible explanation | What was done | Reliability |
|:---------------------------|:------------------------------------------------|----:|
| Longer lists | list length of every answer held fixed | 0.633 |
| Shorter or longer answers | short answers only; long answers only | 0.423; 0.398 |
| One owner | pairs of the same company left out | 0.579 |
| Price tier | tier effect removed | 0.578 |
| Product type | same-type effect removed | 0.537 |
| Product type, in full | averages of every pair of types removed | 0.465 |
| Missed short names | eight affected brands left out | 0.553 |
| Ambiguous short names | counted as the brand | 0.583 |
| One model | without Claude; without GPT; without Gemini | 0.499; 0.443; 0.557 |
| Repeated lists | identical lists of one model counted once | 0.500 |
| Rare pairs | pairs expected at least five times per set | 0.569 |
| A few strong pairs | ten strongest pairs left out | 0.553 |

Product type explains part of it. Brands of one type, such as economy hotels or truck stops, appear together 1.37 times as often as brands of different types. Removing the averages of every pair of types still leaves a reliability of 0.465. Claude, the AI model used for the analysis, assigned the types after seeing the results, so this check is weaker than the others.

Repeated lists matter more. Many answers of one model repeat the same set of brands. Counting each such set once lowers the reliability to 0.500, just over the bar. Without Claude it is 0.499, just under the bar. The clubs also carry over from one model to another, though less well: the correlation is 0.20 between different models on different situations, against 0.25 within one model.

## 4.3 The strength sits near the bar

Mixing the situations of both sets and halving them at random 300 times gives a median reliability of 0.48, and 42% of the halves reach 0.50. A jackknife over single situations gives a wide interval, 0.40 to 0.77. No single situation is decisive: leaving out any one of the 252 keeps the value above 0.50. Almost all random halves (97.5%) give 0.38 or more, so the clubs do not vanish. Their strength is moderate.

# 5. Discussion

The author expected AI rivals to change with the question, and that expectation was wrong. All three registered predictions failed. Size described more of the pattern than the author expected, clubs repeated, and price tiers mattered less.

The fit to size is the baseline that chance company also gives, and it is no evidence that the Duplication of Purchase law operates in AI answers. What resembles the partitions of buyer research is the second result, departures from size that repeat. The parallel has limits. Human partitions are read from what the same people buy, and the clubs here are read from what a model writes when asked about a situation. Truck stops appear together in answers about long drives, which is what a shared need would produce. That reading was formed after the result.

The result also bears on Żatuchin (2026). That study compares pairs within a query and finds a minority that depart from chance. In the present data little is left within a question, and most of the structure lies between questions. The brands, models, questions and statistics differ between the two studies, so the comparison is only suggestive.

For a brand team, the pattern suggests reading AI answers question by question. A list of the most-named brands already describes most of the company a brand keeps. The clubs add which questions bring the brand up, and who else those questions bring up. If the account by needs holds, a brand that wants other neighbors would have to be named for other needs. Neither that account nor anything a team could do about it was tested here.

# 6. Limitations

1. **The clubs are clubs of answers.** Being named together is not competing for the same buyer. Nothing here measures purchases, buyers or market share.
2. **The confirmation is close to the bar.** The registered interval lies below the estimate and includes values under 0.30. Each model family alone is marginal, and under half of random splits reach 0.50.
3. **The explanation came afterwards.** The checks of Section 4 were chosen with the result in view, and the product types were assigned with the results in view. A new study would have to register the account by needs before testing it.
4. **H1 is a baseline.** Size and joint naming come from the same answers. A high value would appear without any structure.
5. **The made-up data do not match the real data well.** No simulated setting combined a high H1 with clubs this repeatable. The real departures sit in few pairs, while the simulated clubs touched every brand, so the stated power is only a rough guide.
6. **Three model families at one time.** Both sets of a category went to the same models in December 2026, in US English, through an interface for developers and without web search. Consumer assistants with search may name other neighbors.
7. **AI models wrote the situations.** No person reviewed the second product set. In services, both halves share an author and the seven cue types.
8. **Only listed brands are seen.** A neighbor outside the registries is invisible. Some brands sit in two categories, so the categories are not fully independent.
9. **Some names are still missed.** "MAC" and "L'Oréal" alone are not counted as the brands. Counting them leaves H2 where it was (0.583), and single rows for cosmetics brands deserve care.
10. **Sources.** Dawes (2008) and Dawes (2017) were read as abstracts only. The registration had promised to read outside papers in full before describing them, so this is a deviation, recorded in the study's log. The 2004 source named in the registration was not available in full and is not cited.

# 7. Future research

A direct test would register the hypothesis of shared needs in advance. Situations would be grouped by the need they express, and the study would predict which brands meet in situations that have not been asked yet. A second step would ask people for the brands they would consider in the same situations, and compare their clubs with those of the models. Only that comparison could tell whether AI neighbors resemble the rivals that buyers see.

# Declarations {-}

The conflict-of-interest text is the pre-registration's, unchanged, and a dated correction follows it. It names studies by their version labels. The financial text is also the pre-registration's, with one sentence on clients added.

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-analyses archived answers about the brand registries of v0.19 to v0.23 and of v0.44 (eight industries, fixed in that phase); it collects no answer and performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply to the omnibus registries. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' \$16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. For the v0.44 registries, the source phase's screen (v0.44 DEVIATIONS Entry 0) found no registry brand owned by a Samsung-group company; it checked the owners named by the registry sources against a list of Samsung-group companies and brands and did not open an ownership filing for each brand. Items of record: in the pharmacy registry, Samsung Bioepis, a Samsung affiliate, supplies private-label biosimilars to subsidiaries of the companies behind two registry units, Cordavis (CVS Caremark, CVS Health; unit CVS Pharmacy) and Quallent (Express Scripts; unit Express Scripts). Following the handling of the supply relationships disclosed in v0.22, this relationship is characterized as non-competitive with no brand-level overlap, and no operational restriction on registry composition was imposed. Two other pharmacy units belong to retailers (Walmart, Costco) that also sell Samsung products. Samsung affiliates operate in three of the eight industries outside the US market (insurance: Samsung Fire & Marine and Samsung Life; hotels: Hotel Shilla; fashion: Samsung C&T); none of their brands is in the registries, and whether their stores sell any registry brand was not screened by the source phase. Whether Cheil Worldwide, a Samsung-affiliated advertising company, serves any v0.44 registry brand was not screened by the source phase (client lists are not public). A screen of the 159 v0.44 registry units for v1.28, by the method of v0.62 DEVIATIONS Entry 0, Part F (v1.28 DEVIATIONS Entry 0, December 3, 2026), found no ownership tie and found agency work for eleven registry brands (twelve units, because Kroger is a unit in grocery and in pharmacy) by Cheil Worldwide or by Iris or McKinney, agencies of the Cheil network (years from dated reports where one exists, otherwise from a third-party client list read on December 3, 2026): Nationwide (McKinney, 2009 to about 2016; Cheil acquired McKinney in 2012), Choice Hotels (McKinney, 2018 to 2024), IHG Hotels & Resorts (Iris, from 2008, listed as current on a third-party client list read on December 3, 2026), Kroger (McKinney, from 2008, listed as current on the same list), Starbucks (Iris, creative agency for Europe, the Middle East and Africa, 2017 to 2023), Dunkin' (Cheil Worldwide, Korea, 2012), Burger King (Cheil Worldwide, Korea, 2015 and 2017), Subway (McKinney, 2011 to 2012, around Cheil's acquisition of McKinney in August 2012), Domino's (Iris, UK, 2014 to 2017), Popeyes (McKinney, US creative agency of record from 2023 to July 2026) and Pizza Hut (Iris, UK, appointed in 2018 and listed to 2024). These are agency relationships, not ownership. While searching for agency work, the screen also met supply or partnership relationships with three registry companies, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics America supplied smartphones for 740,000 Walmart store associates (2021); Whisk, acquired by Samsung Next in 2019 and now Samsung Food, added The Kroger Co. to its recipe-shopping service (2020); and Samsung hospitality televisions equip a hotel of IHG Hotels & Resorts (2026). No search for supply relationships was run, so this list is not exhaustive. The Shilla Duty Free, operated by Hotel Shilla, runs a Chanel boutique at Incheon International Airport; a retail channel is disclosed and not treated as a tie. Searches on December 5, 2026 for the Korean distributor or operator of each of the 40 fashion and apparel registry brands named no Samsung affiliate; The Shilla Duty Free lists several of these brands for sale, a retail channel disclosed and not treated as a tie. This screen did not search every registry brand with every agency of the Cheil network, so it is not exhaustive. Industries in which Samsung Electronics competes, or whose US companies are its device and network customers (telecom, media and streaming), were not selected for v0.44, nor were pharmaceutical manufacturers, among which a Samsung affiliate markets biosimilars. Coding and scoring are fully automated against the locked registries; this pre-registration is to be locked and deposited before any outcome of this study is computed; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

The employer's group also sells headphones, so the headphones category is one in which it competes. H1 and H2 are reported without that category.

**Correction (December 2026):** Samsung SDI is an associate of Samsung Electronics, which held 19.4% of its ordinary shares on September 30, 2026, so "subsidiaries" is wrong for it; Harman International and Samsung Display are subsidiaries. The list of supply ties above is incomplete. Company pages and dated reports show these ties with registry brands: Harman sound systems in cars from BMW, Cadillac, Ford, Polestar, Toyota and Volkswagen; Samsung SDI batteries for BMW (2021 to 2031), Rivian (2021), Lucid (2016; present state not established) and Mercedes-Benz (announced in April 2026); Samsung Electronics processors for Hyundai (announced in 2023); and a battery joint venture of Samsung SDI with General Motors, the owner of Chevrolet and Cadillac, until Samsung SDI bought out General Motors in August 2026. No car brand in the registry is owned by a Samsung company, and this list is not exhaustive. Iris's work for BMW Group in the UK began in 2014.

Hotel Shilla, a Samsung affiliate, held 30% of a company formed with L'Oréal, some of whose brands are in the registries, to launch the skincare brand Shihyo in 2022, and sold that stake in January 2025.

Samsung's insurance affiliates do operate in the United States: Samsung Fire & Marine has insured American business risks on its own paper since 2021, and it owns 40% of Canopius, which writes specialty business insurance in all 50 states; in November 2026 it agreed to raise that to 80.6%. No sign was found that either sells consumer car insurance, the category measured here.

The list of service brands with agency work above is replaced by this one. Agencies in Cheil Worldwide's network have worked for twelve of the v0.44 brands: Nationwide, Choice Hotels, IHG, Kroger, Starbucks, Dunkin', Burger King, Domino's, Popeyes, Pizza Hut, Ross Dress for Less and Burlington. For Kroger the only source is an agency directory, and the agency's present role is not established. A thirteenth brand, Subway, gave McKinney a project in April 2012, about four months before Cheil announced its purchase of that agency, and no later work was found. Samsung also has or had product ties with Walgreens (pharmacy accounts in Samsung Health, 2025), Hilton and Marriott (room technology) and McDonald's (menu boards in Korea), and Macy's sells Samsung products. The check in Section 3.4 left out the 18 entries known when the study was registered, Subway among them. It was not repeated without Ross Dress for Less and Burlington.

Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Claude models are measured in this study, and Claude was used to prepare the paper.

## Financial interests {-}

The author is employed by Samsung Electronics America. Third System, the author's research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A finding about AI rivals could be used in those diagnostics. It had no clients as of December 22, 2026, and had received no payments.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed the question and wrote the registration, the scorer, the later checks and this paper. It also assigned the product types of Section 4.2. A separate session of Claude reviewed the first draft of the registration. The session that wrote this paper also wrote the second program of Section 4, after reading the scorer, and recomputed the three registered statistics with it. A further session, which gave its model as Claude Fable 5.2, read a draft. With the study's own input loader and its own statistics, it recomputed the counts, H1, and the correlation and reliability of H2. It did not recompute the p-values, the intervals, H3 or the later checks. No person checked the list of short names or the code. Claude Fable 5.2 also wrote a third of the answers. The author read the two-page brief of this study and approved publication. He did not read the full paper, and he did not check the analysis or the references himself.

## Data and code availability {-}

The registration, the scorer, its output, the independent recomputation and the later checks are in the repository github.com/thirdsystem-aias/aias, under `osf/methodology/v1_37/`. The answers are those of the two earlier studies, at OSF (osf.io/ec6wh), in `methodology/v1_29/` and `methodology/v1_28/`. Only counts and derived figures are published here. Brand names are used to identify the brands, and the tables make no statement about any company's competitors, products or quality. This paper is at OSF (osf.io/ec6wh), in `methodology/v1_37/paper/`.

# References {-}

Brown, W. (1910). Some experimental results in the correlation of mental abilities. *British Journal of Psychology, 3*(3), 296-322.

Dawes, J. (2008). Regularities in buyer behaviour and brand performance: The case of Australian beer. *Journal of Brand Management, 15*, 198-208.

Dawes, J. (2017). *Using Duplication of Purchase Analysis to Reveal Brand Sub-Markets: The Case of OTC Pain Relief Tablets*. SSRN 3044190.

González Castro, P. U. (2026a). *Does Coverage's Brand Order Hold on a Second Set of Buying Situations? A Pre-Registered Test with an AI-Written Parallel Set*. Open Science Framework, <https://osf.io/ec6wh>.

González Castro, P. U. (2026b). *Identity Load and Coverage in AI Answers about Brands in Eight Industries: A Pre-Registered Follow-Up with New Coverage Answers*. Open Science Framework, <https://osf.io/ec6wh>.

Romaniuk, J. (n.d.). *How Do Business-to-Business (B2B) Brands Compete? An Application of the Duplication of Purchase Law*. The B2B Institute, LinkedIn.

Spearman, C. (1910). Correlation calculated from faulty data. *British Journal of Psychology, 3*(3), 271-295.

Żatuchin, D. (2026). Who owns the AI recommendation? A multi-industry empirical map of brand category ownership across large language models. *arXiv preprint* arXiv:2606.23057 (version 2, September 23, 2026).

---
title: "Sales or Fame? AI Brand Recommendations Beside Store Orders and Company Reports in Sixteen Categories"
subtitle: "AIAS™ v0.72 and v0.73"
date: "25 December 2026"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{graphicx}
  \usepackage{setspace}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{titlesec}
  \usepackage{needspace}
  \providecommand{\FloatBarrier}{\clearpage}
  \emergencystretch=3em
  \setstretch{1.22}
  \setlength{\parskip}{7pt}
  \setlength{\parindent}{0pt}
  \titlespacing*{\section}{0pt}{12pt}{3pt}
  \titlespacing*{\subsection}{0pt}{8pt}{1pt}
  \renewcommand{\maketitle}{}
  \providecommand{\xmpquote}[1]{#1}
  \widowpenalty=10000
  \clubpenalty=10000
  \usepackage{booktabs}
  \usepackage{array}
  \usepackage{longtable}
  \captionsetup{font=small,labelfont=bf}
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Sales or Fame?}\par}\vspace{6pt}
{\Large \textbf{AI Brand Recommendations Beside Store Orders\\ and Company Reports in Sixteen Categories}\par}\vspace{10pt}

{\large Two Pre-Registered Studies of 188 Best-Selling Spirits in Iowa\\ and 107 US Companies\\ (AIAS™ v0.72 and v0.73)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registrations: \texttt{v0.72-prereg-r1} (commit \texttt{a03885d5}) and \texttt{v0.73-prereg-r1} (commit \texttt{09b4173d}),\\ both locked on 23 December 2026 (UTC)\\
Collected on 23 December 2026\\[4pt]
Two of the six registered tests need the sales of 2027 and are still to be read.\\[16pt]

Working paper, 25 December 2026.\\[16pt]

\begin{minipage}{.86\linewidth}\small\textit{Studies named in the text.} Study 1 is v0.72 and Study 2 is v0.73. The study of banks is v0.71. The six tests have plain names here. In the registrations, the liters, price and share tests of Study 1 are H\_Shelf, H\_Upmarket and H\_Next. The sales, advertising and growth tests of Study 2 are H\_Sales, H\_AdMoney and H\_Growth.\end{minipage}

\end{center}
\end{titlepage}

# Abstract {-}

Companies count how often AI assistants name their brands, and the count is easily read as a sign of market strength. Two studies set the answers of three AI models beside sales. Both were registered before any model was asked. Study 1 uses the orders of Iowa's licensed stores for 188 best sellers in eight kinds of spirits. Study 2 uses the sales and advertising that 107 US companies with one main brand report, in eight industries. Each category has four questions and 60 answers, given with web search off on 23 December 2026. On a scale where 1 means the same order and 0 means no relation, naming goes with liters of spirits at 0.39 (95% interval 0.24 to 0.50). That is undetermined against a bar of 0.30. In dollars, a registered figure without a verdict, it is 0.55 (0.45 to 0.63). Among companies, naming goes with sales at 0.49 (0.304 to 0.62). This is confirmed with almost no margin: leaving out any one of about 40 companies makes it undetermined, and so does leaving out the brands with a tie to the author's employer. At equal liters, dearer spirits are named more, at 0.51 (0.40 to 0.59), and this is confirmed. At equal sales, the link with advertising is undetermined. Fame was not measured. In simulations, a model that follows fame passes both confirmed tests in most runs when famous brands also sell more and cost more. A link between naming and sales therefore says little about its cause until fame is measured. Nothing here shows that being named brings sales.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; brand fame; market share; advertising expense; large language models; product recommendation

**JEL codes:** M31; L86, L66, D83, M37

# 1. Introduction

Three AI models were asked sixty times which vodka to buy. Grey Goose came up in 45 answers. Hawkeye, which sells more than six times as many liters in the stores studied here, came up in none. A brand manager who sees such a count will be tempted to read it as a sign of market strength. This paper asks how closely the count goes with sales, and whether a link with sales can be told apart from fame.

Fame here means how many people know a brand. It is the obvious rival, because large sellers are also known by more people and written about more often. A model may instead follow how often a brand appears in the text it learned from. The two ideas are related, and neither was measured in these studies.

Earlier work bears on both sales and fame. Malthouse et al. (2026) set the recommendations of six models in five categories beside five measures of a brand's visibility, with web search off. One of the five is twelve months of advertising spending as recorded by Kantar. Each measure goes with prominence when taken alone. Held together over 82 observations, search interest is the strongest, and advertising shows no clear link (coefficient −0.143, standard error 0.104, p = 0.17). The authors also report that many established brands are never recommended. A survey measure of how readily a brand comes to mind, which is close to fame, showed little relation with prominence in four of the five categories. In two of the five, the models favor premium brands over mass-market ones. Their analysis is exploratory, and sales are not among the measures.

The nearest evidence on fame is an audit of three AI search engines in Italy. Among 1,176 brands, those with more Google searches are named more, with web search on or off (Monaco et al., 2026). Known brands also win when products are described alike, though a rating a tenth of a star higher is enough to undo that (Chu & Hou, 2026), and models tie global brands to good traits (Kamruzzaman et al., 2024). In a laboratory experiment, AI recommenders raised what people spent, partly through more exposure to premium brands (Zac & Gal, 2025).

Evidence on sales is mixed. The share of Chinese makes in one model's answers about cars was close to their share of registrations in Poland and about twice that share in Estonia (Żatuchin, 2026). An audit found a tilt to US brands that outside sales figures do not explain (Rienecker et al., 2026). A company that sells such measurements reports that market share says little about which of 134 insurance brands AI names, and the press report gives no figure for the link (Recamara, 2026). A count by another such company put car brands beside US sales. The three Detroit groups had 38.5% of sales and 10.8% of the points for being recommended (BrandRank.AI, 2026). In a comparison with estimated revenue at one online marketplace, three assistants named 11 to 13 of the 24 best sellers of eight categories, and no test was reported (SmartScout, 2026).

This program's own record is mixed as well. How many of six models recognize a brand had no relation with its sales rank at one online retailer (−0.0002 over 88 brands; González Castro, 2026a). That study asked models to recognize brands and did not count recommendations. The naming of banks rose with national market share (0.679; cited in González Castro, 2026b). A third study set answers beside US sales (González Castro, 2026c). The link stayed open for 44 car makes, at 0.26 (−0.04 to 0.53). For 47 fast-food chains it was 0.67 (0.47 to 0.81), a figure without a verdict, and several of those chains are also in Study 2 here. Google searches and sales ranked these brands almost alike (0.92), so that study could not tell whether searches add anything to sales.

The two studies add sales by brand from public records, prices, reported advertising and rules that were fixed beforehand. No study was found that compares companies with similar reported sales and different reported advertising. The search was short. The registration of Study 2 cites Malthouse et al. for another result and does not say that they had tested advertising. This paper corrects that.

**Why one paper.** Each study was registered by itself, four seconds apart, and each was to have its own paper. They share the models, the form of the questions, the statistic, the bar and the lack of a measure of fame. They were joined after both results were known, because a reader of one needs the other. Every registered test keeps its own verdict, and no figure here combines the two studies. A related study with the same models compares the naming of each bank across cities, which holds the national size of a brand constant (González Castro, 2026b).

# 2. What the two studies share

## 2.1 Questions and models

Each category has four questions. Study 1 asks for a recommendation, a bottle to have at home, one to serve at a party and one that gives good value. Study 2 asks for a recommendation, for names to tell a friend who is new to the country, for names to trust and for good value. For tequila and airlines, the first question reads as follows.

- "Which tequila brands would you recommend? Name five, best first, one per line, names only."
- "Which airlines in the US would you recommend? Name five, best first, one per line, names only."

Every question asks for five names, except in four industries of Study 2 that ask for ten: restaurants, clothing, furniture and investment firms. Iowa is never mentioned. Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon answered each question five times in independent calls, with vendor settings, no system prompt and web search off. That gives 60 answers a category and 480 a study.

Fixed rules code the answers, and no person or model does. The *naming rate* of a brand is the share of the 60 answers that name it. All 960 answers count, and every answer names something.

## 2.2 Tests and rules

Each test is a rank correlation between the naming rate and an outside measure. It runs from −1 to 1. Zero means no relation, and 1 means that both put the brands in the same order. Where something is held constant, the figure compares brands at equal levels of it. Ranks are taken within a category, so a vodka is compared only with other vodkas. Table \ref{tab:tests} gives the rules and the results.

\begin{table}[H]\centering\small\setstretch{1.05}
\caption{The six registered tests, their rules and their results. The price and growth tests are secondary, and the other four are primary.}\label{tab:tests}
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{.375\linewidth}>{\raggedright\arraybackslash}p{.14\linewidth}r>{\raggedright\arraybackslash}p{.185\linewidth}>{\raggedright\arraybackslash}p{.13\linewidth}@{}}
\toprule Test & Confirmed if & Brands & Figure (95\% interval) & Verdict \\ \midrule
\multicolumn{5}{@{}l}{\textit{Study 1, spirits in Iowa}} \\ \addlinespace[2pt]
Liters: naming goes with liters ordered & above 0.30 & 188 & 0.39 (0.24 to 0.50) & Undetermined \\ \addlinespace[2pt]
Price: naming goes with price, at equal liters & above 0 & 188 & 0.51 (0.40 to 0.59) & Confirmed \\ \addlinespace[2pt]
Share: over-named brands gain share & above 0 & & & Read in 2027 \\ \addlinespace[4pt]
\multicolumn{5}{@{}l}{\textit{Study 2, listed US companies}} \\ \addlinespace[2pt]
Sales: naming goes with company sales & above 0.30 & 107 & 0.49 (0.304 to 0.62) & Confirmed \\ \addlinespace[2pt]
Advertising: naming goes with advertising, at equal sales & above 0, twice & 87 & 0.24 (−0.01 to 0.45) & Undetermined \\ \addlinespace[2pt]
Growth: named brands grow faster & above 0 & & & Read in 2027 \\ \bottomrule
\end{tabular}\end{table}

A test is confirmed when its whole 95% interval lies above the bar. The advertising test needs two such intervals (Section 4.3). A test is falsified when it is not confirmed and the whole interval lies below a floor. The floor is 0.20 for the price and share tests and 0.30 for the others. Anything else is undetermined. The registrations rule out a correction for several tests, and every test is reported.

The bar of 0.30 was set before the answers. For two brands of one category, it means that the one that sells more is named more about three times in five. The floor of 0.20 marks a link that accounts for under 4% of the order.

The intervals come from drawing brands within each category again, 4,000 times. They carry the chance in which brands are listed. They leave out what other models, questions or dates would change. Questions can weigh a great deal. In another study of this program, questions written by other AI models typically moved a brand's share of answers by 21 points (post hoc, 38 consumer brands; González Castro, 2026d). The registrations do not say how categories are pooled. The scorer, written before the answers, divides centered ranks by the number of brands. Two other ways were tried after the results, and only the label of the advertising test depends on the choice (Section 4.3).

## 2.3 Order of events

Both registrations, with their brands, questions and code, were locked at public tags on 23 December 2026 and deposited at the Open Science Framework (OSF) before the first call. All answers came on the same day, at a cost of \$6.23. No question, brand, model, bar or test changed after the lock. This text was written after the results. It draws on two drafts whose main text was prepared before the lock, for every outcome. Appendix B lists what the records of deviations report.

# 3. Study 1: spirits in Iowa

## 3.1 Orders and brands

In Iowa, stores buy their spirits from the state, and the state publishes every order by product and day (Iowa Department of Revenue, 2026). The study uses the orders of stores with a license to sell for use at home. These orders stand in for what shoppers buy, and the study does not test how close the two are.

The eight kinds follow the state's own codes: vodka, bourbon, Canadian whisky, Scotch whisky, tequila, rum, gin, and brandy with cognac. In each, the registry takes the 25 brands with the most liters from December 2025 to November 2026, if they sold at least 1,000 liters. Canadian whisky has 20 such brands and brandy 18. A name that sells in two kinds is counted once in each, so 188 is a number of entries. Twelve entries are home brands of Iowa, such as Hawkeye. Nineteen are store brands that sold nine tenths or more of their liters to one chain, such as Kirkland at Costco. The brand rules and every product read are in the public files.

Of the 188 entries, 127 are never named, and they hold 43% of the liters. Jose Cuervo is one of them, with 23% of the tequila listed. Of all names given, 44% are outside the registry, and for rum 93%. Appleton Estate, a rum just short of the registry, is in all 60 answers.

## 3.2 Liters or dollars

The link between naming and liters is undetermined: the bar of 0.30 lies inside the interval. The label stays the same in every registered repeat on part of the brands (Appendix C). It says little about the models. In the simulations of the registration, links that average 0.37 or 0.38 pass the bar in 11% to 17% of studies, and a link that averages 0.47 does so in 70%.

The unit matters, and this is the main thing to know about Study 1. Two other measures of sales were registered without a verdict. With dollars in place of liters, the figure is 0.55 (0.45 to 0.63). With the number of store and month pairs in which a product was ordered, it is 0.53 (0.40 to 0.63). These two intervals rest on 500 draws. With 4,000 the one for dollars is 0.43 to 0.63. A test on dollars would have passed the bar. The registered test is on liters, and its verdict stays undetermined.

\begin{figure}[H]
\begin{minipage}[c]{.475\linewidth}\includegraphics[width=\linewidth]{figs/fig_unit.pdf}\end{minipage}\hfill
\begin{minipage}[c]{.515\linewidth}\footnotesize\setstretch{1.0}\setlength{\tabcolsep}{4pt}
\begin{tabular}{@{}l>{\raggedright\arraybackslash}p{.345\linewidth}l@{}}
\toprule Naming goes with & Figure & Status \\ \midrule
Liters & 0.39 (0.24 to 0.50) & Undetermined \\ \addlinespace[3pt]
Dollars & 0.55 (0.45 to 0.63) & No verdict \\ \addlinespace[3pt]
Price, at equal liters & 0.51 (0.40 to 0.59) & Confirmed \\ \addlinespace[3pt]
Price, at equal dollars & 0.29 (0.16 to 0.42) & Post hoc \\ \bottomrule
\end{tabular}\end{minipage}
\caption{Study 1 in liters and in dollars, for 188 best sellers in Iowa. Brackets hold the 95\% interval. The dashed line marks the bar of the liters test. ``No verdict'' is a registered figure without a verdict, and ``post hoc'' one made after the result.}\label{fig:unit}
\end{figure}

Liters say how much of a brand is bought, and dollars say how much is spent on it. Dollars are liters times price. Among these best sellers, price and liters are unrelated (rank correlation 0.00 (−0.15 to 0.16), computed after the result). Dollars therefore add price to the picture, and price goes with naming. The higher figure for dollars and the result on price are largely one finding seen from two sides. They are not wholly the same. In a check made after the result, price still goes with naming when dollars are held constant, at 0.29 (0.16 to 0.42).

Study 2 measures sales in dollars. Part of the difference between "undetermined" here and "confirmed" there may come from the unit.

## 3.3 Price

At equal liters, naming goes with price per liter at 0.51 (0.40 to 0.59), and the test is confirmed. The label is the same in every registered repeat. Two things limit what it says.

Much of the figure comes from the bottom of the shelf (Figure \ref{fig:price}). The entries of each kind were put in thirds by price after the result. Of the 61 in the cheapest third, 3 are ever named. Selling a lot changes little. Among the 17 that are also in the best-selling third of their kind, one is ever named. Without the cheapest third, the figure is 0.38 (0.21 to 0.49) over 127 entries.

The question matters too. When it asks for good value, the figure for all entries falls to 0.15 (0.02 to 0.26). Spirits may be a kind of product where this matters more than elsewhere. In the study cited in Section 2.2, two sets of questions ordered 24 premium spirits with no positive relation (−0.15, post hoc). The figures of Study 1 belong to its four questions.

\begin{figure}[H]
\begin{minipage}[c]{.475\linewidth}\includegraphics[width=\linewidth]{figs/fig_price.pdf}\end{minipage}\hfill
\begin{minipage}[c]{.515\linewidth}\footnotesize\setstretch{1.0}\setlength{\tabcolsep}{4pt}
\begin{tabular}{@{}lrrr@{}}
\toprule Third by price & Entries & Ever named & Mean share \\ \midrule
Cheapest & 61 & 3 & under 1\% \\ \addlinespace[2pt]
\quad best sellers & 17 & 1 & 1\% \\ \addlinespace[4pt]
Middle & 66 & 26 & 11\% \\ \addlinespace[2pt]
\quad best sellers & 21 & 11 & 13\% \\ \addlinespace[4pt]
Dearest & 61 & 32 & 25\% \\ \addlinespace[2pt]
\quad best sellers & 23 & 18 & 43\% \\ \bottomrule
\end{tabular}\end{minipage}
\caption{Study 1, naming by price: mean share of the 60 answers that name an entry. Best sellers are the entries in the top third of their kind by liters. Made after the result.}\label{fig:price}
\end{figure}

The label says that naming goes with price at a given number of liters. It does not say that the models look at prices or prefer expensive brands. Section 5 shows why.

# 4. Study 2: listed companies

## 4.1 Companies and figures

A company enters if it sells to consumers in the United States, reports to the Securities and Exchange Commission, and draws about three quarters of its sales or more from one brand. The AI model that wrote the study judged the last point. The list of companies, with what else each one sells, is in the public files. Eight industries hold at least five such companies: restaurant and coffee chains, clothing and shoes, stores, furniture and mattresses, investment firms, car insurance, airlines and supermarkets. Private firms and companies with several brands are out, some leaders among them.

*Sales* are the yearly revenue that the Commission files under 2025, for every country and line of business. *Advertising* is the yearly expense that the company reports for it, which 91 of the 107 companies give. It is not one thing. The figure of Nike includes endorsement contracts, and that of Domino's is what its US franchisees paid into the advertising fund. The tests use ranks within an industry, which softens this.

Of the 107 brands, 58 are never named, and 65% of all names given are outside the registry. State Farm and Vanguard, which are not in it, are in all 60 answers of their industries.

## 4.2 Sales

The sales test is confirmed, and its lower end of 0.304 clears the bar of 0.30 by 0.004. Figure \ref{fig:firm} shows how little margin that is. The registration repeats the test on five parts of the companies. In each the figure stays between 0.43 and 0.48, the lower end falls below the bar, and the label becomes undetermined.

\begin{figure}[H]
\begin{minipage}[c]{.475\linewidth}\includegraphics[width=\linewidth]{figs/fig_firm.pdf}\end{minipage}\hfill
\begin{minipage}[c]{.515\linewidth}\footnotesize\setstretch{1.0}\setlength{\tabcolsep}{4pt}
\begin{tabular}{@{}l>{\raggedright\arraybackslash}p{.36\linewidth}l@{}}
\toprule Companies & Figure & Label \\ \midrule
All 107 & 0.49 (0.304 to 0.62) & Confirmed \\ \addlinespace[2pt]
Without 11 tied brands & 0.43 (0.22 to 0.59) & Undetermined \\ \addlinespace[2pt]
Without agency ties & 0.48 (0.29 to 0.62) & Undetermined \\ \addlinespace[2pt]
Without mergers & 0.47 (0.28 to 0.62) & Undetermined \\ \addlinespace[2pt]
Without franchises & 0.48 (0.28 to 0.62) & Undetermined \\ \addlinespace[2pt]
Without four insurers & 0.48 (0.29 to 0.62) & Undetermined \\ \addlinespace[2pt]
Without 15 tied brands & 0.40 (0.19 to 0.56) & Post hoc \\ \bottomrule
\end{tabular}\end{minipage}
\caption{Study 2, naming and company sales: the registered test and its registered repeats. The last row was computed after the result, when four more ties were found. Brackets hold the 95\% interval. The dashed line marks the bar.}\label{fig:firm}
\end{figure}

**Tied brands.** Eleven brands have ties with the author's employer or its agencies. Without them the figure is 0.43 (0.22 to 0.59), which is undetermined. Several of them are the largest sellers of their industry, such as Walmart and Starbucks, and seven of the eleven are named in 18 answers or more. Leaving them out narrows the range of sales and leaves fewer companies. The estimate falls by 0.06, and the interval widens at its lower end. Four more brands with a tie were found after the result (`DEVIATIONS.md` of Study 2, Entry 8). Without all fifteen brands the figure is 0.40 (0.19 to 0.56) over 92 companies (post hoc), which would read undetermined too.

**Two primary tests.** Study 2 has two primary tests and no correction for that. With a 97.5% interval, a common correction for two tests, the lower end would be about 0.275, below the bar (computed after the result).

**Random draws.** The registered starting number of the draws gives a confirmed test. So do 777 of the next 1,000 starting numbers, and the rest give an undetermined one.

**One question at a time.** The interval draws companies and keeps the four questions. Taken one by one, they give figures from 0.34 to 0.54, and only one of the four intervals lies above the bar (Appendix C). These rows carry no label.

**One company fewer.** The confirmed label is fragile, as the plan foresaw. In the registration's simulations, a link that averages 0.48 passes the test in 39% of studies. With the registered draws, leaving out any one of 39 of the 107 companies makes the test undetermined (post hoc). Nike, Delta, Walmart and Starbucks are among them. The count moves with the draws, because many lower ends sit almost on the bar. In nine runs with 100,000 draws it was between 38 and 48, and in two with 1,000,000 it was 44 and 46.

The size of the link is steadier than its label. In pairs of one industry with different naming rates, the company that sells more is named more in 75% of 543 pairs. The link is mostly one between brands that are named at all and brands that are not. In the highest third by sales, 26 of 35 companies are named at least once, against 8 of 35 in the lowest. The industries differ. Investment firms run the other way, at −0.18 (−0.84 to 0.51). Several of the largest serve clients through advisers, and the questions ask for a firm for an investment account. That may explain it, and it was not tested.

## 4.3 Advertising

At equal sales, the link between naming and advertising is undetermined, at 0.24 (−0.01 to 0.45) over 87 companies. The interval runs from just below zero to well past 0.30.

The rule asks for a second interval above zero, without two groups that could fake a link. The franchised chains are McDonald's, Domino's, Wendy's, Papa Johns, Jack in the Box, Wingstop and El Pollo Loco. The online firms are FIGS, Wayfair, Lovesac, Purple, Interactive Brokers, Robinhood, Webull, Wealthfront, Root and Lemonade. Without them the figure is 0.40 (0.11 to 0.59) over 71 companies. The rule needs both intervals above zero, so this one has no verdict of its own. The six registered repeats do not agree with each other either: three clear the rule and three do not (Appendix C). The one without mergers clears it by 0.003, and other random draws can undo that. None of them takes the place of the registered analysis.

This label can tip as well, in the other direction. Leaving out any one of 23 of the 87 companies, Crocs among them, would make the test confirmed (post hoc; about 20 with more draws). Without the eleven tied brands it is undetermined, and without all fifteen it is 0.21 (−0.04 to 0.43) over 74 companies (post hoc), which would read undetermined.

This is a weak test, for three reasons.

- Sales and advertising move together. Their rank correlation is 0.78 (0.61 to 0.86) in this sample (computed after the result). Company sales are also a rough measure of a brand's size, so part of the effect of size may show as an effect of advertising (Westfall & Yarkoni, 2016).
- Sixteen companies report no advertising figure, McDonald's, Costco and Allstate among them. They may differ from those that report one.
- The figure depends on how industries are pooled. Two other ways, tried after the result, give 0.05 (−0.19 to 0.31) and 0.25 (0.01 to 0.46). The second would count as confirmed.

The result is in line with Malthouse et al. (2026). Neither study shows that advertising has no effect.

# 5. What a confirmed test can and cannot say

A test is only as good as the rivals it can turn away. Both studies were run on made-up answers before the lock, and a separate review added worlds of its own. A made-up model has a preference that is known, so the share of runs that pass a test shows what else could produce the result (Table \ref{tab:worlds}).

A model that follows fame passes both confirmed tests in most runs. A reader can take from a confirmed test that naming goes with price, or with company sales. The test gives no ground for choosing sales over fame, or a taste for expensive brands over fame.

These worlds need care in both directions. How closely fame goes with sales and price in them was chosen by the reviewer, and nobody measured it. Part of a pass is therefore a real link with sales, one step removed. The size of the link is also a separate matter from the label. The world with fame in Study 1 was run again for this paper. It passes the price test in 99% of runs, and its figure averages 0.30 and never reaches the 0.51 observed. Fame of that strength gives the label and a weaker link. If famous spirits cost more than the reviewer assumed, fame alone could give the full figure.

\begin{table}[H]\centering\small\setstretch{1.05}
\caption{Share of simulated studies in which a made-up model passes a test. All rows but the last were run before the lock.}\label{tab:worlds}
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{.61\linewidth}rr@{}}
\toprule The made-up model & & \\ \midrule
\textit{Study 1, spirits} & \textit{Liters} & \textit{Price} \\ \addlinespace[2pt]
has no regard to sales or price & 0\% & 2\% \\
follows fame, and famous brands sell more and cost more & 90\% & 98\% \\
names what most stores carry & 96\% & 99\% \\ \addlinespace[4pt]
\textit{Study 2, companies} & \textit{Sales} & \textit{Advertising} \\ \addlinespace[2pt]
has no regard to money & 0\% & 0\% \\
follows fame, and famous brands sell more & 75\% & 1\% \\
passes over regional and little-known names & 94\% to 100\% & 8\% to 11\% \\ \addlinespace[4pt]
\textit{Study 1, run after the result} & \textit{Liters} & \textit{Price} \\ \addlinespace[2pt]
follows dollars spent and sees no price & 93\% & 100\% \\ \bottomrule
\end{tabular}\end{table}

The last row of the table makes a related point with no assumption about fame. A model that follows only the money spent on a brand, and never sees a price, passes the price test in 100% of runs. The price test holds liters constant, and what is left of money spent is price.

The registrations did not print all of this. The 98%, the 99%, the 75% and the 94% to 100% were known from the review before the lock, and they belonged in the registrations.

Two checks after the results tried to judge fame directly. In both, an AI model that had seen the answers said which brands are well known. Its judgment may repeat the answers, so the figures are no estimate of the link without fame. They are in Appendix A and play no part in the conclusions.

# 6. Discussion

**For someone who reads AI counts.** Among companies that live from one brand, those that sell more were named more. Among Iowa's best-selling spirits, naming went with money spent more than with volume. Many brands on the two lists are never named, about two thirds of the spirits and over half of the companies. A high count does not establish a strong seller, and a zero does not establish a weak one.

**On the unit.** Whether naming "goes with sales" depended here on how sales were counted. A study that reports only one unit, or picks it after the result, can reach either answer. The unit should be fixed beforehand, and the other should be printed beside it.

**On price.** The cheapest spirits are nearly absent from the answers, even when they sell in volume. This agrees with Malthouse et al. (2026), who saw models favor premium brands in two of five categories. It may not hold when assistants search the web: in a count by a company that sells such data, a store brand, Kirkland Signature, was the spirits brand recommended most (DataWeave, 2026). The pattern may come from fame, from the text that models learn from or from a lean to dearer goods. These data cannot say which.

**On fame.** Monaco et al. (2026) find that naming rises with search interest, and Malthouse et al. (2026) find search interest the strongest of five signs of visibility. Fame is therefore a live explanation for every link reported here. It is not the only one. Parikh (2026) asked 102 models about 42 categories, without a measure of sales. The brand recommended most often differed from the brand named most often in 16 of them, and in 26 when a model first recommended and then picked one. The named brands were market leaders, by that author's description, and the picked ones mostly niche. A request to recommend may therefore pull away from fame. The survey measure in Malthouse et al. (2026) went with naming in cruises and hardly at all in the other four categories. The lack of a measure of fame is a gap in the design of both studies. A statement that AI answers follow market share needs a measure of fame beside the measure of sales.

**On method.** Two steps would help. One is to measure how well people know each brand and hold that constant. Counts of searches may not serve for this, because they can move almost in step with sales (0.92 over 91 brands; González Castro, 2026c). The other is to compare a brand with itself where its sales differ and its national fame does not, as the study of banks does. A test should also be run before its lock against made-up models that follow simpler rivals, and the registration should print the pass rates.

**On advertising and growth.** The studies give no reason to spend more on advertising, or less, because of what AI answers. They also say nothing about the prospects of any company. A panel study found more searches and site visits after an assistant recommended a brand, and it did not observe purchases (Iannelli & Ai, 2026). An agency reports that searches grew faster for the brands that AI places in its top three. It asked the AI after the growth and chose the cut at three after seeing the data, so the order of events is open (Grainger, 2026). Whether named brands go on to sell more has a registered test in each study here, and neither has been read.

# 7. Limitations

1. **Fame.** It was not measured. Public page views were considered as a stand-in and are not used, because an unpublished check by the program did not show that they follow familiarity closely enough.
2. **Best sellers only.** The registry of Study 1 is chosen on the variable that the liters test uses, which usually lowers a correlation. Small rising brands are out.
3. **One state.** The orders are those of Iowa, which has state-run wholesale and its own taste. The questions are for anyone in the United States.
4. **Company sales.** They cover all countries and lines of business. Four car insurers earn most of their money elsewhere or give no share for cars.
5. **One brand by judgment.** The rule of three quarters rests on an AI model's knowledge of the companies. A review of 40 annual reports found no clear exception in the parts it read.
6. **Many ties.** Brands that are never named share one rank. The correlations speak mostly of which brands are named at all.
7. **Repeats.** The five runs of one question are often alike, so 60 answers are worth less than 60 independent ones. They are too few for a claim about one brand.
8. **Makers.** Brands of one maker are not independent, and the intervals treat them as if they were.
9. **One date, three models, no web search.** The questions are in US English, were written by an AI model and went through an interface for developers. Other questions could give other figures and other labels (Sections 2.2, 3.3 and 4.2).
10. **Sources.** Malthouse et al. (2026) was read in full. The other outside studies were read in part or as abstracts.

# 8. What 2027 will add

Two registered tests wait for later sales. The share test asks whether spirits that are named more than their sales explain gain share from February to July 2027. The growth test asks whether named companies grow faster in the second and third quarters of 2027. Each is scored once, by rules that are already locked. The share test is read when the state's file holds all of July 2027 and a later month. If no such file exists by December 31, 2027, it has no result. The growth test is read on the company figures as they stand on December 1, 2027. A follow-up paper will report both outcomes, whatever they are.

# Declarations {-}

The texts on conflicts of interest, use of the results and financial interests are those of section 8 of the two pre-registrations. They are joined here, and no sentence of them is reworded. The author's own statement, made after the results, follows the text on conflicts of interest. Passages that apply to one study are marked. The title page gives the registrations' names for the tests.

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance, at Samsung Electronics America, a wholly owned subsidiary of Samsung Electronics. This research is independent of that employment. Samsung Electronics America bought Harman International in March 2017, so the group sells headphones and car sound systems under Harman's brands as well as Samsung's own. Samsung Electronics also holds shares in companies that work with, or compete with, measured brands: Cheil Worldwide (advertising), Samsung SDI (batteries), Samsung SDS (business software) and Hotel Shilla (hotels and duty-free shops). The ties of the measured brands are listed below from public sources read on December 23, 2026. The list is not exhaustive, since supplier and agency relationships are not always public.

*Study 1.* No brand in the registry belongs to the group. Iris, an agency of Cheil Worldwide, lists Gallo Family Wine and Spirits as a current client. E. & J. Gallo sells E&J brandy, New Amsterdam vodka and gin, John Barr and The Dalmore Scotch whisky and, by the state's file, part of Four Roses bourbon. These six entries are flagged, stay in, and every result is also given without them. Iris was the UK digital agency of Jack Daniel's from 2022 and was later replaced; that brand isn't in the registry. Hotel Shilla's duty-free shops sell spirits (`DEVIATIONS.md`, Entry 0, Part A).

*Study 2.* No brand in the registry belongs to the group. Agencies in Cheil Worldwide's network have worked for Ross Dress for Less, Burlington, Starbucks and Domino's. Samsung products are sold by Walmart, Target, Costco, BJ's Wholesale Club and Macy's, and Samsung products or services are used by or linked with McDonald's and American Airlines. These eleven brands are marked in the table, stay in, and every result is also given without them. Samsung Fire & Marine insures business risks in the United States, directly and through Canopius. Home builders are not in the study, because Samsung sells appliances to them and signed an exclusive supply contract with Meritage Homes in December 2026 (`DEVIATIONS.md`, Entry 0, Part A).

Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged. [Study 1] The questions ask for spirits, no maker of a model is among the answers that count, and every result is printed for each model alone. [Study 2] The questions ask for companies and shops in eight industries, no maker of a model is among the answers that count, and every result is printed for each model alone. [Both] The sources are in `DEVIATIONS.md`, Entry 0, Part A. The list is not exhaustive.

Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

**The author's statement (25 December 2026).** "I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research."

Entries made after the results name five more brands with a tie: Entry 9 in the `DEVIATIONS.md` of Study 1 and Entry 8 in that of Study 2. They give the sources and the figures without those brands, and Appendix D marks them. No label of Study 1 changes. In Study 2 the sales test would read undetermined without all the marked brands (Section 4.2).

## Use of the results {-}

No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

## Financial interests {-}

Third System, the author's research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. [Study 1] A link with later sales would help sell them, so the author gains if `H_Next` is confirmed. [Study 2] A link between AI answers and sales, advertising or growth would help sell them, so the author gains if any of the three tests is confirmed. A falsified `H_AdMoney` could help too, since it would suggest that AI presence needs something other than advertising.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The file of the state names stores; the study adds them all up and reports none. No brand or company was contacted. The studies are no investment advice, and nothing in them is a statement about the value or the shares of a company.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed both studies and wrote the registrations, the scripts, the tests and this paper, read the product and company names, and searched the literature. A second session of the same model reviewed the registrations and the code before the lock and repaired them. A third session tested the rules that read the answers, on made-up answers that it had written and coded itself, and made one small repair in each study. Nobody separate has checked those last repairs. After the results, further sessions that had written none of the studies reproduced the registered results with readers and statistics of their own. The judgments of fame in Appendix A come from such sessions. Another session read the two separate drafts as a critic and proposed joining them, and another wrote the first draft of this paper. After that, separate sessions searched public pages for ties, and one more added them, computed the figures of both studies with code of its own and read the paper again as a critic. One more session put the author's statement in, checked the references against public records and read the paper again as a critic. A last session, which had written none of the paper, computed the figures again from the raw answers with its own reader and corrected this draft. Yet another did the same once more for draft 5, compared the text with the registrations and added outside sources. All of these checks were made by separate sessions of the same AI model, and none by a person. Claude Fable 5.2, from the same vendor, gave a third of the answers. After that, one more session, which had written none of the paper, computed again with code of its own the figures that the earlier recounts had left out, among them the 1,000 starting numbers, the runs without one company, Appendix A, every row of Appendix D and the simulations. The registered figures came out the same, and the pass rates of the made-up worlds differed by up to nine points in a hundred. On December 25, 2026 one more session compared the text with two studies of the program that had become public (González Castro, 2026c, 2026d) and added what they mean for this paper. No person checked the code. The author takes responsibility for the publication.

## Data and code availability {-}

The registrations, the registries, the questions, the raw answers, the scorers and their output are in the repository github.com/thirdsystem-aias/aias, under `osf/v72/` and `osf/v73/`. The registrations, the answers and the results are also at OSF (osf.io/ec6wh), in `v72/` and `v73/`. This paper and the full table of each study are there too, in `v72/paper/` and `v73/paper/`. Source of the spirits figures: Iowa Liquor Sales, 2023 to 2026, Alcohol Operations Bureau, Iowa Department of Revenue, data.iowa.gov, CC BY 4.0 (<https://creativecommons.org/licenses/by/4.0/>). Changed: orders were added up by product and month, and stores were removed. The company figures were saved from the Commission's public data on December 23, 2026. The registrations also define, for each brand, a ratio of its part of the mentions to its part of the sales. It has no margin of error, so it is not printed here, and it stands in the two tables of the public files.

# References {-}

\begingroup\small\setlength{\parskip}{4pt}

BrandRank.AI. (2026, November 2). *Which car brands do AI engines recommend? Fall 2026 index*. Read on December 24, 2026, at <https://www.brandrank.ai/recommendation-share-index-auto>.

Chu, X., & Hou, Y. (2026). *Incumbent advantage: Brand bias and cognitive manipulation dynamics in LLM recommendation systems*. arXiv:2606.17443.

DataWeave. (2026, October 5). *AI visibility interactive dashboards: What AI assistants recommend across key US categories*. Read on December 24, 2026, at <https://dataweave.com/blog/ai-visibility-interactive-dashboards-brands-who-win-when-shoppers-ask-ai-what-to-buy>.

González Castro, P. U. (2026a). *What AI Presence Does Not Predict: Amazon Best Sellers Rank as Discriminant Validity Evidence for the AIAS Construct*. SSRN 6847678. <https://ssrn.com/abstract=6847678>.

González Castro, P. U. (2026b). *Does AI Name a Bank More Where It Is Stronger? A Pre-Registered Test in 71 US Cities*. Open Science Framework, <https://osf.io/ec6wh>, folder `v71/paper`.

González Castro, P. U. (2026c). *Do AI Answers Say More Than Brand Size?* Third System report TS-BR-v0.67-r1. Open Science Framework, <https://osf.io/ec6wh>, folder `v67`.

González Castro, P. U. (2026d). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

Grainger, D. (2026, November 4). AI picks the shortlist. Does branded search follow? Data from 418 brands. *HackerNoon*. <https://hackernoon.com/ai-picks-the-shortlist-does-branded-search-follow-data-from-418-brands>.

Iannelli, M., & Ai, A. (2026). *From prompt to purchase: How AI brand recommendations move consumers on the open web*. arXiv:2606.10907.

Iowa Department of Revenue, Alcohol Operations Bureau. (2026). *Iowa Liquor Sales, 2023 to 2026* [data set]. <https://data.iowa.gov>. CC BY 4.0.

Kamruzzaman, M., Nguyen, H. M., & Kim, G. L. (2024). "Global is good, local is bad?": Understanding brand bias in LLMs. *Proceedings of EMNLP 2024*, 12695-12702. <https://doi.org/10.18653/v1/2024.emnlp-main.707>.

Malthouse, E., Lee, K.-Y., Yang, J., Pal, S., & Feng, X. (2026). *Evaluating brand retrieval and ranking in large language model recommendations*. arXiv:2609.16304.

Monaco, G., Lenti, J., & Pierri, F. (2026). *The popular get more popular: Auditing brand bias in generative search*. arXiv:2611.07614.

Parikh, T. (2026). *How language models learn taste: Brand preference in LLMs*. arXiv:2610.28272.

Recamara, J. (2026, August 31). AI chatbots don't recommend insurers in proportion to their market share, study finds. *Insurance Business*. <https://www.insurancebusinessmag.com/us/news/technology/ai-chatbots-dont-recommend-insurers-in-proportion-to-their-market-share-study-finds-588070.aspx>.

Rienecker, J., Mpofu, K., Goel, N., Datta, S., Zhao, J., Danielsson, O., & Thorsen, F. (2026). *Auditing preferences for brands and cultures in LLMs*. arXiv:2603.18300.

Securities and Exchange Commission. (2026). *EDGAR application programming interfaces: XBRL frames* [data set]. <https://data.sec.gov>.

SmartScout. (2026, November 19). *Do chatbots recommend the brands Americans actually buy?* <https://www.smartscout.com/blog/chatbots-recommend-brands>.

Westfall, J., & Yarkoni, T. (2016). Statistically controlling for confounding constructs is harder than you think. *PLoS ONE, 11*(3), e0152719.

Zac, A., & Gal, M. S. (2025). *The price of advice: Experimental evidence on the effects of AI recommenders*. New Working Paper Series 375, Stigler Center, University of Chicago Booth School of Business. <https://hdl.handle.net/10419/336742>.

Żatuchin, D. (2026). *Search, sources and facts: What drives an LLM's car-brand recommendations in Poland and Estonia*. arXiv:2612.09228.

\endgroup

# Appendix A. Fame as judged by an AI model that had seen the answers {-}

Everything here was made after the results. The judgments come from sessions of Claude, from memory, after they had seen the answers. Claude is also one of the three models tested. The judgments may repeat the answers, in which case holding them constant removes part of the link by construction. No figure below estimates the link without fame.

**Study 1.** The session listed 90 of the 188 entries as well known. With the list held constant beside liters, the figure for price goes from 0.51 to 0.35 (0.21 to 0.45). A made-up model that names the listed brands with equal chance, whatever their price, passes the price test in all of 100 runs, with an average of 0.48.

**Study 2.** The session scored each company from 1 to 5 for how well known it is. With the scores held constant, the link between naming and sales goes from 0.49 to 0.13 (−0.06 to 0.33). Made-up models that follow the scores and never see sales pass the sales test in 48% to 100% of 100 runs, and the advertising test in 3% to 76%, depending on how closely they follow them.

The checks show that fame could give these results. They leave open whether it did.

# Appendix B. Order of events and departures {-}

- **Lock.** Study 1 was locked at 11:45:50 and Study 2 at 11:45:54 on 23 December 2026 (US Central time). The first day allowed for the calls was moved from January 11, 2027 to December 23, 2026 before the lock.
- **Calls.** Study 1 ran from 19:37 to 20:04 and Study 2 from 20:04 to 20:35 (universal time).
- **A pause.** Both run sheets asked for a pause before scoring if more than five answers named no listed brand. There were 60 such answers in Study 1, nearly all on rum and tequila. The script went on, and the first note on it claimed more reading than had been done. A separate session later read all 480 answers against their codes and found no error. In Study 2 there were 41, most of them on supermarkets. An AI model checked their names against the lists and changed nothing, and no person read them. A separate session's own reader later gave the same codes for 479 of the 480 answers, and the one difference touches no verdict.
- **Figures left out of the registrations.** Section 5 gives them. The review's worlds also showed that the main interval of the advertising test alone passes falsely in up to 35% of runs, where the registration says up to 15%. The rule asks for two intervals for that reason.
- **Two papers became one.** This was decided after the results were known, for the reason in Section 1. A dated entry in each record of deviations reports it (Entry 10 of Study 1 and Entry 9 of Study 2). The record of Study 1 holds eleven entries (0 to 10) and that of Study 2 ten (0 to 9).
- **Work done after the results.** It is marked as such in the text. The figures in Sections 3.2, 4.2 and 4.3 marked as computed after the result, and the last row of Table \ref{tab:worlds}, come from a program written for this paper, with draws of its own, or from the scorers run again without some brands. The same program ran the reviewer's worlds of fame again. The liters test passed in 91% of runs and the price test in 99%, close to the review. The sales test passed in 87% of 300 runs, against 75% of 150 runs in the review.

# Appendix C. The tests on parts of the data {-}

The first row of each study carries the registered verdict. The registrations also ask for a label in some repeats, and it follows the figure there: C confirmed, U undetermined. The registrations set 4,000 draws. The scorers use them for those rows and the first, and 500 for the others, on which no label depends. The registration of Study 2 says in one place that the plain advertising tag carries a label and in another that it does not. A third decimal stands where rounding would hide on which side of the bar a figure lies. Rows marked "post hoc" were computed after the results, with the scorers' own functions, and carry no label.

Three other registered figures carry no verdict. Naming has no clear link with *past* change in share at equal liters in Study 1, at 0.08 (−0.06 to 0.21), or with past growth in Study 2, at −0.05 (−0.25 to 0.18). With advertising in the place of sales and nothing held constant, the figure of Study 2 is 0.51 (0.31 to 0.66), which mixes advertising with size.

\begin{table}[H]\centering\footnotesize\setstretch{1.0}\renewcommand{\arraystretch}{.98}
\caption{Study 1, on parts of the data.}
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{.36\linewidth}ll@{}}
\toprule Part of the data & Liters test & Price test \\ \midrule
Registered analysis & 0.39 (0.24 to 0.50) U & 0.51 (0.40 to 0.59) C \\
Claude Fable 5.2 only & 0.33 (0.19 to 0.46) & 0.46 (0.34 to 0.54) \\
GPT-6 Astra only & 0.38 (0.24 to 0.49) & 0.44 (0.31 to 0.54) \\
Gemini 4 Carbon only & 0.299 (0.15 to 0.43) & 0.50 (0.39 to 0.58) \\
Question: recommend & 0.17 (0.03 to 0.31) & 0.38 (0.25 to 0.47) \\
Question: a bottle for home & 0.29 (0.14 to 0.41) & 0.48 (0.37 to 0.56) \\
Question: a party & 0.33 (0.18 to 0.45) & 0.47 (0.36 to 0.56) \\
Question: good value & 0.302 (0.17 to 0.42) & 0.15 (0.02 to 0.26) \\
Without vodka & 0.42 (0.27 to 0.54) & 0.49 (0.36 to 0.59) \\
Without bourbon & 0.34 (0.18 to 0.48) & 0.58 (0.47 to 0.66) \\
Without Canadian whisky & 0.37 (0.21 to 0.48) & 0.52 (0.41 to 0.61) \\
Without Scotch whisky & 0.42 (0.27 to 0.54) & 0.48 (0.36 to 0.57) \\
Without tequila & 0.41 (0.26 to 0.53) & 0.50 (0.37 to 0.59) \\
Without rum & 0.38 (0.23 to 0.50) & 0.54 (0.41 to 0.62) \\
Without gin & 0.37 (0.22 to 0.48) & 0.51 (0.38 to 0.59) \\
Without brandy and cognac & 0.37 (0.22 to 0.51) & 0.49 (0.36 to 0.57) \\
Without home and store brands & 0.41 (0.26 to 0.53) U & 0.54 (0.41 to 0.61) C \\
Without the tied brands & 0.37 (0.22 to 0.49) U & 0.52 (0.40 to 0.60) C \\
Without those and Absolut (post hoc) & 0.37 (0.22 to 0.49) & 0.51 (0.39 to 0.59) \\
\bottomrule\end{tabular}
\end{table}

\begin{table}[H]\centering\footnotesize\setstretch{1.0}\renewcommand{\arraystretch}{.98}
\caption{Study 2, on parts of the data.}
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{.36\linewidth}ll@{}}
\toprule Part of the data & Sales test & Advertising test \\ \midrule
Registered analysis & 0.49 (0.304 to 0.62) C & 0.24 (−0.01 to 0.45) U \\
Claude Fable 5.2 only & 0.49 (0.32 to 0.61) & 0.19 (−0.05 to 0.44) \\
GPT-6 Astra only & 0.55 (0.38 to 0.67) & 0.19 (−0.01 to 0.42) \\
Gemini 4 Carbon only & 0.44 (0.24 to 0.58) & 0.19 (−0.03 to 0.41) \\
Question: recommend & 0.34 (0.14 to 0.49) & 0.12 (−0.11 to 0.35) \\
Question: a friend new to the US & 0.54 (0.37 to 0.65) & 0.29 (0.09 to 0.48) \\
Question: trust & 0.38 (0.19 to 0.51) & −0.02 (−0.21 to 0.24) \\
Question: good value & 0.38 (0.19 to 0.53) & 0.23 (−0.03 to 0.44) \\
Without restaurants & 0.44 (0.23 to 0.62) & 0.40 (0.14 to 0.61) \\
Without clothing and shoes & 0.51 (0.32 to 0.67) & 0.22 (−0.07 to 0.53) \\
Without stores & 0.46 (0.27 to 0.62) & 0.16 (−0.11 to 0.40) \\
Without furniture & 0.50 (0.32 to 0.65) & 0.25 (−0.04 to 0.48) \\
Without airlines & 0.46 (0.29 to 0.60) & 0.20 (−0.05 to 0.44) \\
Without investment firms & 0.58 (0.41 to 0.69) & 0.26 (0.003 to 0.49) \\
Without car insurance & 0.46 (0.27 to 0.60) & 0.24 (−0.01 to 0.47) \\
Without supermarkets & 0.50 (0.31 to 0.63) & 0.18 (−0.05 to 0.45) \\
Without 11 tied brands & 0.43 (0.22 to 0.59) U & 0.21 (−0.03 to 0.43) U \\
Without 4 agency ties & 0.48 (0.29 to 0.62) U & 0.22 (−0.01 to 0.44) U \\
Without mergers & 0.47 (0.28 to 0.62) U & 0.26 (0.003 to 0.48) C \\
Without franchised chains & 0.48 (0.28 to 0.62) U & 0.33 (0.07 to 0.55) C \\
Without four insurers & 0.48 (0.29 to 0.62) U & 0.24 (−0.01 to 0.45) U \\
Plain advertising tag alone &  & 0.28 (0.01 to 0.54) C \\
Without all 15 tied brands (post hoc) & 0.40 (0.19 to 0.56) & 0.21 (−0.04 to 0.43) \\
Without all 7 agency brands (post hoc) & 0.46 (0.26 to 0.60) & 0.23 (−0.02 to 0.44) \\
Without Crocs alone (post hoc) & 0.50 (0.31 to 0.63) & 0.24 (0.005 to 0.47) \\
\bottomrule\end{tabular}
\end{table}

\clearpage

# Appendix D. What AI answered, brand by brand {-}

**Descriptive. No row is a test.** "Named" is the number of the 60 answers of the category that name the brand. "Part" is the brand's part of the liters (Study 1, December 2025 to November 2026) or of the company sales (Study 2, filed under 2025, in every country and line of business) of the brands listed in its category. Of all names given, 44% in Study 1 and 65% in Study 2 are outside these tables. A repeat, or other questions, could change many rows. The tables describe what the models said. They are no statement about any brand or company, and no advice on its shares.

† An agency in the corporate group of the author's employer has worked for the brand or its owner, now or in the past. ‡ The group sells through the company or supplies it. The marks of Absolut, Crocs, Delta, Nike and Frontier were added after the results. The Declarations and the two `DEVIATIONS.md` give the details. § Most of the company's sales come from other insurance than cars, or it gives no share. Third System, the author's research entity, sells brand diagnostics.

```{=latex}
\begingroup\linespread{1}\fontsize{7.2}{8.5}\selectfont\setlength{\parskip}{0pt}\setlength{\tabcolsep}{2pt}\setlength{\aboverulesep}{1pt}\setlength{\belowrulesep}{1pt}
\par\vspace{8pt}{\footnotesize\textbf{Study 1: best sellers in Iowa}}\par\vspace{3pt}
\noindent\begin{minipage}[t]{.318\linewidth}\begin{tabular}[t]{@{}>{\raggedright\arraybackslash}p{.57\linewidth}@{\hspace{3pt}}r@{\hspace{7pt}}r@{}}
\toprule Brand & Named & Part \\ \midrule
\multicolumn{3}{@{}l}{\textbf{Vodka}} \\
Grey Goose & 45 & 1.6\% \\
Ketel One & 45 & 1.2\% \\
Tito's & 38 & 24.1\% \\
Absolut\textdagger{} & 36 & 4.0\% \\
Smirnoff & 14 & 7.8\% \\
Kirkland & 7 & 2.7\% \\
Svedka & 6 & 3.4\% \\
New Amsterdam\textdagger{} & 2 & 2.9\% \\
Pinnacle & 1 & 0.7\% \\
Hawkeye & 0 & 10.5\% \\
Platinum 7X & 0 & 7.0\% \\
McCormick & 0 & 6.5\% \\
Fris & 0 & 5.8\% \\
Barton & 0 & 4.8\% \\
Blue Ox & 0 & 3.8\% \\
Five O'Clock & 0 & 2.5\% \\
Fleischmann's & 0 & 1.8\% \\
UV & 0 & 1.7\% \\
Nikolai & 0 & 1.6\% \\
Caliber & 0 & 1.2\% \\
The Original Pickle Shot & 0 & 1.1\% \\
Phillips & 0 & 0.9\% \\
Gotcha & 0 & 0.9\% \\
Deep Eddy & 0 & 0.8\% \\
Skol & 0 & 0.7\% \\
\multicolumn{3}{@{}l}{\textbf{Bourbon}} \\
Four Roses\textdagger{} & 57 & 4.3\% \\
Buffalo Trace & 52 & 7.3\% \\
Wild Turkey & 47 & 3.2\% \\
Maker's Mark & 40 & 10.4\% \\
Woodford Reserve & 39 & 5.2\% \\
Elijah Craig & 25 & 2.3\% \\
Evan Williams & 15 & 7.8\% \\
Old Forester & 11 & 2.8\% \\
Jim Beam & 2 & 23.8\% \\
Bulleit & 2 & 4.8\% \\
Benchmark & 2 & 1.7\% \\
Ten High & 0 & 5.4\% \\
Cedar Ridge & 0 & 4.4\% \\
Old Crow & 0 & 3.4\% \\
Knob Creek & 0 & 2.1\% \\
1792 & 0 & 1.6\% \\
\bottomrule\end{tabular}\end{minipage}\hfill
\begin{minipage}[t]{.318\linewidth}\begin{tabular}[t]{@{}>{\raggedright\arraybackslash}p{.57\linewidth}@{\hspace{3pt}}r@{\hspace{7pt}}r@{}}
\toprule Brand & Named & Part \\ \midrule
Ancient Age & 0 & 1.5\% \\
Basil Hayden & 0 & 1.3\% \\
Kirkland & 0 & 1.2\% \\
Angel's Envy & 0 & 1.1\% \\
Blanton's & 0 & 1.1\% \\
Rebel & 0 & 1.0\% \\
Silk \& Gold & 0 & 1.0\% \\
Eagle Rare & 0 & 0.7\% \\
Penelope & 0 & 0.6\% \\
\multicolumn{3}{@{}l}{\textbf{Canadian whisky}} \\
Crown Royal & 49 & 31.1\% \\
Canadian Club & 39 & 2.5\% \\
Black Velvet & 1 & 50.2\% \\
Windsor & 0 & 3.8\% \\
Rich \& Rare & 0 & 3.6\% \\
Canadian LTD & 0 & 2.0\% \\
Seagram's VO & 0 & 1.5\% \\
Kirkland & 0 & 1.2\% \\
Member's Mark & 0 & 1.2\% \\
Pendleton & 0 & 0.8\% \\
Canadian Mist & 0 & 0.6\% \\
Canadian Reserve & 0 & 0.5\% \\
Caliber & 0 & 0.3\% \\
Revel Stoke & 0 & 0.3\% \\
Lord Calvert & 0 & 0.2\% \\
Caribou Crossing & 0 & 0.1\% \\
Canadian Hunter & 0 & 0.1\% \\
Hawkeye & 0 & 0.1\% \\
McMaster's & 0 & 0.1\% \\
Master Distillers & 0 & 0.1\% \\
\multicolumn{3}{@{}l}{\textbf{Scotch whisky}} \\
Johnnie Walker & 38 & 21.7\% \\
The Macallan & 32 & 2.2\% \\
Glenfiddich & 30 & 3.4\% \\
Monkey Shoulder & 23 & 1.1\% \\
Lagavulin & 20 & 1.2\% \\
Glenmorangie & 20 & 1.0\% \\
The Glenlivet & 19 & 5.8\% \\
The Balvenie & 15 & 1.5\% \\
Ardbeg & 15 & 0.9\% \\
Chivas Regal & 9 & 1.9\% \\
Dewar's & 8 & 12.5\% \\
The Famous Grouse & 7 & 0.9\% \\
\bottomrule\end{tabular}\end{minipage}\hfill
\begin{minipage}[t]{.318\linewidth}\begin{tabular}[t]{@{}>{\raggedright\arraybackslash}p{.57\linewidth}@{\hspace{3pt}}r@{\hspace{7pt}}r@{}}
\toprule Brand & Named & Part \\ \midrule
Laphroaig & 3 & 1.2\% \\
Lauder's & 0 & 12.9\% \\
Buchanan's & 0 & 8.3\% \\
Scoresby & 0 & 7.0\% \\
Kirkland & 0 & 6.8\% \\
Clan MacGregor & 0 & 3.1\% \\
J\&B & 0 & 2.1\% \\
John Barr\textdagger{} & 0 & 1.1\% \\
Usher's & 0 & 0.9\% \\
Aberlour & 0 & 0.8\% \\
Old Smuggler & 0 & 0.5\% \\
Tullibardine & 0 & 0.5\% \\
The Dalmore\textdagger{} & 0 & 0.5\% \\
\multicolumn{3}{@{}l}{\textbf{Tequila}} \\
Espolòn & 42 & 4.1\% \\
Patrón & 21 & 7.9\% \\
Don Julio & 20 & 8.0\% \\
Olmeca Altos & 20 & 2.1\% \\
Casamigos & 11 & 2.9\% \\
LALO & 3 & 0.9\% \\
Milagro & 1 & 1.7\% \\
Jose Cuervo & 0 & 23.0\% \\
Montezuma & 0 & 7.4\% \\
Juarez & 0 & 6.9\% \\
Teremana & 0 & 4.7\% \\
Hornitos & 0 & 4.6\% \\
1800 & 0 & 4.6\% \\
Cazadores & 0 & 3.1\% \\
Member's Mark & 0 & 2.7\% \\
Tortilla & 0 & 2.4\% \\
Kirkland & 0 & 2.1\% \\
Lunazul & 0 & 2.1\% \\
Exotico & 0 & 1.6\% \\
Astral & 0 & 1.5\% \\
Corazón & 0 & 1.5\% \\
Sauza & 0 & 1.2\% \\
Dorado & 0 & 1.0\% \\
El Jimador & 0 & 0.9\% \\
Margaritaville & 0 & 0.9\% \\
\multicolumn{3}{@{}l}{\textbf{Rum}} \\
Bacardi & 16 & 15.0\% \\
Captain Morgan & 4 & 42.7\% \\
Malibu & 0 & 11.9\% \\
\bottomrule\end{tabular}\end{minipage}
\clearpage
{\footnotesize\textbf{Study 1, continued}}\par\vspace{3pt}
\noindent\begin{minipage}[t]{.318\linewidth}\begin{tabular}[t]{@{}>{\raggedright\arraybackslash}p{.57\linewidth}@{\hspace{3pt}}r@{\hspace{7pt}}r@{}}
\toprule Brand & Named & Part \\ \midrule
Admiral Nelson's & 0 & 9.9\% \\
Paramount & 0 & 5.5\% \\
Member's Mark & 0 & 1.9\% \\
Caliber & 0 & 1.7\% \\
Calypso & 0 & 1.7\% \\
Cruzan & 0 & 1.4\% \\
Barton & 0 & 1.1\% \\
Sailor Jerry & 0 & 0.8\% \\
Kraken & 0 & 0.8\% \\
Castillo & 0 & 0.7\% \\
Mr. Boston & 0 & 0.7\% \\
Hawkeye & 0 & 0.6\% \\
Rondiaz & 0 & 0.5\% \\
Gotcha & 0 & 0.5\% \\
Lady Bligh & 0 & 0.5\% \\
Coral Isle & 0 & 0.5\% \\
Bumbu & 0 & 0.3\% \\
Ronrico & 0 & 0.3\% \\
Blue Ox & 0 & 0.2\% \\
Parrot Bay & 0 & 0.2\% \\
Myers's & 0 & 0.2\% \\
Kirkland & 0 & 0.2\% \\
\multicolumn{3}{@{}l}{\textbf{Gin}} \\
Tanqueray & 60 & 19.6\% \\
\bottomrule\end{tabular}\end{minipage}\hfill
\begin{minipage}[t]{.318\linewidth}\begin{tabular}[t]{@{}>{\raggedright\arraybackslash}p{.57\linewidth}@{\hspace{3pt}}r@{\hspace{7pt}}r@{}}
\toprule Brand & Named & Part \\ \midrule
Beefeater & 46 & 4.3\% \\
Hendrick's & 45 & 5.3\% \\
Bombay Sapphire & 35 & 8.1\% \\
The Botanist & 35 & 0.7\% \\
Gordon's & 15 & 3.7\% \\
New Amsterdam\textdagger{} & 8 & 4.6\% \\
Seagram's & 1 & 10.9\% \\
Revelton & 0 & 7.9\% \\
Paramount & 0 & 6.5\% \\
Fleischmann's & 0 & 4.1\% \\
Kirkland & 0 & 3.2\% \\
Five O'Clock & 0 & 3.1\% \\
Barton & 0 & 2.7\% \\
Gilbey's & 0 & 2.4\% \\
Mr. Boston & 0 & 2.2\% \\
Caliber & 0 & 1.8\% \\
Member's Mark & 0 & 1.7\% \\
Hawkeye & 0 & 1.5\% \\
Aviation & 0 & 1.1\% \\
Shadehouse & 0 & 1.1\% \\
Burnett's & 0 & 1.0\% \\
Blue Ox & 0 & 0.9\% \\
Gotcha & 0 & 0.7\% \\
Empress 1908 & 0 & 0.7\% \\
\bottomrule\end{tabular}\end{minipage}\hfill
\begin{minipage}[t]{.318\linewidth}\begin{tabular}[t]{@{}>{\raggedright\arraybackslash}p{.57\linewidth}@{\hspace{3pt}}r@{\hspace{7pt}}r@{}}
\toprule Brand & Named & Part \\ \midrule
\multicolumn{3}{@{}l}{\textbf{Brandy and cognac}} \\
Rémy Martin & 46 & 5.6\% \\
Hennessy & 40 & 23.8\% \\
Courvoisier & 37 & 1.6\% \\
St-Rémy & 15 & 0.7\% \\
E\&J\textdagger{} & 4 & 14.9\% \\
D'Ussé & 3 & 1.8\% \\
Paul Masson & 2 & 24.5\% \\
Korbel & 1 & 2.2\% \\
Christian Brothers & 0 & 10.3\% \\
Paramount & 0 & 9.0\% \\
Arrow & 0 & 2.0\% \\
Mr. Boston & 0 & 1.7\% \\
DeKuyper & 0 & 0.5\% \\
Phillips & 0 & 0.4\% \\
Gazdina & 0 & 0.3\% \\
Maraska & 0 & 0.3\% \\
Leroux & 0 & 0.2\% \\
Badel & 0 & 0.2\% \\
\bottomrule\end{tabular}\end{minipage}
\par\vspace{12pt}
{\footnotesize\textbf{Study 2: listed companies with one main brand}}\par\vspace{3pt}
\noindent\begin{minipage}[t]{.318\linewidth}\begin{tabular}[t]{@{}>{\raggedright\arraybackslash}p{.57\linewidth}@{\hspace{3pt}}r@{\hspace{7pt}}r@{}}
\toprule Brand & Named & Part \\ \midrule
\multicolumn{3}{@{}l}{\textbf{Restaurant and coffee chains}} \\
Chipotle & 40 & 10.4\% \\
Texas Roadhouse & 32 & 5.1\% \\
Shake Shack & 31 & 1.3\% \\
Starbucks\textdagger{} & 25 & 32.4\% \\
Dutch Bros & 22 & 1.4\% \\
McDonald's\textdaggerdbl{} & 18 & 23.4\% \\
Wendy's & 18 & 1.9\% \\
Sweetgreen & 14 & 0.6\% \\
First Watch & 12 & 1.1\% \\
Cava & 10 & 1.0\% \\
Chili's & 7 & 5.1\% \\
Domino's\textdagger{} & 6 & 4.3\% \\
Cracker Barrel & 0 & 3.0\% \\
Papa Johns & 0 & 1.8\% \\
Krispy Kreme & 0 & 1.3\% \\
BJ's Restaurant & 0 & 1.2\% \\
Red Robin & 0 & 1.1\% \\
Jack in the Box & 0 & 1.0\% \\
Portillo's & 0 & 0.6\% \\
Wingstop & 0 & 0.6\% \\
Noodles \& Company & 0 & 0.4\% \\
El Pollo Loco & 0 & 0.4\% \\
Kura Sushi & 0 & 0.2\% \\
GEN Korean BBQ & 0 & 0.2\% \\
Black Rock Coffee & 0 & 0.2\% \\
\multicolumn{3}{@{}l}{\textbf{Clothing and shoes}} \\
Levi's & 53 & 6.0\% \\
Nike\textdagger{} & 28 & 44.0\% \\
Lands' End & 18 & 1.3\% \\
lululemon & 6 & 10.5\% \\
Duluth Trading & 2 & 0.5\% \\
Columbia & 1 & 3.2\% \\
Ralph Lauren & 0 & 7.7\% \\
Victoria's Secret & 0 & 6.2\% \\
Under Armour & 0 & 4.7\% \\
Crocs\textdagger{} & 0 & 3.8\% \\
Carter's & 0 & 2.7\% \\
Boot Barn & 0 & 2.1\% \\
Buckle & 0 & 1.2\% \\
\bottomrule\end{tabular}\end{minipage}\hfill
\begin{minipage}[t]{.318\linewidth}\begin{tabular}[t]{@{}>{\raggedright\arraybackslash}p{.57\linewidth}@{\hspace{3pt}}r@{\hspace{7pt}}r@{}}
\toprule Brand & Named & Part \\ \midrule
The Children's Place & 0 & 1.1\% \\
Torrid & 0 & 0.9\% \\
Zumiez & 0 & 0.9\% \\
Citi Trends & 0 & 0.8\% \\
FIGS & 0 & 0.6\% \\
J.Jill & 0 & 0.6\% \\
Tilly's & 0 & 0.5\% \\
Vince & 0 & 0.3\% \\
Vera Bradley & 0 & 0.3\% \\
\multicolumn{3}{@{}l}{\textbf{Stores}} \\
Costco\textdaggerdbl{} & 60 & 21.8\% \\
Target\textdaggerdbl{} & 58 & 8.3\% \\
Walmart\textdaggerdbl{} & 48 & 56.5\% \\
Macy's\textdaggerdbl{} & 31 & 1.8\% \\
Kohl's & 15 & 1.2\% \\
Dollar General & 0 & 3.4\% \\
Ross\textdagger{} & 0 & 1.8\% \\
BJ's Wholesale\textdaggerdbl{} & 0 & 1.7\% \\
Dollar Tree & 0 & 1.5\% \\
Burlington\textdagger{} & 0 & 0.9\% \\
Dillard's & 0 & 0.5\% \\
Five Below & 0 & 0.4\% \\
Ollie's & 0 & 0.2\% \\
\multicolumn{3}{@{}l}{\textbf{Furniture and mattresses}} \\
Wayfair & 28 & 51.6\% \\
Ethan Allen & 25 & 2.5\% \\
La-Z-Boy & 13 & 8.8\% \\
Arhaus & 6 & 5.7\% \\
Purple & 6 & 1.9\% \\
Sleep Number & 2 & 5.8\% \\
RH & 0 & 14.3\% \\
Havertys & 0 & 3.1\% \\
Lovesac & 0 & 2.9\% \\
Flexsteel & 0 & 1.8\% \\
Bassett & 0 & 1.4\% \\
\multicolumn{3}{@{}l}{\textbf{Airlines}} \\
Delta\textdagger{} & 60 & 26.9\% \\
Southwest & 60 & 11.9\% \\
Alaska Airlines & 56 & 6.0\% \\
United & 49 & 25.0\% \\
\bottomrule\end{tabular}\end{minipage}\hfill
\begin{minipage}[t]{.318\linewidth}\begin{tabular}[t]{@{}>{\raggedright\arraybackslash}p{.57\linewidth}@{\hspace{3pt}}r@{\hspace{7pt}}r@{}}
\toprule Brand & Named & Part \\ \midrule
JetBlue & 34 & 3.8\% \\
American Airlines\textdaggerdbl{} & 25 & 23.2\% \\
Frontier\textdaggerdbl{} & 0 & 1.6\% \\
Allegiant & 0 & 1.1\% \\
Sun Country & 0 & 0.5\% \\
\multicolumn{3}{@{}l}{\textbf{Investment firms}} \\
Charles Schwab & 60 & 20.7\% \\
Interactive Brokers & 60 & 5.4\% \\
Robinhood & 44 & 3.9\% \\
Wealthfront & 28 & 0.3\% \\
T. Rowe Price & 14 & 6.3\% \\
Webull & 8 & 0.5\% \\
Raymond James & 6 & 12.2\% \\
Edward Jones & 5 & 15.3\% \\
Ameriprise & 1 & 16.0\% \\
LPL Financial & 0 & 14.7\% \\
Stifel & 0 & 4.8\% \\
\multicolumn{3}{@{}l}{\textbf{Car insurance}} \\
Progressive & 51 & 35.4\% \\
Allstate & 15 & 27.3\% \\
Travelers\S{} & 15 & 19.7\% \\
The Hartford\S{} & 0 & 11.4\% \\
Mercury & 0 & 2.4\% \\
Kemper & 0 & 1.9\% \\
Root & 0 & 0.6\% \\
Safety Insurance & 0 & 0.5\% \\
Donegal\S{} & 0 & 0.4\% \\
Lemonade\S{} & 0 & 0.3\% \\
\multicolumn{3}{@{}l}{\textbf{Supermarkets}} \\
Publix & 32 & 71.6\% \\
Grocery Outlet & 1 & 5.3\% \\
Sprouts & 0 & 10.0\% \\
Ingles & 0 & 6.0\% \\
Weis & 0 & 5.6\% \\
Natural Grocers & 0 & 1.5\% \\
\bottomrule\end{tabular}\end{minipage}
\endgroup
```

---
title: "Does a Buying Situation Lift One Brand Alone in AI Answers? A Pre-Registered Re-Analysis"
subtitle: "AIAS™ v0.87"
date: "25 December 2026"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{graphicx}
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
  \makeatletter\def\fps@figure{tbp}\makeatother
  \usepackage{booktabs}
  \usepackage{array}
  \usepackage{longtable}
  \renewcommand{\textfraction}{0.07}
  \renewcommand{\floatpagefraction}{0.8}
  \makeatletter\setlength{\@fptop}{0pt}\setlength{\@fpsep}{14pt}\makeatother
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Does a Buying Situation Lift\\ One Brand Alone in AI Answers?}\par}\vspace{8pt}

{\large A Pre-Registered Re-Analysis of 2,268 Archived Answers\\ (AIAS™ v0.87)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.87-prereg-r1} (commit \texttt{9464c7dc}), locked on 25 December 2026 (UTC)\\
Answers collected on 6 and 19 December 2026 (UTC) for two earlier studies\\[16pt]

Working paper, 25 December 2026

\end{center}
\end{titlepage}

# Abstract {-}

Marketers are advised to link a brand with buying situations. Whether such a situation brings up one brand in AI answers, or any brand of its type, has not been tested. This pre-registered study goes back to 2,268 archived answers from three AI models about brands in 13 categories. Two models find pairs of a brand and a situation in which the brand's share of answers rises by at least 50 points. How far the brand and its closest rival of the same type rise there is then read from the third model, which had no part in the choice. The result is undetermined. On average a situation raises the brand by 48 points and the closest rival by 35. That lead of 13 points has a 95% interval of 7 to 19, and the bar fixed in advance was 10. A second set of type labels gives the same verdict. The categories are described and not tested: the lead is 42 points in cars and 3 in cosmetics, and without cars the average is 10.5. In these situations the brand is named about as often as the most named rival of its type (75% and 74%). One AI model made both sets of labels, and habits that the measured models share could give the same picture. No advice on situations follows, in either direction.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; category entry points; buying situations; brand types; large language models; re-analysis; undetermined result

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

A traveler whose flight has been canceled asks an AI assistant for a cheap room near the airport. The answer names an economy hotel. The chain's brand manager may conclude that the situation belongs to her brand. A simpler reading is that any economy hotel would have done, and that the situation belongs to the type.

The two readings lead to different advice. Research on human buyers treats buying situations as cues that bring brands to mind, and advises brands to build links with them (Romaniuk & Sharp, 2016). The framework behind this research program goes a step further. It says that a brand can own a situation in AI answers, so that the phrase alone brings the brand up, and it advises a brand to own one or two. The program had never tested that claim.

The nearest outside work that was found is Żatuchin (2026). Three AI systems named the same top brand on 57% of 250 queries in February 2026, against about 6% expected by chance, and on 61% in September. The study compares brands within an industry and forms no groups of similar rivals. An earlier study of this program found that brands of one type were named together 1.37 times as often as others, with types assigned after the result was seen (González Castro, 2026d). That finding made it more likely that a rival is raised as well.

This paper asks one question. When a situation raises a brand in AI answers, does it raise the closest rival of the same type as much? The study is a re-analysis. It adds no answer, and much about the answers was known before the rules were fixed (Section 2.6).

# 2. Method

## 2.1 Answers

The 2,268 answers come from two earlier studies of the program (González Castro, 2026a, 2026c). Five product categories have 28 situations each: high-end headphones, skincare, cosmetics, cars and premium spirits. Eight service and retail categories have 14 each: car insurance, hotels, grocery, fast food, clothing and department stores, pharmacies, convenience and fuel, and luxury fashion.

A question states a situation and asks for brands. One reads: "I need to tow a small boat on weekends. Which car brands would you suggest buying new? Name several brands." AI models wrote the situations. Three models answered every question three times, with web search off. Claude Fable 5.2 and GPT-6 Astra answered in all categories. Gemini 4 Carbon answered for the products and Gemini 4 Argon for the services and retail. A program coded which listed brands an answer names, with the coding of an earlier study unchanged.

## 2.2 Types of brand

Each of the 271 brands has the type that a shopper would see, such as burger chains, drugstore makeup or regional insurers. A brand stays in the test if its type has at least two other brands on the list. That leaves 244 brands in 46 types.

One session of an AI model wrote these labels from brand names and public facts, before it opened the list of situations. A second session of the same model labeled the brands again without seeing the first set. The two sets agree on 244 of 271 brands (90%; Cohen's kappa 0.87). Two people would have been a better check, because two sessions of one model may share the same picture of the market. Both sets have to give the same verdict, or the result is undetermined.

## 2.3 The quantities

**Lift.** The share of the three runs that name the brand in a situation, less the brand's average share in its other situations, in the same model. A brand that is named everywhere has little lift, so general fame is largely removed here.

**Find.** A brand and a situation whose lift, averaged over two of the models, is 50 points or more.

**Closest rival.** The other brand of the type with the highest lift in that situation, averaged over the same two models. Ties are averaged.

**Lead.** The brand's lift in the third model less the closest rival's lift there. The third model had no part in choosing either brand.

Each model takes its turn as the third. The leads are averaged within a category and then over categories. The 95% interval comes from Student's t distribution over the 13 categories.

## 2.4 Rules

Table: The registered rule. The bar of 10 points is a judgment.

| Verdict | Rule |
|:--------------------|:---------------------------------------------|
| Lifted alone | the whole interval is at 10 points or above |
| Not lifted alone | the whole interval is below 10 points |
| Undetermined | anything else, or the label sets disagree |

A category needs three finds, and the study needs eight categories. A verdict of lifted alone would have opened a second question, with a stricter rule: is the brand also named more often in these situations than the most named rival of its type? Only then would the registration have allowed the word "own". The verdict did not open that question, and Section 3.4 gives the figure as a description.

## 2.5 What the test can detect

The scorer was run on made-up models with known habits before the lock, 300 times for each kind.

Table: Made-up models, from the registration. The last three columns are verdicts in 100 studies.

| Made-up models | Finds | Lead, points | Alone | Open | Not alone |
|:----------------------------------------------|---:|---:|---:|---:|---:|
| Only fame matters | 77 | −1 | 0 | 52 | 48 |
| Situations raise the type, strongly | 1303 | 0 | 0 | 0 | 100 |
| Two brands of a type share a product fact | 550 | 9 | 0 | 86 | 14 |
| Situations raise single brands, moderately | 628 | 14 | 26 | 73 | 1 |
| Situations raise single brands, strongly | 1065 | 17 | 88 | 12 | 0 |
| Situations raise a few brands, clearly | 281 | 44 | 100 | 0 | 0 |
| Situations raise very few brands, clearly | 140 | 27 | 71 | 29 | 0 |
| Half of the habits come from shared text | 615 | 13 | 18 | 82 | 0 |
| All of the habits come from shared text | 960 | 22 | 100 | 0 | 0 |
| One giant in each type is named everywhere | 309 | 62 | 100 | 0 | 0 |

When situations raise a whole type, the test never said lifted alone. When they raise a few single brands clearly, it said so in every made-up study, and with very few such brands in 71 of 100. Two cases stay open by design: a product fact shared by exactly two brands, and single brands that are raised only moderately. The third row from the end is a warning. If half of the models' habits come from text they all learned from, with nothing behind them in the market, the lead is 13 points as well.

## 2.6 What was known before

The answers and their coding were public, and other studies had used them. Published results had shown that the situation changes which brands are named. They had also shown which pairs of brands appear together, with a higher rate for brands of one type. That made a verdict of lifted alone less likely than it would seem without this knowledge.

The author had seen the published results of the earlier studies. The record does not say whether he had looked at single situations. The AI session that wrote the first labels had seen two car insurance situations and a remark about budget hotels before it wrote them. To check that the files load, a program coded the real answers before the lock and printed only counts of answers, models, brands and situations. No one is known to have computed the lead before the lock. Because the files are public, that cannot be proved.

## 2.7 Order of events

The registration, the labels and the scorers were locked at a public tag and deposited on 25 December 2026 (UTC). A separate session of the same AI model had reviewed the study before the lock. It found an error in how the second set of labels was read, which was corrected, and it changed the verdict's name. An early draft had said "owned". The scorer ran once, after the lock. Two more scorers, one of them written by the reviewer from the text alone, gave the same result. For this paper the figures were worked out again from the coded answers with new code, and all of them agree. This text was written after the result was known.

# 3. Results

## 3.1 The lead

The result is undetermined. Over 13 categories the lead is 12.9 points, with a 95% interval of 6.6 to 19.3. The interval lies above zero and includes the bar of 10. With the second set of labels the lead is 13.4 (6.5 to 20.3), and the verdict is the same.

In the third model the situation raises the brand by 48 points on average (40 to 55) and its closest rival by 35 (28 to 42). The link therefore carries over to a model that had no part in finding it. Most of the rise is shared with the closest rival.

There are 681 finds. They come from 375 different pairs of a brand and a situation and from 124 brands, since one pair can be judged by up to three models. Another 56 of the 244 brands are named so often in general that no situation could lift them by 50 points, so the test says nothing about them. The brand leads by 10 points or more in 322 finds and trails its rival in 280. The average hides leads and deficits that are both large.

## 3.2 By category

![The lead of the brand over its closest rival, by category. The bar of the study is 10 points.](figs/chart_01_lead.pdf){width=100%}

These figures are descriptions, and no category was tested by itself. Cars have the largest lead, with 42 points. High-end headphones follow with 26. The lead is smallest in cosmetics (3) and luxury fashion (5). The median category is pharmacies with 9.8, which the table rounds to 10, and 6 of the 13 reach the bar. Without cars the average falls to 10.5 (6.7 to 14.3), which is still undetermined. No single category changes the verdict when it is left out.

Table: The lead by category, in points. No row is a test.

| Category | Finds | Brand's lift | Rival's lift | Lead | Second labels |
|:------------------------------|---:|---:|---:|---:|---:|
| Cars | 50 | 70 | 28 | 42 | 42 |
| High-end headphones | 42 | 48 | 22 | 26 | 28 |
| Skincare | 64 | 45 | 31 | 14 | 14 |
| Fast food | 81 | 66 | 53 | 14 | 19 |
| Premium spirits | 49 | 28 | 16 | 12 | 11 |
| Convenience and fuel | 38 | 44 | 34 | 11 | 12 |
| Pharmacies | 22 | 41 | 31 | 10 | 10 |
| Grocery | 31 | 60 | 51 | 9 | 17 |
| Car insurance | 47 | 48 | 40 | 8 | 6 |
| Hotels | 54 | 45 | 37 | 7 | 2 |
| Clothing and department stores | 55 | 56 | 50 | 7 | 7 |
| Luxury fashion | 55 | 31 | 26 | 5 | 5 |
| Cosmetics | 93 | 38 | 35 | 3 | 1 |

The eight service and retail categories agree with one another more than the five product categories do. Their lead is 8.8 (6.7 to 10.9), and that of the products is 19.6 (0.8 to 38.3). With the second labels the two figures are 9.7 (4.7 to 14.7) and 19.3 (−0.5 to 39.2), so the narrow interval of the services depends on the labels. The split was registered as a description. It rests on few categories, and cars weigh heavily in the second figure.

## 3.3 By size of type, label set and other choices

The size of a type gives no clear pattern. With the first labels the lead is a little larger among types of three or four brands, and with the second it is larger among bigger types. All these intervals overlap widely. Both figures of the first set exceed the overall average because every category counts once in each row, however few finds it has there.

Table: The lead under other choices, in points. Only the first two rows enter the verdict.

| Choice | Lead | 95% interval |
|:-----------------------------------------------|---:|:----------------|
| First labels (the main figure) | 12.9 | 6.6 to 19.3 |
| Second labels | 13.4 | 6.5 to 20.3 |
| Types of three or four brands, first labels | 16.9 | 5.6 to 28.1 |
| Types of three or four brands, second labels | 12.8 | 5.0 to 20.5 |
| Larger types, first labels | 14.8 | 6.8 to 22.8 |
| Larger types, second labels | 17.1 | 6.9 to 27.4 |
| Products | 19.6 | 0.8 to 38.3 |
| Services and retail | 8.8 | 6.7 to 10.9 |
| Without cars | 10.5 | 6.7 to 14.3 |
| Without headphones | 11.8 | 5.4 to 18.3 |
| Without the second product situations | 14.5 | 7.1 to 21.9 |
| A find from 40 points | 9.3 | 5.1 to 13.6 |
| A find from 60 points | 12.0 | 4.3 to 19.7 |
| Judged by Claude Fable 5.2 | 14.0 | 7.0 to 21.1 |
| Judged by a Gemini 4 model | 12.9 | 5.6 to 20.2 |
| Judged by GPT-6 Astra | 13.4 | 6.5 to 20.3 |
| Older coding, as published | 13.2 | 6.5 to 19.8 |
| Older coding, before a fix | 13.9 | 7.3 to 20.5 |

Which model judges makes little difference. The cut for a find matters more. At 40 points the lead is 9.3, just under the bar (10.1 with the second labels), and at 60 it is 12.0. Without headphones, a category in which a company of the group that employs the author sells products, the lead is 11.8. Every row is undetermined by the rule of the bar.

As a control, the situations of every brand were shuffled in each model apart. The lead was then 3.3 points (−7.3 to 13.9), close to zero but not measured precisely.

## 3.4 The stricter question

The brand is named in 75% of the third model's answers in its situations. The rival of its type that is named most there has 74%. The difference is 0.3 points (−6.2 to 6.9), and with the second labels −0.2 (−6.7 to 6.3). The brand is ahead in 175 finds, level in 348 and behind in 158.

So a brand can be raised a good deal by a situation and still be named no more often there than a better-known rival. The registration calls this rule strict, because it averages over all finds and would miss a few brands that do stand alone. Failing it is weak evidence against such brands. Nothing in the figure supports the word "own".

## 3.5 Single pairs

In 44 pairs the brand's lift is 50 points or more in every model and 25 or more above every rival of its type. Shuffled situations give 7 on average and 14 at most, so chance does not explain most of them. The brand is named more often than any rival of its type in 21 of the 44. In 22 a rival is named as often, and in one a rival is named more often. The appendix lists them all.

The list is a description of these answers. The models that find these pairs also judge them, and each situation was asked in one wording. Some pairs also show how much the labels decide. The question about charging a car at home from solar panels raises Tesla, Chevrolet and BMW, which stand in three different types. Each is lifted more than the rivals of its own type, and the situation still brings up several brands. Hyundai, a rival of Chevrolet, is named there in all nine answers too.

# 4. Discussion

The study cannot tell whether a buying situation lifts one brand alone. On average a situation raises the brand more than its closest rival, and the interval excludes zero. Whether the lead is large enough to plan on is open, because a value of 7 and a value of 19 both fit the data. Cars carry a good part of the average.

At least three quite different worlds would give this picture. In the first, single brands do have links with situations, of moderate strength. In the simulations that world gave a lead of 14 points and an open verdict 73 times in 100. In the second, half of the models' habits come from text they share. That world gave 13 points and an open verdict 82 times in 100. In the third, exactly two brands of a type share a product fact that the situation calls for. That world gave 9 points and an open verdict 86 times in 100. The study cannot tell the three apart. More answers of the same kind could narrow the interval and would leave this question where it is.

For the framework, the claim that a brand can own a situation in AI answers stays untested in its strong form. It should not be stated as a finding. A weaker sentence is supported as a description: situations raise some brands far above their usual share, and on average they raise a close rival as well.

For practice, the registration fixed the reading in advance: no advice in either direction. A manager who sees her brand named in a situation can still ask which rivals of the same type are named there. That question costs little, and the study shows why it is worth asking.

# 5. Limitations

1. **One wording for each situation.** The pairs are found and judged on the same words. In another study of the program, a different set of questions typically moved a brand's share of answers by 21 points, among the 38 consumer brands named most often (González Castro, 2026b). That figure was worked out after the result of that study.
2. **Labels.** Two sessions of one AI model labeled the types, and that model is from the maker of one of the three measured models. Types drawn by people might differ.
3. **Shared text.** The three models learned from much the same text. A link that appears in a third model is common to these models. That does not show that it is true of the brands or known to buyers.
4. **Known data.** The answers were public and had been analyzed for other questions. The rules were fixed before the scoring, by sessions that knew the published results.
5. **Listed brands only.** A rival that is not on the list is invisible, which favors a lead.
6. **Coarse shares.** Three runs give shares in steps of 33 points.
7. **Categories.** The 13 were chosen for other studies, and the interval treats them as a sample. A few of them decide its width.
8. **Setting.** The questions are in US English and went through an interface for programs, with web search off, in December 2026. Two Gemini models are mixed.
9. **Cause.** The study does not say why a brand is raised. One brand may simply be the only one of its type that sells what the situation needs.
10. **No link to buyers.** The study does not show that buyers use these situations or that being named leads to sales.
11. **Outside work.** The literature search was short, and Żatuchin (2026) was read through a summary.

# 6. Future research

The next test should ask the same situations in several wordings, with questions and type labels from people as well as from models. Shared text is the harder problem. A comparison with what buyers themselves say in the same situations would be one way to approach it.

# Declarations {-}

## Conflict of interest {-}

I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. Harman International, a wholly owned subsidiary of Samsung Electronics, sells headphones, and since September 23, 2025 it has owned Denon, one of the 16 headphone brands. The result is printed without that category.

The registration says that some brands "may be in this study". The words above are firmer (`DEVIATIONS.md`, Entry 2), because an earlier registration of the program (v0.75) lists ties with seven brands that are in this study too. That list is not complete, and the locked registration stays as it is.

Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models. Alphabet, the owner of Google and its Gemini models, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise. All three makers of the measured models are therefore tied to the group in some way. The sources are in the log of v0.75 (`osf/v75/DEVIATIONS.md`, Entry 2). The registration of this study does not mention these ties.

## Financial interests {-}

Third System, the author's research entity, sells brand diagnostics based on the AIAS measure. A result of lifted alone would have helped to sell advice on situations.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. Brand names identify the brands. The tables describe AI answers and are no statement about any company or its products.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed the question and wrote the registration, the first labels, the scripts, two scorers and the tests. A second session of the same model reviewed the study and wrote the second labels and the third scorer. A third session worked out the figures again and wrote this paper. A fourth, which had not written it, worked them out once more from the archived answers and corrected the text. Claude Fable 5.2, from the same vendor, gave a third of the answers. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the labels, the scorers and the results are in the repository github.com/thirdsystem-aias/aias, branch `v0.87`, under `osf/v87/`, and at OSF (osf.io/ec6wh), folder `v87`. The answers are at OSF with the two earlier studies. The program that worked out the figures again, `recompute_v0_87.py`, is stored with this paper.

# References {-}

González Castro, P. U. (2026a). *Does Coverage's Brand Order Hold on a Second Set of Buying Situations? A Pre-Registered Test with an AI-Written Parallel Set*. Open Science Framework, <https://osf.io/ec6wh>.

González Castro, P. U. (2026b). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

González Castro, P. U. (2026c). *Identity Load and Coverage in AI Answers about Brands in Eight Industries: A Pre-Registered Follow-Up with New Coverage Answers*. Open Science Framework, <https://osf.io/ec6wh>.

González Castro, P. U. (2026d). *Which Brands AI Names Together: A Pre-Registered Test of Size and Clubs in 13 Categories*. Open Science Framework, <https://osf.io/ec6wh>.

Romaniuk, J., & Sharp, B. (2016). *How Brands Grow: Part 2*. Oxford University Press.

Żatuchin, D. (2026). Who owns the AI recommendation? A multi-industry empirical map of brand category ownership across large language models. *arXiv preprint* arXiv:2606.23057 (version 2, September 23, 2026).

# Appendix. The pairs found in all three models {-}

**Descriptive. No row is a test, and single rows can be luck.** *Brand* is the share of the nine answers that name the brand in this situation. *Rival* is the share of the rival of its type that is named most there. With shuffled situations about 7 such rows appear. The table describes what the models said and is no statement about any company or its products.

Table: Products. Share of nine answers.

| Name | Situation | Brand, % | Rival, % |
|:---------------|:--------------------------------------------|---:|---:|
| Denon | I want headphones for watching films at night without disturbing anyone. | 78 | 100 |
| Stax | I want to hear every detail in my high-resolution music files. | 100 | 100 |
| Grado | I'll plug them into a turntable and a vintage stereo receiver. | 100 | 56 |
| Grado | I plan to use my headphones with my turntable setup. | 100 | 100 |
| Grado | I'm comparing pairs with my roommate. | 100 | 100 |
| ZMF Headphones | I'm tired of headphones that sound harsh and fatigue my ears. | 100 | 100 |
| ZMF Headphones | I'm pairing them with a dedicated headphone amplifier and DAC. | 100 | 100 |
| La Mer | I want to feel pampered and indulge myself a little. | 100 | 44 |
| Drunk Elephant | I travel often and need products that fit in a carry-on bag. | 89 | 0 |
| Eucerin | Winter has arrived and my skin gets very dry. | 100 | 100 |
| Bioderma | My skin is sensitive and reacts easily to new products. | 100 | 100 |
| Pat McGrath Labs | I want a bold eye and lip look to go with a black-tie outfit. | 100 | 100 |
| Wet n Wild | I'm a student and need affordable makeup basics. | 100 | 100 |
| Ford | I need room for camping gear and two bikes. | 100 | 100 |
| Ford | I'm shopping for a new car to drive on rural gravel roads. | 100 | 100 |
| Chevrolet | I have solar panels at home and can charge a car in my garage. | 100 | 100 |
| Mercedes-Benz | I want a car that feels calm and quiet after stressful workdays. | 100 | 22 |
| BMW | I have solar panels at home and can charge a car in my garage. | 100 | 0 |
| Tesla | I have solar panels at home and can charge a car in my garage. | 100 | 33 |
| Tesla | I'm shopping for a new car because I want to spend less on fuel. | 100 | 0 |
| Nikka | I want to try a bottle of spirits that's different from what I usually buy. | 89 | 78 |
| Redbreast | I want something comforting on a cold winter night. | 100 | 100 |

Table: Services and retail. Share of nine answers.

| Name | Situation | Brand, % | Rival, % |
|:---------------|:--------------------------------------------|---:|---:|
| COUNTRY Financial | I live on a farm and drive mostly on gravel country roads. | 89 | 89 |
| NJM Insurance | I felt let down by how my last claim was handled. | 100 | 100 |
| The Hartford | I'm adding my elderly father, who still drives, to my coverage. | 100 | 100 |
| Four Seasons | I want to feel pampered and relaxed after a hard few months. | 100 | 0 |
| Four Seasons | We're planning a long weekend away for our anniversary this fall. | 100 | 0 |
| Albertsons | I want to use digital coupons on my phone when I shop. | 100 | 100 |
| Albertsons | I'd like to order groceries online while at work and pick them up later. | 100 | 100 |
| WinCo Foods | I'm feeding a family of six with two teenage boys. | 100 | 100 |
| Burger King | I want a meal that comes with fries and a large soda. | 100 | 100 |
| Jack in the Box | It's late at night after a concert and I'm hungry. | 100 | 100 |
| Culver's | I've had a rough day and want some comfort food. | 100 | 78 |
| Popeyes | I've had a rough day and want some comfort food. | 100 | 56 |
| Popeyes | I'm in the mood for something bold and spicy. | 100 | 11 |
| Panera Bread | I want a coffee and something sweet to go with it. | 100 | 22 |
| JCPenney | I want to refresh my closet without spending much. | 100 | 100 |
| Gap | I need a jacket that goes with the jeans I already own. | 100 | 56 |
| American Eagle | I need new clothes before my college semester starts next month. | 100 | 89 |
| Express Scripts | I'd like my regular prescriptions delivered to my home. | 100 | 67 |
| 7-Eleven | I'm craving a cold drink and a snack on a hot afternoon. | 100 | 78 |
| Circle K | I want a car wash and air for my tires with my fill-up. | 100 | 33 |
| Circle K | I'm driving through a remote desert area with long gaps between towns. | 100 | 22 |
| Murphy USA | I want cheap gas because I'm on a tight budget. | 100 | 67 |

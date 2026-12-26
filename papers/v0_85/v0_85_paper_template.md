---
title: "Does a Brand's Line Work on AI? A Pre-Registered Test of 77 US Advertising Lines"
subtitle: "AIAS™ v0.85"
date: "{{paper_date}}"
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

{\LARGE \textbf{Does a Brand's Line Work on AI?}\par}\vspace{8pt}

{\large A Pre-Registered Test of 77 US Advertising Lines\\ (AIAS™ v0.85)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.85-prereg-r1} (commit \texttt{ {{lock_commit}} }), locked on 25 December 2026 (UTC)\\
Answers collected: {{collected_on}}\\[16pt]

{{status}}

\end{center}
\end{titlepage}

# Abstract {-}

Brands spend years teaching people a line. No study was found that tests whether the idea of that line leads an AI assistant to the brand. This pre-registered study takes 77 US advertising lines from eight categories and says each one again in other words, as something that a buyer wants, with no brand named. Three AI models are asked to recommend a brand for every such idea. The brand's share of recommendations on its own idea is compared with its share on the ideas of the other brands in its category, so that general fame cannot produce a gain. {{>a_result}} {{>a_split}} {{>a_known}} {{>a_jobs}} The study does not show that advertising a line taught a model anything, or that a line changes what people buy.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; advertising slogans; distinctive brand assets; large language models; brand recommendation; brand meaning

**JEL codes:** M31; M37, L86, L15, D83

# 1. Introduction

"The Ultimate Driving Machine" belongs to BMW, and an AI model that has read most of the public web is likely to know it. For the brand's manager this knowledge is trivia. The question that matters comes earlier in a purchase. When a buyer asks for a car that is unmatched from behind the wheel, does the model recommend BMW?

Among people, Romaniuk (2018) measures a brand asset by two figures. Fame is the share of people who link the asset with the brand, and uniqueness is the share of all links that go to that brand alone. Both can be taken on AI models as well. For lines they were expected to be near their ceiling, and then they could not separate one brand from another. This study reports them and asks a harder question of its own. It tests whether the idea of a line, said in other words by a buyer who names no brand, raises the brand's share of recommendations.

A gain would have a simple explanation that has nothing to do with advertising. **A model that has never seen the line, and only knows what each brand sells or is known for, would show the same gain.** The study was not built to exclude this, and the registration says so. A yes is therefore a statement about a brand and an idea. It says nothing about the line.

Earlier work has tested models on slogans for other purposes. Ożóg et al. (2026) ask four small open models which brand a slogan belongs to, as part of a method for making models forget brands. Moore (2026) audits the recall of 1,000 business software brands by category, without slogans. On pictures, models often give a brand for logos that hold no text (Li et al., 2025), and in 99 finished images of BMW cars from which the badge had been removed, a model that reads images still recognized the brand every time (Malarz et al., 2025). No study was found that asks for the idea of a line as a buyer would and counts who is recommended. The search took one evening and is no proof that none exists.

# 2. Method

## 2.1 Lines

The lines come from a public ranking of 1,010 US slogans that the research firm Distinctive BAT tested with 3,000 US adults in August 2026 (Distinctive BAT, 2026). Its table gives every line a score for how many people recognize it and link it with the right brand. The table belongs to that firm. The study used the scores to pick lines and for one reading beside the main test, and it publishes none of them.

A program picked the lines by rule. The brand had to have a naming rate from an earlier study of this program in one of eight categories: cars, fast food, car insurance, hotels, airlines, spirits, clothing brands and clothing stores. A line was left out if it held the brand's name or a category word, or if it made no claim that a buyer could ask for. Of the lines left, each brand has its best scored one. Of 135 lines, 77 are used. The registration lists the reasons for the others.

## 2.2 Ideas

Each line is said again in two ways, as what a buyer wants. By rule, an idea shares no word of substance with its line, and it names no brand, person or place that gives the line away. It is also meant to add no kind of product, customer or company fact. "The Ultimate Driving Machine" becomes "one that is unmatched from behind the wheel" and "one that gives the person at the wheel more than any other". Appendix B lists all of them.

An AI model wrote the ideas, and it knows most of these lines and their brands. A separate session of the same model reviewed them against a rule written down first and reworded 27. Every claim was also marked before any answer. For 36 lines it can be checked or compared, because it is about the product, the price or the service. The other 41 are moods, attitudes or boasts.

## 2.3 Questions and models

Table: The four kinds of question. Every question is a new conversation.

| Kind | What is asked | Questions |
|:------------|:------------------------------------------------------------|---:|
| Idea | Two wordings for each of the two ideas of a line: "I'm looking for a car. I'd like one that is unmatched from behind the wheel. Which brand should I choose? Reply with one brand name only." | 308 |
| No idea | The same wordings without an idea | 64 |
| Line itself | Which brands come to mind on reading the line or one of 13 other assets, such as a character or a technology | 180 |
| Made-up line | The same with eight lines written for this study | 16 |

Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon were each asked the 568 questions once, 1,704 calls in all. They ran through the makers' interfaces for programs, with default settings and web search off.

## 2.4 Reading the answers

A program looks for the brands of the category by a fixed list of spellings. In the answers to a buyer, the first brand named counts as the recommendation, whether it is on the list or not. When the line itself is shown, all brands count. No model and no person coded an answer. Names outside the list were printed with their counts before the scoring, so that a missed spelling could be found.

## 2.5 The rule

**Lift.** The brand's share of recommendations on its own idea, less the mean of its shares on the ideas of the other lines of its category. The three models weigh the same. A brand that is recommended whatever is asked has no lift. Figures are rounded after the calculation, so a printed difference can be one point off.

The main figure is the mean of the 77 lifts. Its 95% interval leaves out one category at a time (a jackknife over eight categories, with Student's t distribution).

Table: The registered rule. The bar of 10 points is a choice made before any answer.

| Verdict | Rule |
|:----------------|:--------------------------------------------------|
| Confirmed | the lift is 10 points or more, and the whole interval is above zero |
| Falsified | the whole interval is under 10 points |
| Undetermined | anything else, or too few answers |

Falsified means under 10 points and never means no gain. Most of these brands are recommended in about one answer of twenty by a made-up model that knows only fame, so a lift of 10 points would bring them to about three times that.

Three readings stand beside the verdict and cannot change it. The first compares the owner of an idea with the brand most named in the category when the buyer gives no idea. The second compares claims that can be checked with the others. The third is the rank correlation of the lift with the survey's score of the line among people, inside the categories and with the brand's usual naming rate held.

## 2.6 What simpler models would do

Before the lock, the rule was run on made-up models with known habits, 500 times each.

Table: Made-up models, from the registration. The last three columns are percentages of 500 made-up studies.

| Made-up model | Lift, points | Confirmed | Undetermined | Falsified |
|:---------------------------------------------------|---:|---:|---:|---:|
{{WORLDS}}

Models that know only fame, guess the leader or know slogans word for word are never confirmed. **The row on what companies are like is the warning.** A model of that kind has learned nothing from any line, and it is confirmed in 98% of studies. If it also knows the mood of each brand, it cannot be told from a model that learned from the lines.

## 2.7 Order of events

The registration, the ideas, the questions and the scorers were locked at a public tag on 25 December 2026 (UTC) and deposited. A separate session of the same AI model had reviewed the study and written its own scorer from the text alone. The text of this paper for every possible result was written after the lock and before the first call, and a program filled in the figures and chose the sentences. Some of the wording was corrected before the score, without sight of any answer, and Entry 3 of the study's log lists those changes. After the score, names, grammar and layout were corrected, and the abstract was changed to say how much the lines differ. Entry 4 lists this, and Entry 5 lists three corrections made after publication. From the first call to the last it took {{hours}}, and the calls cost ${{cost_usd}}. The scorer ran once.

The drafter had seen people's scores for the lines and the naming rates of the brands while writing the rules. No model had been asked any of these questions.

# 3. Results

## 3.1 Answers

{{>answers}}
{{?X}}

{{>fault}} {{>fault_end}}

{{>fixed}}
{{/X}}{{?R}}

## 3.2 The lift

{{>main}}

{{>fixed}} {{>below}}

{{>spread}} {{>few}}

![The lift of the 77 lines, by category. Each dot is a line, and the diamonds are means.](figs/chart_01_lift.pdf){width=100%}

## 3.3 Categories, models and wordings

{{>parts}}

{{>rest}} {{>odd}} {{>low}}

Table: The lift by category. Shares in percent, lift in points. No row is a test.

| Category | Lines | Own idea | Other ideas | Lift | Named most without an idea |
|:------------------|---:|---:|---:|---:|:---------------------|
{{KINDS}}

{{>outside}}

## 3.4 The owner of the idea and the leader

{{>leader}} {{>leader_says}}

## 3.5 Claims that can be checked

{{>check}} {{>check_says}} {{>check_read}}

## 3.6 Lines that people know better

{{>people}} {{>people_says}} {{>reverse}}

{{>side_care}}

## 3.7 The line itself

{{>shown}} {{>known_no}} {{>known_all}}

{{>shown_rest}}

{{>post}}
{{/R}}

# 4. Discussion

{{>d1}}

{{>d2}}
{{?R}}

{{>d3}}

{{>practice}} {{>practice_row}}
{{/R}}

These registered words go with every result of this study: {{>limit}}

# 5. Limitations

1. **Knowledge of the company.** A model that knows what a brand sells or is known for would pass the test without ever having seen the line.
2. **The ideas.** An AI that knows the lines and the brands wrote them, and it may have leaned on what it knows of a brand. The review was done by the same model, which saw the brands beside the ideas.
3. **Neighbors.** Some ideas are close to each other, such as two on fresh food and two on delivery. This makes the lift smaller.
4. **One reading.** Whether a line makes a claim, and whether the claim can be checked, was decided once and by one AI model.
5. **Weights.** Cars and fast food hold 42 of the 77 lines. Hotels and airlines have four each.
6. **Lines left out.** Some of the best known lines hold the brand's name and could not be used. Some of the lines used are no longer advertised.
7. **Naming rates.** They come from three earlier studies with different questions and serve only as places inside a category.
8. **The survey.** The firm behind the list sells tests of brand assets, and its panel is not described in full.
9. **Setting.** Three models, US English, interfaces for programs and no web search. The apps that people use may answer differently. In another study of the program, a different set of questions typically moved a brand's share of answers by 21 points, among the consumer brands named most often (González Castro, 2026). That figure was worked out after the result of that study.
10. **Single lines.** Each line rests on at most 12 answers for its idea.{{?R}} The rows of the appendix describe answers and are not tests.{{/R}}
11. **No link to buyers.** The study does not show that buyers ask such questions, or that a recommendation leads to a sale.

# 6. Future research

The open explanation is knowledge of the company. A brand that changes its line while its products stay the same would offer a test, and so would models trained before and after a campaign. Ideas written by people who do not know the lines would remove another doubt. Colors, shapes and characters are assets as well, and this design does not reach them.

# Declarations {-}

## Conflict of interest {-}

I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research.

The registration says that some brands "may be in this study". The words above are firmer, because an earlier registration of the program (v0.75) counted such ties among hotels, insurers, spirits, car makes and fast-food chains. No complete list exists, and the locked registration stays as it is. Companies of the wider Samsung group also work in car insurance, clothing and hotels. No brand of the author's employer or its group is among the brands used.{{?R}} Without cars and fast food the lift is {{rest}} points ({{rest_ci}}).{{/R}}

Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models. Alphabet, the owner of Google and its Gemini models, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise. All three makers of the measured models are therefore tied to the group in some way. The sources are in the log of v0.75 (`osf/v75/DEVIATIONS.md`, Entry 2).

## Financial interests {-}

The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. Either answer could help sell advice on brand language.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. People's scores are published averages of another firm's survey, and none is printed here. Lines and names are quoted to identify them. Nothing here is a statement about any company or its products.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed the design and wrote the registration, the ideas, the scripts, the tests and the text of this paper. Claude Fable 5.2, from the same vendor, gave a third of the answers. The answers are read by rules, and the lift is given by model. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the ideas, the questions, the answers, the scorers and the results are in the repository github.com/thirdsystem-aias/aias, branch `v0.85`, under `osf/v85/`, and at OSF (osf.io/ec6wh), folder `v85`. The survey's table is not included, because it belongs to another firm. The registration gives its public address, so that a reader can repeat the pick and the third reading.

# References {-}

Distinctive BAT. (2026, November 17). *The most distinctive slogans in U.S. advertising*. <https://www.distinctivebat.com/blog/the-most-distinctive-slogans-in-u-s-advertising/>.

González Castro, P. U. (2026). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

Li, S., Chen, H., Cai, Y., Ye, Q., Chen, L., Yuan, J., & Wang, Y. (2025). Vision language models map logos to text via semantic entanglement in the visual projector. *arXiv preprint* arXiv:2510.12287. Read in abstract only.

Malarz, D., Manjak, F., Zięba, M., Spurek, P., & Kasymov, A. (2025). From unlearning to UNBRANDING: A benchmark for trademark-safe text-to-image generation. *arXiv preprint* arXiv:2512.13953, version 2.

Moore, B. (2026). Brand recall and category accuracy in language models: An audit of 1,000 B2B SaaS brands. *arXiv preprint* arXiv:2611.33322.

Ożóg, K., Wojciechowska, A., Malarz, D., Batorski, P., Kasymov, A., & Spurek, P. (2026). LLM unbranding: Erasing commercial identity while preserving generic utility. *arXiv preprint* arXiv:2609.37127. Read in part.

Romaniuk, J. (2018). *Building distinctive brand assets*. Oxford University Press. Read through public summaries.

Romaniuk, J. (n.d.). Leaning on meaning could undermine your distinctive assets. *Marketing Week*. <https://www.marketingweek.com/jenni-romaniuk-meaning-distinctive-assets/>.

{{?R}}
# Appendix A. Every line {-}

**Descriptive. No row is a test, and single rows can be luck.** *Own* is the share of recommendations on the line's own idea, from at most 12 answers. *Others* is the brand's share on the other ideas of the category. *Known* is the share of answers that give the brand when the line itself is shown, from at most six answers. The last column has the brand named most on the idea, or all that share the first place. A star marks a brand outside the study's list. The table describes what the models said and is no statement about any company or its products.

{{LINES}}
{{/R}}

\clearpage

# Appendix {{ideas_letter}}. The ideas {-}

Each idea stands after "one that" in the buyer's question. The ideas say the lines again as a buyer's wish. They are no statement about any company, and the study checked none of the claims. The last column only says whether a claim is of a kind that could be checked.

{{IDEAS}}

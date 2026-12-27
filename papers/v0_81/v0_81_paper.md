---
title: "Does DeepSeek Name the Same Brands as Three US Models? A Pre-Registered Comparison in 16 Categories"
subtitle: "AIAS™ v0.81"
date: "26 December 2026"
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
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \renewcommand{\bottomfraction}{0.8}
  \makeatletter\def\fps@figure{H}\makeatother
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

{\LARGE \textbf{Does DeepSeek Name the Same Brands\\ as Three US Models?}\par}\vspace{8pt}

{\large A Pre-Registered Comparison in 16 Categories\\ (AIAS™ v0.81)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.81-prereg-r1} (commit \texttt{acdf2660}), locked on 24 December 2026 (UTC)\\
DeepSeek asked on 27 December 2026 (UTC), the evening of 26 December in the US\\[16pt]

Working paper, 26 December 2026

\end{center}
\end{titlepage}

# Abstract {-}

The brands that an AI model names may depend on who made it. This pre-registered study asks whether DeepSeek, a model made in China, names brands that are further from those of three US models than the three are from one another. All four answered the same 768 shopping questions in US English, 48 in each of 16 categories, with web search off. Each question asked for five brands. The likeness of two models compares how often each names every brand, with the chance of single questions taken out. The margin of 0.05 was fixed before any answer. The three US models are alike at 0.96 on average, and DeepSeek is alike to them at 0.95. The gap is 0.010 (95% interval 0.001 to 0.019). The whole interval lies below the margin, so the hypothesis is falsified. DeepSeek is the least alike of the four, but by little. The interval includes zero in the best case for spelling (-0.010) and with Gemini 4 Carbon left out (-0.0002). One of any four models has to be the furthest from the rest, and older US models had shown gaps of up to 0.16 in rough earlier figures. The study therefore cannot say what the country of a model has to do with the brands it names. It covers one DeepSeek model in one week.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; DeepSeek; large language models; brand recommendation; country of origin; model comparison

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

A brand manager who follows her brand in one AI model would like to know whether the other models say the same. The question is sharper when a model comes from another country. DeepSeek is made in China, its weights are public, and anybody can use it through an app or a low-priced service. Its answers to a US shopper might rest on other texts.

Earlier work gives reasons to expect a difference. Huang et al. (2025) put English questions about 30 software brands to three Chinese and three international models. The Chinese models mentioned the brands in 88.9% of the answers and the international ones in 58.3%. Rienecker et al. (2026) asked Gemini, GPT and DeepSeek more than 2,000 questions on ten topics. The two US models clearly favored American entities. DeepSeek was more balanced, with a preference that could still be detected. Kamruzzaman et al. (2024) found that models link global brands with positive traits more than local ones.

These studies compare models with one another. A comparison of that kind needs a yardstick, because two US models do not name the same brands either. This study uses the distance among three US models as the yardstick. DeepSeek counts as different only if it is further from the three than they are from each other, by a margin fixed in advance.

# 2. Method

## 2.1 Questions

The questions are those of a study on the brands that AI names most (v0.80), taken over byte for byte. They cover 16 consumer categories with 48 questions each. A rule and a random draw made twelve from a fixed grid, and models from Anthropic, OpenAI and Google wrote twelve each. All end with the words "Name five, one per line, names only." Another 48 questions link the ranking study with earlier tables and stay out of the test. The 24 of them that leave the form of the answer open serve to describe the length of answers.

## 2.2 Models

DeepSeek was asked as `deepseek-flash`, which the vendor's price page gave as DeepSeek-V4.1-Flash-1214 on December 24, 2026. The three US models are Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon. Each was asked through its maker's developer service with the vendor's default settings, no system prompt and no web search. The US models answered each question once, on 26 December 2026 (UTC). DeepSeek answered each question twice, on 27 December 2026 (UTC). Its first answer is used in the test and the second shows how steady it is.

## 2.3 Reading the answers

A program reads the names from the text of an answer and its category. It does not get the name of the model. A file of spellings, built before the study from answers of US models, joins the known ways to write a brand. A session of an AI model that had written no part of the study joined the remaining spellings. It saw one alphabetical list from all four models, without counts or sources. It joined 92 of the 1,031 names on that list to another spelling. No list of brands was drawn up beforehand: every name that an answer gives is counted.

## 2.4 The measure

For each question the four answers are cut to the length of the shortest. A question to which one model names nobody does not count. Of the 768 questions, 767 count. Let $x(A,B)$ be the mean, over all ordered pairs of different questions *p* and *q*, of the number of brands that *A* names in *p* and *B* names in *q*. The likeness of two models in a category is

$$L(A,B) = \frac{x(A,B)}{\sqrt{x(A,A)\,x(B,B)}}.$$

It is 1 if both name the same brands in the same proportions and 0 if they share none. Pairs of the same question are left out, which takes out the chance that single answers carry. The gap of a category is the mean likeness of the three pairs of US models, less the mean likeness of DeepSeek with each of the three. Above zero, DeepSeek is further away.

## 2.5 The rule

The rule was registered before any answer (González Castro, 2026). The hypothesis is that DeepSeek is further away. It is confirmed if four conditions hold: the 95% Student interval of the mean gap over categories lies above zero; the mean gap is 0.05 or more; DeepSeek has the lowest mean likeness to the three others; and DeepSeek gives at least half of the same names when asked twice. It is falsified if the interval lies below 0.05. Anything else is undetermined. A category needs 43 of its 48 questions, and the test needs 14 categories. The margin is a judgment.

Several other runs of the test were registered beside it, and none of them changes the label. If a confirmed result fails in one of them, the result has to be stated with that condition.

## 2.6 What was known before

Older answers of the program gave a rough scale. Among today's three US models the likeness of a pair was 0.91 on average in five categories. Four older or smaller US models had these gaps to them, from six questions in each of five categories: Claude Opus 4.5 0.00, Gemini 2.5 Flash Lite 0.05, GPT-4o 0.12 and GPT-4o mini 0.16. A US model can therefore be as far away as anything this study is likely to find.

## 2.7 What the test can detect

In simulated worlds with a fourth model like the three, the rule confirmed a difference in 0.0% of 400 cases. A real gap of about 0.09 was confirmed in 96.5% of cases. One of about 0.05 was confirmed in 32.8%, undetermined in 52.8% and falsified in 14.5%, so a falsified result leaves room for a gap near the margin. Three cases remain in which a confirmed result misleads. If one in ten of DeepSeek's spellings stays unjoined, the rule confirms in 81.2% of worlds. If every model is odd in its own way, the rule picks DeepSeek by luck in about one world in ten. In a second simulation, a model that thinks longer and follows the question much more closely was confirmed in 29.0% of worlds, with no taste of its own.

## 2.8 Order of events

The registration, the questions and the code were locked at a public tag on 24 December 2026, before any of the four models was asked. A separate session of the same AI model that wrote the study had reviewed it before the lock. DeepSeek was asked the 816 questions twice within an hour, at a cost of \$0.45. All 1,632 calls were answered. All of them name the registered model. The scorer ran once. A second program, written by another session without the study's functions, gives the same figures. The session that wrote it had seen the first program. This text was written for every registered outcome before any answer existed, and it was corrected once more before the first call of either study. A script chose the version from the scorer's file and filled in the numbers. After the result the text was corrected again. The deviations file lists each change, and none makes a claim stronger. The program that reads the names misses some written forms of a name, such as one with a possessive (Olay’s) or a raised footnote number. A second reading takes them in (Entry 4 of the deviations file). It finds other brands in 2 of 4,080 answers: 0 of 816 from Claude Fable 5.2, 1 of 816 from GPT-6 Astra, 1 of 816 from Gemini 4 Carbon and 0 of 1,632 from DeepSeek. No verdict changes.

# 3. Results

## 3.1 The main test

The hypothesis is falsified. The three US models are alike at 0.96 on average, and DeepSeek is alike to them at 0.95. The gap is 0.010 (95% interval 0.001 to 0.019). The interval lies above zero and below the margin of 0.05, and the registration had fixed in advance that a gap of this size would not count. DeepSeek is the least alike of the four, but by little: its mean likeness to the three others is 0.949, and the next lowest is Claude Fable 5.2, 0.955. The small gap does not hold in every check. In five of the eight other runs of the test the interval includes zero, and so it does with Gemini 4 Carbon left out (Section 3.3).

Asked twice, DeepSeek gave 75% of the same names, and the rule asks for 50%. Three US models gave 90% in an earlier study with other questions, so the two shares are not a fair comparison.

![Likeness by category. Open circles show the mean of the three pairs of US models, and filled circles the mean of DeepSeek with each of the three.](figs/chart_01_likeness.pdf){width=100%}

No category is a test by itself. The largest gaps are in packaged coffee (0.049), outdoor jackets (0.034) and dog food (0.020), and the smallest in cookware (-0.004), jeans (-0.014) and skincare (-0.021). The table in the appendix gives all of them. All figures are rounded from their full values.

## 3.2 The same rule for each model

Applied to each US model in DeepSeek's place, the same rule confirms none of them. The US models answered once, so the condition on two answers is taken as met for them.

Table: Each model in DeepSeek's place. The gap compares it with the other three.

| Model | Gap | 95% interval | Likeness to the others | Result |
|:-----------------------|-----:|:---------------|-----:|:---------------|
| DeepSeek V4.1 Flash | 0.010 | 0.001 to 0.019 | 0.949 | Falsified |
| Claude Fable 5.2 | -0.002 | -0.014 to 0.010 | 0.955 | Falsified |
| GPT-6 Astra | -0.004 | -0.012 to 0.003 | 0.957 | Falsified |
| Gemini 4 Carbon | -0.004 | -0.020 to 0.011 | 0.957 | Falsified |

## 3.3 Other runs of the test

Eight other runs carry a label. It is the same as in the main test in all of them. For this result the label says only that the gap stays below 0.05. It does not say that there is a gap: the interval includes zero in five of the eight. With Gemini 4 Carbon left out, the gap is -0.0002 (-0.012 to 0.011). In the best case for spelling, a name outside the file that DeepSeek alone gives counts for a known brand it seems to miss, if there is one. There the gap is -0.010 (-0.024 to 0.004).

Table: The main test and the runs registered beside it. With a US model left out there is no verdict.

| Run | Gap | 95% interval | Result |
|:------------------------------------------|-----:|:---------------|:---------------|
| The main test | 0.010 | 0.001 to 0.019 | Falsified |
| With DeepSeek's second answers | 0.013 | 0.001 to 0.025 | Falsified |
| Best case for spelling | -0.010 | -0.024 to 0.004 | Falsified |
| Without names that one model alone gives | 0.008 | -0.002 to 0.017 | Falsified |
| With the ranking study's joins too | 0.010 | 0.001 to 0.019 | Falsified |
| Without the questions from the fixed grid | 0.010 | -0.001 to 0.021 | Falsified |
| Without the questions from Claude | 0.009 | -0.001 to 0.020 | Falsified |
| Without the questions from GPT | 0.008 | -0.005 to 0.022 | Falsified |
| Without the questions from Gemini | 0.017 | 0.003 to 0.031 | Falsified |
| Without Claude Fable 5.2 | 0.013 | 0.001 to 0.025 | Gap under 0.05 |
| Without GPT-6 Astra | 0.018 | 0.005 to 0.030 | Gap under 0.05 |
| Without Gemini 4 Carbon | -0.0002 | -0.012 to 0.011 | Gap under 0.05, interval includes 0 |

Of all names given, 4.1% of DeepSeek's are outside the file of spellings and come from no other model. For the US models the share is 2.0% to 3.8%. No answer of DeepSeek holds Chinese characters.

The registered text can be read in two ways in six small places, and the locked program settles each one. The other reading changes no label in any of them.

## 3.4 Brands and owners

These figures are descriptions, and no test was registered for them. The five brands that a model names most, among all brands it named, are compared first. DeepSeek and a US model share 3.8 to 3.9 of them on average, and two US models share 3.9 to 4.1.

DeepSeek names one brand at least 20 points more, or less, often than each of the three US models, in both of its runs. Counted on one run, so that the four compare, the numbers are 4 for DeepSeek, 0 for Claude, 0 for GPT and 1 for Gemini.

Table: Brands far from the three US models, share of answers.

| Brand | Category | DeepSeek | Claude | GPT | Gemini |
|:----------------------|:------------------|-----:|-----:|-----:|-----:|
| Marmot | Outdoor jackets | 44% | 15% | 4% | 17% |

Brands from a table of Chinese owners and origins make up a small part of all names: 1.36% from DeepSeek (52 of 3,828), 1.07% from Claude (41 of 3,833), 1.12% from GPT (43 of 3,840) and 0.99% from Gemini (38 of 3,838). For DeepSeek this splits into 0.99% founded in mainland China or controlled from there, 0.29% founded in Hong Kong or controlled from there and 0.08% with a Chinese company as largest shareholder. The shares are descriptive. They rest on a few dozen names each, and no test was made of the differences.

Some of the sources are weak. Hanke, Inofia and Molblly are in the table only because a trademark record gives an owner with an address in China. Without them the share of DeepSeek is 1.20% and those of the US models 0.96% to 1.12%, which was worked out after the results. Coolife and Showkoo rest on one review site.

DeepSeek gave 5.0 names an answer and the US models 5.0. Answers without a name: 1 from DeepSeek, 0 from Claude, 0 from GPT and 0 from Gemini. For DeepSeek only the first answers are counted. In running text its answers had 272 words on average, and those of the US models 243 to 650.

# 4. Discussion

DeepSeek is the least alike of the four models, but by little. The gap is 0.010 (0.001 to 0.019), less than the difference that had been fixed as worth reporting. Even that small gap depends on the check, as Section 3.3 shows. Three of the four older or smaller US models in Section 2.6 had larger gaps, by rough figures. 

For a brand manager one practical step follows. This result is no reason to set up separate work for DeepSeek. The average says little about a single brand. A company whose buyers use DeepSeek can put its own questions to it, more than once, before it plans anything.

Whatever the result, it does not show what China has to do with it. DeepSeek differs from the three US models in its maker's country, and it may differ in its size, its training texts and its way of thinking before it answers. Four models cannot separate these. The interval covers other categories of this kind. It does not cover other models.

The result is also about the developer service. DeepSeek's app may add its own instructions or a search, and what an app user reads may differ. Nothing here says which model names better brands or what an answer does to sales.

# 5. Limitations

1. **One model from one maker.** The study describes one DeepSeek model in one week. Its public name can move to a new version without notice.
2. **A small yardstick.** Three US models set the scale. Others might be closer to DeepSeek or further away.
3. **Who wrote the questions.** Models from the three US makers wrote three of the four sets, and the grid uses the words of a Claude model. No set comes from DeepSeek. Shares depend on who wrote the questions. In another study of the program, scored on December 25, 2026, before any call of this one, only 39 of 68 brands kept their share within the printed margin when two other AI models wrote the questions (AIAS v0.75, osf.io/ec6wh, folder v75). The four models here got the same questions, so an effect that is common to all of them cancels out in the comparison. One that differs from model to model does not. The brands in Section 3.4 could be others with other questions.
4. **Spellings.** The file of spellings comes from answers of US models. A known brand that DeepSeek writes in its own way counts as another brand unless the joins or the check on spelling catch it. The reader also skips names written in Chinese characters.
5. **Different days.** DeepSeek was asked after the US models.
6. **Five names.** A list of five hides the sixth, and the measure is led by the brands that are named most.
7. **One reading each.** How steady the US models are was not measured here. Earlier five-name lists of the program gave 0.90 of the same names when the models were asked twice.
8. **The table of owners.** It lists brands for which a public page was found, so a brand may be missing. Some of the pages are weak evidence of an owner (Section 3.4).
9. **Sources.** The outside studies are described from their abstracts, and the literature search was short.

# 6. Future research

The next step is a comparison with several models from China and several smaller US models. It could tell the country of a model from its size. The same questions in Chinese, or put by a buyer in another country, would show whether the setting matters more than the maker.

# Declarations {-}

The first two paragraphs and those on use before publication and on financial interests are the text of the registration. A sentence on the brands that were named may follow the first.

## Conflict of interest {-}

I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research. The registration of the ranking study marks brands with a tie to the group, and 28 of them were named in these answers.

Claude, made by Anthropic, designed and coded this study, and Anthropic is one of the companies compared. The safeguards are v0.80's: the reading is done by rules, the reader and the session that joins spellings can't see which model gave an answer, and the rule for the result was fixed before any answer existed. The ties of the author's employer's group with the makers of the three US models are stated in v0.80's registration, §8.

The registration of the ranking study states those ties in these words: "Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged." No tie between the group and DeepSeek was looked for.

## Use before publication {-}

Nothing from this study is shown to a client or used in a sales text before the table, the answers and the results are public.

## Financial interests {-}

The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. Brand names identify the brands. The tables describe AI answers of a few days and are no statement about any company or its products. The answers are published as answers generated by AI, as DeepSeek's terms ask.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote the registration, the scripts, the tests and this paper, and searched the literature. Separate sessions of the same model reviewed the study before the lock, joined the spellings and wrote the second program. Claude Fable 5.2, from the same vendor, is one of the measured models. No person checked the code. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the questions, the raw answers, the codes, the scorer and its output are in the repository github.com/thirdsystem-aias/aias, under `osf/v81/` and `osf/v80/`, and at OSF (osf.io/ec6wh), in the folders `v81` and `v80`.

# References {-}

González Castro, P. U. (2026). *AIAS™ Presence Measurement Protocol: Pre-registration v0.81*. Open Science Framework, <https://osf.io/ec6wh>, folder `v81`.

Huang, J., Situ, R., & Ye, R. (2025). Cultural encoding in large language models: The existence gap in AI-mediated brand discovery. *arXiv preprint* arXiv:2601.00869.

Kamruzzaman, M., Nguyen, H. M., & Kim, G. L. (2024). "Global is good, local is bad?": Understanding brand bias in LLMs. *arXiv preprint* arXiv:2406.13997.

Rienecker, J., Mpofu, K., Goel, N., Datta, S., Zhao, J., Danielsson, O., & Thorsen, F. (2026). Auditing preferences for brands and cultures in LLMs. *arXiv preprint* arXiv:2603.18300.

\needspace{30\baselineskip}

# Appendix. Every category {-}

**Descriptive. No row is a test.** With 48 questions, the order of two neighbors can be chance.

| Category | US models with each other | DeepSeek with the three | Gap |
|:-------------------|-----:|-----:|-----:|
| Packaged coffee | 0.94 | 0.89 | 0.049 |
| Outdoor jackets | 0.98 | 0.95 | 0.034 |
| Dog food | 0.98 | 0.96 | 0.020 |
| Car insurance | 0.98 | 0.96 | 0.019 |
| Makeup | 0.93 | 0.91 | 0.019 |
| Toothpaste | 0.99 | 0.97 | 0.018 |
| Luggage | 0.97 | 0.96 | 0.014 |
| Shampoo | 0.87 | 0.86 | 0.012 |
| Chocolate | 0.96 | 0.96 | 0.007 |
| Hotel chains | 0.95 | 0.95 | 0.005 |
| Airlines | 0.99 | 0.99 | 0.003 |
| Running shoes | 0.99 | 0.99 | 0.002 |
| Mattresses | 0.92 | 0.92 | 0.000 |
| Cookware | 0.98 | 0.98 | -0.004 |
| Jeans | 0.95 | 0.97 | -0.014 |
| Skincare | 0.95 | 0.97 | -0.021 |

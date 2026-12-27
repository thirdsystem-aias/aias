---
title: "Does DeepSeek Name the Same Brands as Three US Models? A Pre-Registered Comparison in 16 Categories"
subtitle: "AIAS™ v0.81"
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
DeepSeek asked on {{when_ds}}, the evening of 26 December in the US\\[16pt]

{{status}}

\end{center}
\end{titlepage}

# Abstract {-}

The brands that an AI model names may depend on who made it. This pre-registered study asks whether DeepSeek, a model made in China, names brands that are further from those of three US models than the three are from one another. All four answered the same 768 shopping questions in US English, 48 in each of 16 categories, with web search off. Each question asked for five brands. The likeness of two models compares how often each names every brand, with the chance of single questions taken out. The margin of 0.05 was fixed before any answer. {{A}} {{A_US}} One of any four models has to be the furthest from the rest, and older US models had shown gaps of up to 0.16 in rough earlier figures. The study therefore cannot say what the country of a model has to do with the brands it names. It covers one DeepSeek model in one week.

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

DeepSeek was asked as `deepseek-flash`, which the vendor's price page gave as DeepSeek-V4.1-Flash-1214 on December 24, 2026. The three US models are Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon. Each was asked through its maker's developer service with the vendor's default settings, no system prompt and no web search. The US models answered each question once, on {{when_us}}. DeepSeek answered each question twice, on {{when_ds}}. Its first answer is used in the test and the second shows how steady it is.

## 2.3 Reading the answers

A program reads the names from the text of an answer and its category. It does not get the name of the model. A file of spellings, built before the study from answers of US models, joins the known ways to write a brand. A session of an AI model that had written no part of the study joined the remaining spellings. It saw one alphabetical list from all four models, without counts or sources. {{JOINED}} No list of brands was drawn up beforehand: every name that an answer gives is counted.

## 2.4 The measure

For each question the four answers are cut to the length of the shortest. A question to which one model names nobody does not count. {{USED}} Let $x(A,B)$ be the mean, over all ordered pairs of different questions *p* and *q*, of the number of brands that *A* names in *p* and *B* names in *q*. The likeness of two models in a category is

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

The registration, the questions and the code were locked at a public tag on 24 December 2026, before any of the four models was asked. A separate session of the same AI model that wrote the study had reviewed it before the lock. DeepSeek was asked the 816 questions twice within {{hours}}, at a cost of \${{cost}}. {{CALLS}} {{VERSION}} The scorer ran once. A second program, written by another session without the study's functions, gives the same figures. The session that wrote it had seen the first program. This text was written for every registered outcome before any answer existed, and it was corrected once more before the first call of either study. A script chose the version from the scorer's file and filled in the numbers. After the result the text was corrected again. The deviations file lists each change, and none makes a claim stronger.{{CHANGES}}

# 3. Results

## 3.1 The main test

{{LEFT}}{{R}}

{{STEADY}}

![Likeness by category. Open circles show the mean of the three pairs of US models, and filled circles the mean of DeepSeek with each of the three.](figs/chart_01_likeness.pdf){width=100%}

No category is a test by itself. The largest gaps are in {{top_cats}}, and the smallest in {{low_cats}}. The table in the appendix gives all of them. All figures are rounded from their full values.

## 3.2 The same rule for each model

{{WHO}}

Table: Each model in DeepSeek's place. The gap compares it with the other three.

{{RULE_TABLE}}

## 3.3 Other runs of the test

{{LOOKS}} {{SPELLING}}

Table: The main test and the runs registered beside it. With a US model left out there is no verdict.

{{LOOKS_TABLE}}

Of all names given, {{own_ds}}% of DeepSeek's are outside the file of spellings and come from no other model. For the US models the share is {{own_us}}. {{CJK}}

{{OPEN}}

## 3.4 Brands and owners

These figures are descriptions, and no test was registered for them. The five brands that a model names most, among all brands it named, are compared first. DeepSeek and a US model share {{five_ds}} of them on average, and two US models share {{five_us}}.

{{FAR}}

{{FAR_TABLE}}

{{OWNERS}}

{{WEAK}}

DeepSeek gave {{len_ds}} names an answer and the US models {{len_us}}. {{NONAME}}

# 4. Discussion

{{D}} {{D_US}}

{{DO}}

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

{{COI}}{{MARKED}}

{{MAKERS}}

The registration of the ranking study states those ties in these words: "{{TIES}}" No tie between the group and DeepSeek was looked for.

## Use before publication {-}

{{NOEARLY}}

## Financial interests {-}

{{FIN}}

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

{{CAT_TABLE}}

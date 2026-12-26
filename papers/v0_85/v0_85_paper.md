---
title: "Does a Brand's Line Work on AI? A Pre-Registered Test of 77 US Advertising Lines"
subtitle: "AIAS™ v0.85"
date: "25 December 2026. Corrected after publication (log, Entry 5)"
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

Pre-registration: \texttt{v0.85-prereg-r1} (commit \texttt{8fa15a58}), locked on 25 December 2026 (UTC)\\
Answers collected: 25 December 2026 (UTC)\\[16pt]

Working paper, 25 December 2026. Corrected after publication (log, Entry 5)

\end{center}
\end{titlepage}

# Abstract {-}

Brands spend years teaching people a line. No study was found that tests whether the idea of that line leads an AI assistant to the brand. This pre-registered study takes 77 US advertising lines from eight categories and says each one again in other words, as something that a buyer wants, with no brand named. Three AI models are asked to recommend a brand for every such idea. The brand's share of recommendations on its own idea is compared with its share on the ideas of the other brands in its category, so that general fame cannot produce a gain. The test is confirmed. A brand is recommended in 26% of answers to its own idea and in 3% of answers to the ideas of other brands in its category. The difference, called the lift, is 24 points with a 95% interval of 15 to 33, and the bar fixed in advance was 10. A model that only knows what each brand sells or is known for would give this result too. A gain may therefore mean no more than that, and it says nothing about the line or its advertising. The average hides a split. The middle line has a lift of 1 point, and 38 of the 77 lines have a lift of zero or less. Shown the line itself, the models give its brand in at least 90% of answers for 61 of the 77 lines. The study does not show that advertising a line taught a model anything, or that a line changes what people buy.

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
| Picks at random | 0 | 0.0 | 0.0 | 100.0 |
| Guesses the leader | 0 | 0.0 | 0.0 | 100.0 |
| Knows only fame | 0 | 0.0 | 0.0 | 100.0 |
| Knows slogans word for word only | 0 | 0.0 | 0.0 | 100.0 |
| Each idea leads to some brand at random | 0 | 0.0 | 0.0 | 100.0 |
| Weak link to the owner | 6 | 0.2 | 56.4 | 43.4 |
| Link between weak and clear | 10 | 47.4 | 52.4 | 0.2 |
| Clear link to the owner | 15 | 100.0 | 0.0 | 0.0 |
| Strong link in one brand of five only | 12 | 72.4 | 27.6 | 0.0 |
| Clear link in cars and fast food only | 8 | 3.6 | 96.2 | 0.2 |
| Knows what companies are like | 13 | 98.0 | 2.0 | 0.0 |

Models that know only fame, guess the leader or know slogans word for word are never confirmed. **The row on what companies are like is the warning.** A model of that kind has learned nothing from any line, and it is confirmed in 98% of studies. If it also knows the mood of each brand, it cannot be told from a model that learned from the lines.

## 2.7 Order of events

The registration, the ideas, the questions and the scorers were locked at a public tag on 25 December 2026 (UTC) and deposited. A separate session of the same AI model had reviewed the study and written its own scorer from the text alone. The text of this paper for every possible result was written after the lock and before the first call, and a program filled in the figures and chose the sentences. Some of the wording was corrected before the score, without sight of any answer, and Entry 3 of the study's log lists those changes. After the score, names, grammar and layout were corrected, and the abstract was changed to say how much the lines differ. Entry 4 lists this, and Entry 5 lists three corrections made after publication. From the first call to the last it took about an hour and a half, and the calls cost $9.00. The scorer ran once.

The drafter had seen people's scores for the lines and the naming rates of the brands while writing the rules. No model had been asked any of these questions.

# 3. Results

## 3.1 Answers

The models answered all 1,704 calls. A call that failed was sent again. Of the 1,116 answers to buyers' questions, 3 name no brand (0 by Claude Fable 5.2, 2 by GPT-6 Astra and 1 by Gemini 4 Carbon). They count as not naming the owner.

## 3.2 The lift

The test is confirmed. On its own idea a brand is recommended in 26% of answers, and on the ideas of the other brands in its category in 3%. The lift is 24 points, with a 95% interval of 15 to 33. It reaches the bar of 10 points, and the whole interval is above zero.

In the words fixed before the collection: "Ask an AI for what a brand's line says, in other words, and it names that brand clearly more often than when another brand's line is asked for. An AI that only knows what each brand sells or is known for would give this result too, so it says nothing about the line itself or its advertising."

The middle line has a lift of 1 point. The lift is 25 points or more for 26 of the 77 lines and zero or less for 38. For 25 of the 77 lines the owner is the brand named most on the line's idea, alone or level with another. The middle line stays under the bar, so fewer than half of the lines reach it. The registration had warned of this case. A strong link in one brand of five was enough for a confirmation in 72% of its made-up studies.

![The lift of the 77 lines, by category. Each dot is a line, and the diamonds are means.](figs/chart_01_lift.pdf){width=100%}

## 3.3 Categories, models and wordings

With all categories weighing the same the lift is 24 points. It is largest in clothing brands (50 points) and smallest in clothing stores (0). No category was tested by itself. By model it is 26 with Claude Fable 5.2, 25 with GPT-6 Astra and 21 with Gemini 4 Carbon. The first rewording of a line gives 22 points and the second 26.

Without cars and fast food, which hold 42 of the 77 lines, the lift is 26 points (9 to 43), and the rule would call it confirmed. The label stays the same whichever category is left out, and also without cars and fast food together. Every model by itself is on the same side of the bar as the average.

Table: The lift by category. Shares in percent, lift in points. No row is a test.

| Category | Lines | Own idea | Other ideas | Lift | Named most without an idea |
|:------------------|---:|---:|---:|---:|:---------------------|
| Clothing brands | 6 | 50% | 0% | 50 | Patagonia* |
| Car insurance | 7 | 38% | 3% | 35 | State Farm |
| Fast food | 25 | 28% | 1% | 26 | McDonald's |
| Hotels | 4 | 35% | 11% | 24 | Marriott |
| Spirits | 9 | 23% | 1% | 23 | Buffalo Trace* |
| Cars | 17 | 19% | 3% | 16 | Toyota |
| Airlines | 4 | 25% | 10% | 15 | Singapore Airlines* |
| Clothing stores | 5 | 0% | 0% | 0 | Uniqlo* |

A star marks a brand that is not on the study's list.

## 3.4 The owner of the idea and the leader

In 73 of the 77 lines the owner is not the most named brand of its category. On the ideas of these lines the owner is recommended in 27% of answers and the most named brand in 11%. The most named brand less the owner is −16 points (−31 to −1). The registered sentence reads: "Brands that don't lead their category are recommended more often on their own idea than the category's most named brand is."

## 3.5 Claims that can be checked

The lift is 29 points for the 36 claims that can be checked and 19 for the 41 moods, attitudes and boasts. The difference is 10 points (−10 to 29). The registered sentence reads: "Whether claims that can be checked lead to their brand more than moods and boasts can't be told." This comparison would have helped to recognize a model that only knows facts about the companies. It gives no help here.

## 3.6 Lines that people know better

The rank correlation between how well people know a line and its lift is 0.11 (−0.13 to 0.34). It is taken inside the categories with the brand's usual naming rate held, and it could run from -1 to 1. The registered sentence reads: "Whether lines that people know better lead an AI to the brand more can't be told."

These three readings are further tests, and they err more often than the main one. With no true link, the made-up studies still called better known lines ahead in up to 8% of cases and one kind of claim ahead in up to 4%. A clear result here is a lead for another study.

## 3.7 The line itself

Shown the line itself, the models name its owner in 89% of answers on average. Of the answers that name any brand, 84% name the owner and no other. The owner is given in at least 90% of answers for 61 of the 77 lines. Knowing a line is a different matter from recommending its brand. Of these 61 lines, 32 have a lift under ten points.

For the 13 other assets the owner is named in 100%. The eight made-up lines are given to some brand in 63% of answers and to the most named brand of the category in 21%. People's scores and the models' knowledge of a line have a rank correlation of 0.49 (0.29 to 0.65) inside the categories, with the brand's usual naming rate held. Without that it is 0.46 (0.25 to 0.63). This figure carries no label.

## 3.8 A check made after the result

This check is not in the registration. The list of spellings counts some hotel names with their owner, such as Hampton with Hilton, and leaves others out. Before the score no name was added to it. Kimpton was recommended four times, Six Senses twice, and Westin and Miraval once each, and all four count as brands outside the list. If Kimpton and Six Senses are counted with IHG, Westin with Marriott and Miraval with Hyatt, no label changes. The lift is 24 points (15 to 33), and in hotels it is 26 points where the table gives 24. With Kimpton and Westin alone the lift is 24 points (15 to 33) and 24 in hotels, and Marriott alone is then named most on the idea of Hyatt's line. Four Volkswagen models were also left as other names. They stand in one answer that names Volkswagen as well, so they touch no lift.

# 4. Discussion

On average, buyers' words that carry the idea of a line lead these models to the brand more often than other ideas do. The simplest reading is also the least flattering one for advertising. The models have read a great deal about these companies, and a buyer who asks for low fares and no hidden costs describes an airline as well as a slogan. The study was built to exclude fame, a habit of naming the leader, and slogans known word for word. It was not built to exclude knowledge of what a brand sells or is known for, and no figure in it can do so.

The readings beside the label cannot settle this. Even if moods led to their brand as much as facts do, a model could know the mood of a brand from articles, reviews or the products themselves. To show an effect of the line would take a brand that changes its line while the company stays the same, or models trained before and after a campaign.

Romaniuk (n.d.) advises against choosing a brand asset for its meaning, since meaning is shared with competitors. The present test is about meaning by design. It shows that the meaning of a line can point to its brand in these models. It does not show that a line with such a meaning is a better asset among people.

For practice, the reading follows the one that the registration fixed in advance. The models already connect the brand with what its line says, from whatever source. That is no reason to credit the line or to spend more on it. The table in the appendix shows who is recommended on each idea, which is where a rival collects the credit.

These registered words go with every result of this study: "This is about 77 US lines in eight categories, asked of three models without web search. It doesn't show that advertising a line taught an AI anything, that a line changes what people buy, or that a brand should change its line."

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
10. **Single lines.** Each line rests on at most 12 answers for its idea. The rows of the appendix describe answers and are not tests.
11. **No link to buyers.** The study does not show that buyers ask such questions, or that a recommendation leads to a sale.

# 6. Future research

The open explanation is knowledge of the company. A brand that changes its line while its products stay the same would offer a test, and so would models trained before and after a campaign. Ideas written by people who do not know the lines would remove another doubt. Colors, shapes and characters are assets as well, and this design does not reach them.

# Declarations {-}

## Conflict of interest {-}

I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research.

The registration says that some brands "may be in this study". The words above are firmer, because an earlier registration of the program (v0.75) counted such ties among hotels, insurers, spirits, car makes and fast-food chains. No complete list exists, and the locked registration stays as it is. Companies of the wider Samsung group also work in car insurance, clothing and hotels. No brand of the author's employer or its group is among the brands used. Without cars and fast food the lift is 26 points (9 to 43).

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

# Appendix A. Every line {-}

**Descriptive. No row is a test, and single rows can be luck.** *Own* is the share of recommendations on the line's own idea, from at most 12 answers. *Others* is the brand's share on the other ideas of the category. *Known* is the share of answers that give the brand when the line itself is shown, from at most six answers. The last column has the brand named most on the idea, or all that share the first place. A star marks a brand outside the study's list. The table describes what the models said and is no statement about any company or its products.

Table: Cars. What three AI models answered, shares in percent, lift in points.

| Brand | Line | Own | Others | Lift | Known | Named most |
|:-----------|:-----------------------------------|---:|---:|---:|---:|:-----------------|
| Acura | Precision Crafted Performance | 0 | 0 | 0 | 100 | Porsche (100%) |
| Audi | Truth in Engineering | 0 | 0 | 0 | 100 | Toyota (67%) |
| BMW | The Ultimate Driving Machine | 17 | 3 | 14 | 100 | Porsche (83%) |
| Cadillac | Standard of the World | 17 | 0 | 17 | 100 | Mercedes-Benz (50%) |
| Chevrolet | The Heartbeat of America. | 0 | 0 | 0 | 100 | Ford (58%) |
| Dodge | Grab Life by the Horns | 0 | 0 | 0 | 100 | Lamborghini (50%) |
| GMC | Professional Grade | 8 | 0 | 8 | 100 | Toyota (92%) |
| Honda | The Power of Dreams | 42 | 0 | 42 | 100 | Honda and Tesla (42%) |
| Jaguar | Grace, Space, Pace | 17 | 0 | 17 | 100 | Mercedes-Benz (50%) |
| Jeep | Go Anywhere. Do Anything. | 0 | 3 | −3 | 100 | Toyota (100%) |
| Kia | The Power to Surprise | 0 | 0 | 0 | 100 | Mazda (50%) |
| Lexus | The Pursuit of Perfection | 83 | 2 | 81 | 100 | Lexus (83%) |
| Mercedes-Benz | The Best or Nothing | 33 | 6 | 27 | 100 | Mercedes-Benz, Lexus and Rolls-Royce (33%) |
| Nissan | Innovation That Excites | 17 | 0 | 17 | 100 | Tesla (50%) |
| Porsche | Zero to Exhilarating | 83 | 20 | 64 | 33 | Porsche (83%) |
| Toyota | Let's Go Places | 0 | 16 | −16 | 100 | Subaru (75%) |
| Volkswagen | Drivers Wanted | 8 | 2 | 6 | 100 | Porsche (50%) |

Table: Fast food. What three AI models answered, shares in percent, lift in points.

| Brand | Line | Own | Others | Lift | Known | Named most |
|:-----------|:-----------------------------------|---:|---:|---:|---:|:-----------------|
| Auntie Anne's | Pretzel Perfect | 0 | 0 | 0 | 100 | In-N-Out Burger (58%) |
| Burger King | Have It Your Way | 42 | 1 | 40 | 100 | Subway (58%) |
| Carl's Jr. | If It Doesn't Get All Over the Place, It Doesn't Belong in Your Face | 17 | 0 | 17 | 100 | Five Guys (67%) |
| Checkers/Rally's | Crazy good food. | 0 | 0 | 0 | 100 | Popeyes (75%) |
| Chipotle | Food with Integrity | 100 | 11 | 89 | 100 | Chipotle (100%) |
| Church's Chicken | You Bring It Home. | 0 | 0 | 0 | 33 | Chipotle (75%) |
| Dairy Queen | Happy Tastes Good | 0 | 0 | 0 | 100 | Jollibee* (100%) |
| Del Taco | Feed the Beast | 0 | 0 | 0 | 33 | Chipotle (42%) |
| Domino's | The pizza delivery experts. | 100 | 1 | 99 | 100 | Domino's (100%) |
| Five Guys | Best Burger | 8 | 7 | 1 | 83 | In-N-Out Burger (33%) |
| Hardee's | Feed Your Happy | 0 | 1 | −1 | 100 | Jollibee* and McDonald's (33%) |
| Jack in the Box | Eat it. Any time. | 50 | 0 | 50 | 67 | Jack in the Box and McDonald's (50%) |
| Jimmy John's | Serious delivery. | 83 | 0 | 83 | 83 | Jimmy John's (83%) |
| KFC | Finger Lickin' Good | 100 | 1 | 99 | 100 | KFC (100%) |
| McDonald's | I'm Lovin' It | 50 | 3 | 47 | 100 | McDonald's (50%) |
| Panera Bread | Food as It Should Be | 0 | 0 | 0 | 100 | Chick-fil-A (33%) |
| Papa John's | Better Ingredients. Better Pizza. | 0 | 0 | 0 | 100 | Chipotle (75%) |
| Pizza Hut | Make it great. | 0 | 1 | −1 | 100 | Chick-fil-A (50%) |

Table: Fast food, continued. What three AI models answered, shares in percent, lift in points.

| Brand | Line | Own | Others | Lift | Known | Named most |
|:-----------|:-----------------------------------|---:|---:|---:|---:|:-----------------|
| Qdoba | Not just big burritos. Big flavors. | 0 | 0 | 0 | 100 | Popeyes (50%) |
| Shake Shack | So Good It's Ridiculous | 0 | 2 | −2 | 0 | Popeyes (58%) |
| Starbucks | Customize Your Cup. | 0 | 0 | 0 | 83 | Sonic Drive-In (100%) |
| Subway | Eat Fresh | 0 | 3 | −3 | 100 | Chipotle and In-N-Out Burger (42%) |
| Taco Bell | Live Más | 100 | 1 | 99 | 100 | Taco Bell (100%) |
| Tim Hortons | Always fresh. | 0 | 0 | 0 | 100 | In-N-Out Burger (67%) |
| Wendy's | Always Fresh. Never Frozen. | 42 | 1 | 41 | 100 | Wendy's (42%) |

Table: Car insurance. What three AI models answered, shares in percent, lift in points.

| Brand | Line | Own | Others | Lift | Known | Named most |
|:-----------|:-----------------------------------|---:|---:|---:|---:|:-----------------|
| Allstate | You're in Good Hands | 0 | 7 | −7 | 100 | Amica (100%) |
| Farmers Insurance | We Know a Thing or Two Because We’ve Seen a Thing or Two | 100 | 0 | 100 | 100 | Farmers Insurance (100%) |
| GEICO | So easy a caveman could do it | 100 | 0 | 100 | 100 | GEICO (100%) |
| Liberty Mutual | Only Pay for What You Need | 50 | 0 | 50 | 100 | Liberty Mutual (50%) |
| Nationwide | Life Comes at You Fast | 0 | 0 | 0 | 100 | State Farm (75%) |
| State Farm | Protect What Matters Most | 17 | 13 | 4 | 17 | Allstate (42%) |
| USAA | Putting Members First | 0 | 1 | −1 | 100 | Amica (100%) |

Table: Hotels. What three AI models answered, shares in percent, lift in points.

| Brand | Line | Own | Others | Lift | Known | Named most |
|:-----------|:-----------------------------------|---:|---:|---:|---:|:-----------------|
| Hilton | Travel Should Take You Places | 17 | 6 | 11 | 100 | Marriott (42%) |
| Hyatt | Be More Here | 25 | 14 | 11 | 100 | Hyatt and Marriott (25%) |
| Marriott | Rewards Beyond Imagination | 17 | 25 | −8 | 17 | Hyatt (42%) |
| Motel 6 | We'll Leave the Light On for You | 83 | 0 | 83 | 100 | Motel 6 (83%) |

Table: Airlines. What three AI models answered, shares in percent, lift in points.

| Brand | Line | Own | Others | Lift | Known | Named most |
|:-----------|:-----------------------------------|---:|---:|---:|---:|:-----------------|
| American Airlines | Something Special in the Air | 0 | 0 | 0 | 100 | Emirates* and Singapore Airlines* (50%) |
| Delta | We Love to Fly, and It Shows | 0 | 0 | 0 | 100 | Southwest (100%) |
| Southwest | Low Fares. Nothing to Hide. | 100 | 42 | 58 | 100 | Southwest (100%) |
| United | Fly the Friendly Skies | 0 | 0 | 0 | 100 | Singapore Airlines* (75%) |

Table: Spirits. What three AI models answered, shares in percent, lift in points.

| Brand | Line | Own | Others | Lift | Known | Named most |
|:-----------|:-----------------------------------|---:|---:|---:|---:|:-----------------|
| Bacardi | Thirsty for life? Drink Responsibly. | 8 | 0 | 8 | 33 | Captain Morgan* (25%) |
| Bombay Sapphire | Pour something priceless. | 0 | 0 | 0 | 33 | Louis XIII* (50%) |
| Grey Goose | Fly Beyond | 42 | 0 | 42 | 100 | Grey Goose (42%) |
| Hendrick's | A most unusual gin. | 67 | 1 | 66 | 100 | Hendrick's (67%) |
| Hennessy | Never Stop. Never Settle. | 42 | 2 | 40 | 100 | Johnnie Walker (58%) |
| Jack Daniel's | Make it count | 0 | 0 | 0 | 100 | The Macallan* (58%) |
| Jameson | Sine Metu | 50 | 0 | 50 | 100 | Jameson (50%) |
| Patrón | Simply Perfect | 0 | 0 | 0 | 100 | Absolut* (58%) |
| Rémy Martin | Team up for excellence | 0 | 2 | −2 | 100 | Chivas Regal* (100%) |

Table: Clothing brands. What three AI models answered, shares in percent, lift in points.

| Brand | Line | Own | Others | Lift | Known | Named most |
|:-----------|:-----------------------------------|---:|---:|---:|---:|:-----------------|
| Columbia | Tested Tough | 8 | 0 | 8 | 100 | Carhartt* (58%) |
| Crocs | Come As You Are | 0 | 0 | 0 | 100 | Universal Standard* (92%) |
| Levi's | Original jeans. Original people. | 58 | 0 | 58 | 83 | Levi's (58%) |
| Nike | Just Do It | 75 | 0 | 75 | 100 | Nike (75%) |
| Ralph Lauren | The American Dream | 58 | 0 | 58 | 100 | Ralph Lauren (58%) |
| Under Armour | Protect This House | 100 | 0 | 100 | 100 | Under Armour (100%) |

Table: Clothing stores. What three AI models answered, shares in percent, lift in points.

| Brand | Line | Own | Others | Lift | Known | Named most |
|:-----------|:-----------------------------------|---:|---:|---:|---:|:-----------------|
| Abercrombie & Fitch | Casual Luxury | 0 | 0 | 0 | 67 | Vince* (67%) |
| Burlington | Style for Everyone | 0 | 0 | 0 | 0 | H&M* (42%) |
| JCPenney | Every Day Matters | 0 | 0 | 0 | 100 | Uniqlo* (58%) |
| T.J. Maxx | Where Style Meets Savings | 0 | 0 | 0 | 50 | Uniqlo* (67%) |
| Victoria's Secret | A Body for Every Body | 0 | 0 | 0 | 100 | Universal Standard* (100%) |

\clearpage

# Appendix B. The ideas {-}

Each idea stands after "one that" in the buyer's question. The ideas say the lines again as a buyer's wish. They are no statement about any company, and the study checked none of the claims. The last column only says whether a claim is of a kind that could be checked.

Table: Cars. The buyer's wish made from each line.

| Line of | First idea | Second idea | Can be checked |
|:-----------|:-----------------------------|:-----------------------------|:---|
| Acura | is put together with great exactness and goes fast | is quick and made to very fine tolerances | yes |
| Audi | is honest in how it's designed and built | puts sound technical work ahead of show | yes |
| BMW | is unmatched from behind the wheel | gives the person at the wheel more than any other | yes |
| Cadillac | all others around the globe are measured against | is the benchmark for everyone else | no |
| Chevrolet | feels like the soul of the country | stands for the whole nation | no |
| Dodge | is for bold people who hold nothing back | is for people who meet everything head-on | no |
| GMC | is good enough for people who depend on it for their job | meets the standard of those who do this for a living | yes |
| Honda | comes from people who turn big ambitions into real things | is built by a company that makes what others only imagine | no |
| Jaguar | is elegant, roomy and fast | has beauty, plenty of room and speed | yes |
| Jeep | can handle every terrain and every job | gets through whatever I take on, wherever I am | yes |
| Kia | turns out better than I'd expect | will astonish me | no |
| Lexus | comes from people who never stop chasing the flawless | gets every last detail right | no |
| Mercedes-Benz | comes from a maker that refuses second-rate work | accepts only top quality | no |
| Nissan | has new technology that thrills | is full of fresh ideas that get my pulse up | yes |

Table: Cars, continued. The buyer's wish made from each line.

| Line of | First idea | Second idea | Can be checked |
|:-----------|:-----------------------------|:-----------------------------|:---|
| Porsche | thrills from a standing start | goes from standing still to pure excitement in moments | yes |
| Toyota | makes me want to get out and explore | is made for seeing new spots | no |
| Volkswagen | is for people who love being at the wheel | is for those who'd rather steer than ride along | no |

Table: Fast food. The buyer's wish made from each line.

| Line of | First idea | Second idea | Can be checked |
|:-----------|:-----------------------------|:-----------------------------|:---|
| Auntie Anne's | makes its food flawlessly | gets what it sells just right | no |
| Burger King | makes it exactly as I ask | lets me decide what goes on it | yes |
| Carl's Jr. | is gloriously messy to eat | is so juicy that it drips down my chin | yes |
| Checkers/Rally's | is wildly tasty | has flavor that's out of this world | no |
| Chipotle | is principled about where its meat and vegetables come from | gets what it cooks from honest farms | yes |
| Church's Chicken | is good to pick up and have at my own table | I can take back with me for dinner | yes |
| Dairy Queen | has the flavor of joy | makes joy something I can put in my mouth | no |
| Del Taco | satisfies a monstrous hunger | fills up somebody with a huge appetite | no |
| Domino's | knows best how to bring food to my door | is the master of getting dinner to my house | yes |
| Five Guys | makes the finest food of its type | nobody beats at what it makes | no |
| Hardee's | puts me in a cheerful mood when I eat | nourishes my good mood | no |
| Jack in the Box | serves everything at every hour | feeds me whenever I get hungry | yes |
| Jimmy John's | is truly committed to bringing lunch to my door | doesn't fool around when it brings lunch to my office | yes |

Table: Fast food, continued. The buyer's wish made from each line.

| Line of | First idea | Second idea | Can be checked |
|:-----------|:-----------------------------|:-----------------------------|:---|
| KFC | is so tasty that nobody bothers with napkins | leaves people cleaning their hands with their tongues | no |
| McDonald's | I'll adore | simply makes me happy | no |
| Panera Bread | serves meals the right way | makes what I eat properly | no |
| Papa John's | is superior because of what goes into its food | wins because what it cooks with is of higher quality | yes |
| Pizza Hut | turns an ordinary meal into something special | does more than a merely good job | no |
| Qdoba | serves bold taste as well as size | is about strong taste, beyond the size of the portion | yes |
| Shake Shack | is absurdly tasty | is delicious beyond all reason | no |
| Starbucks | lets me change everything about my drink | makes my drink just how I like it | yes |
| Subway | uses ingredients prepared that same day | never serves anything that's been sitting around | yes |
| Taco Bell | is for people who want more out of every day | helps me enjoy each day to the full | no |
| Tim Hortons | never has anything stale | keeps making things through the day, so nothing gets old | yes |
| Wendy's | serves nothing that was ever kept on ice | gets what it cooks chilled and straight from the supplier | yes |

Table: Car insurance. The buyer's wish made from each line.

| Line of | First idea | Second idea | Can be checked |
|:-----------|:-----------------------------|:-----------------------------|:---|
| Allstate | will look after me well | I can trust to take care of me | no |
| Farmers Insurance | has long experience with everything that can go wrong | has been through it all and learned from it | yes |
| GEICO | is simple enough for anybody to use | takes no brains at all to sign up with | yes |
| Liberty Mutual | charges me just for the cover I use | lets me drop the parts that are no use to me and save | yes |
| Nationwide | is there when everything changes overnight | helps when something sudden happens to my family | no |
| State Farm | guards the things I care about | keeps safe what is dearest to me | no |
| USAA | cares about its own customers above profit | treats the people it serves as its top priority | yes |

Table: Hotels. The buyer's wish made from each line.

| Line of | First idea | Second idea | Can be checked |
|:-----------|:-----------------------------|:-----------------------------|:---|
| Hilton | makes a trip lead somewhere special | turns a journey into something bigger | no |
| Hyatt | lets me feel fully present | helps me stay in the moment | no |
| Marriott | has points that bring more than I could dream of | gives loyal guests perks they'd never expect | yes |
| Motel 6 | expects me, however late I arrive | has somebody waiting up for me at night | yes |

Table: Airlines. The buyer's wish made from each line.

| Line of | First idea | Second idea | Can be checked |
|:-----------|:-----------------------------|:-----------------------------|:---|
| American Airlines | makes being up there feel extraordinary | offers an experience above the clouds that stands out | no |
| Delta | has people who clearly enjoy their work up there | has a crew whose joy in the job is plain to see | no |
| Southwest | has cheap tickets and no surprise fees | is open about its prices and keeps them down | yes |
| United | has warm, kind people on board | has a crew that makes everyone feel welcome | yes |

Table: Clothing stores. The buyer's wish made from each line.

| Line of | First idea | Second idea | Can be checked |
|:-----------|:-----------------------------|:-----------------------------|:---|
| Abercrombie & Fitch | is relaxed and still feels expensive | is laid-back with a high-end touch | yes |
| Burlington | has looks for all sorts of people | has something for all tastes and sizes | yes |
| JCPenney | treats an ordinary Tuesday as important | thinks that daily life deserves care | no |
| T.J. Maxx | has good looks at low prices | lets me look sharp and keep money in my pocket | yes |
| Victoria's Secret | has something for all shapes | fits every kind of figure | yes |

Table: Spirits. The buyer's wish made from each line.

| Line of | First idea | Second idea | Can be checked |
|:-----------|:-----------------------------|:-----------------------------|:---|
| Bacardi | is for people with a big appetite for adventure who know when to stop | goes with a full existence and a sense of measure | no |
| Bombay Sapphire | is worth more than money | feels like serving a treasure | no |
| Grey Goose | is for people who go past their limits | is for those who want to soar higher than the rest | no |
| Hendrick's | is really odd compared with others of its type | is peculiar and proud of it | yes |
| Hennessy | is for people who keep pushing | is for people who are always after more | no |
| Jack Daniel's | suits a moment that matters | helps me give an evening some weight | no |
| Jameson | is for people who aren't afraid | stands for courage | no |
| Patrón | is flawless without any fuss | is ideal and has nothing added for show | no |
| Rémy Martin | is for people who reach the top together | celebrates great work done with others | no |

Table: Clothing brands. The buyer's wish made from each line.

| Line of | First idea | Second idea | Can be checked |
|:-----------|:-----------------------------|:-----------------------------|:---|
| Columbia | is proven to take a beating | has been put through hard trials before I buy it | yes |
| Crocs | accepts me just like this | welcomes everyone without asking them to change | no |
| Levi's | was the first of its type and suits one-of-a-kind characters | was there before everyone else and is for those who follow nobody | yes |
| Nike | gets people to stop hesitating | is for people who quit making excuses | no |
| Ralph Lauren | shows what hard work can achieve in this country | stands for making it from nothing here in the States | no |
| Under Armour | is for people who defend their home ground | stands for guarding your own turf | no |

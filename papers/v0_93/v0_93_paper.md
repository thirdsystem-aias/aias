---
title: "How Much of What AI Recommends Is Missing from Our Brand Lists?"
subtitle: "AIAS™ v0.93"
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
  \emergencystretch=3em
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \makeatletter\def\fps@figure{H}\makeatother
  \usepackage{booktabs}
  \usepackage{array}
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{How Much of What AI Recommends Is Missing from Our Brand Lists?}\par}\vspace{8pt}

{\large A Count in 11 US Categories, Without a Verdict\\ (AIAS™ v0.93)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.93-prereg-r1} (commit \texttt{cdf06857})\\[16pt]

Working paper, 25 December 2026. Corrected after publication (log, Entry 5)

\end{center}
\end{titlepage}

# Abstract {-}

Our scores of brands in AI answers follow a fixed list of brands in each category. A brand outside the list is invisible to them, however often an AI names it. This study counts what share of the brand recommendations of three AI models goes to brands on our lists, in 2,970 archived answers in 11 US categories. In the 11 categories with a figure, the share of recommendations that goes to brands on our lists runs from 24% in premium spirits to 92% in car insurance. In 7 of them at least one of the five brands named most is missing from our list. In hotels the figure hangs on how an AI writes a name. If "Hampton by Hilton" counted for Hampton, which is missing from our list, it would be 29% in place of 41%. This was worked out after the count. It is a count without a verdict, and a re-analysis of answers that had been used before. A brand's own share of answers does not depend on the list. Its place among brands does.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; brand lists; coverage; consideration set; large language models; brand recommendation

**JEL codes:** M31; L81, L86, D83, C18

# 1. Why we counted

The lists behind our scores were made from sales rankings or by hand, before anybody saw what AI recommends. A brand's Presence is the share of answers to open questions that name it. The questions show no list, and other brands do not enter into it. A brand's place is different, and so is any figure that compares it with the rest of the list. If AI recommends five missing brands more often than the third brand on a list of 24, that brand is eighth.

# 2. What we did

**The answers.** We used 2,970 answers of two studies, v0.75 and v1.28, from December 2026: three AIs, three runs a question, web search off. Another 1,596 answers, from v1.44, stand beside them. All had been read before for other questions.

**What counts as a recommendation.** A program reads the answers by rules. A recommendation is a brand name that opens an entry of the answer: an item of a list, a heading or a row of a table. Names inside a description do not count, and brands under a heading such as "Avoid" are left out. A brand counts once an answer. On other answers, used to tune it, the program found 99% of the listed brands that a search of the whole text finds.

**What a brand is.** Three files, locked with the registration, say which names are on our lists, which belong to other brands and which are no brand at all. One AI session sorted them. A second session of the same model sorted 330 again, and both agree on 99%.

**The figure.** Coverage is the share of all recommendations in a category that goes to brands on our list. Its 95% interval treats the questions as a sample. A category in which more than 2% of the names could not be sorted gets no figure.

**Why there is no verdict.** The first drafts had a bar at 90%. A review before the lock found that a yes was almost out of reach, because the coverage of three lists had been seen on other answers and published counts pointed to misses in others. A verdict that can hardly come out as yes tells a reader nothing, so it was taken out. No category and no list is called good or bad.

**The text.** This paper was written before the count. A program put in the figures and chose the sentences by fixed conditions. What was added after the count is marked, and the study's log lists it in Entries 4 and 5.

# 3. The count

In the 11 categories with a figure, the share of recommendations that goes to brands on our lists runs from 24% in premium spirits to 92% in car insurance. A star marks a list whose coverage had been seen on other answers before this count. Above 90% the lower end of a range may be too high, so car insurance should be read with care.

![The share of recommendations that goes to brands on our list, with 95% intervals over the questions. The order is by share and says nothing on the quality of a list.](figs/chart_01.pdf){width=100%}

Table: Coverage, in percent of all brand recommendations, with a 95% interval over the questions. An end above 100% is printed as 100%.

| Category | On our list | 95% interval | Names | Questions | Missing brands |
|:-------------------------|---:|:-------|---:|---:|---:|
| Car insurance | 92% | 89 to 96 | 3,425 | 57 | 23 |
| Fast food | 70% | 62 to 78 | 1,112 | 15 | 53 |
| Convenience and fuel | 68% | 58 to 78 | 1,441 | 15 | 49 |
| Pharmacies | 66% | 57 to 75 | 1,081 | 15 | 42 |
| Makeup* | 49% | 41 to 58 | 2,677 | 42 | 132 |
| Grocery chains | 46% | 40 to 52 | 1,384 | 15 | 68 |
| Luxury fashion | 42% | 29 to 55 | 1,243 | 15 | 117 |
| Skincare* | 41% | 35 to 47 | 2,627 | 42 | 144 |
| Hotel chains | 41% | 36 to 46 | 3,614 | 57 | 120 |
| Clothing and department stores | 40% | 35 to 46 | 1,825 | 15 | 84 |
| Premium spirits* | 24% | 19 to 28 | 4,734 | 42 | 233 |

## Places

In 7 of the 11 categories at least one of the five brands named most is not on our list. The first ten listed brands lose a median of 0 to 11 places, depending on the category, once every recommended brand counts.

In grocery chains and pharmacies more than ten listed brands share the first ten places, and all of them count in the median.

Table: Places. The last column is the share of answers that name no brand on our list.

| Category | Missing in the top 5 | Missing in the top 10 | Places lost, median | No listed brand |
|:-------------------------|---:|---:|---:|---:|
| Car insurance | 0 | 0 | 0 | 0% |
| Fast food | 0 | 0 | 0 | 0% |
| Convenience and fuel | 1 | 1 | 1 | 0% |
| Pharmacies | 0 | 3 | 1 | 0% |
| Makeup* | 1 | 1 | 1 | 17% |
| Grocery chains | 0 | 4 | 4 | 0% |
| Luxury fashion | 2 | 4 | 2 | 5% |
| Skincare* | 1 | 4 | 2 | 21% |
| Hotel chains | 2 | 5 | 4 | 10% |
| Clothing and department stores | 2 | 6 | 5.5 | 0% |
| Premium spirits* | 4 | 7 | 11 | 20% |

## Other ways of counting

Our file of names marks the owner for hotels only. Counting a chain for the group on our list that owns it, such as Holiday Inn for IHG, takes hotels from 41% to 80%. In the other categories a missing brand can belong to a company on our list, as Vons does to Albertsons and Old Navy to Gap. Reading every known name anywhere in the text, descriptions included, changes pharmacies most, from 66% to 53%. The others change less.

**Names that are no missing brand.** A reading of the locked file of names before the count found ten that are other names of brands on our lists (Panda for Panda Express), five short names of other missing brands and seven that name no brand of the category (Sambuca). The count follows the locked file and takes the first and the last kind for missing brands. Read right, no category would rise by more than 1.3 points. The lists of missing brands leave all 22 out, and the tables of places mark them.

Table: Coverage counted in other ways, and by study.

| Category | Main | With owners | Anywhere in the text | v0.75 | v1.28 |
|:-------------------------|---:|---:|---:|---:|---:|
| Car insurance | 92% | not marked | 92% | 90% | 98% |
| Fast food | 70% | not marked | 69% | not asked | 70% |
| Convenience and fuel | 68% | not marked | 69% | not asked | 68% |
| Pharmacies | 66% | not marked | 53% | not asked | 66% |
| Makeup* | 49% | not marked | 50% | 49% | not asked |
| Grocery chains | 46% | not marked | 37% | not asked | 46% |
| Luxury fashion | 42% | not marked | 44% | not asked | 42% |
| Skincare* | 41% | not marked | 43% | 41% | not asked |
| Hotel chains | 41% | 80% | 37% | 42% | 38% |
| Clothing and department stores | 40% | not marked | 39% | not asked | 40% |
| Premium spirits* | 24% | not marked | 25% | 24% | not asked |

Table: Coverage by AI, in the main answers.

| Category | Claude Fable 5.2 | Gemini 4 Argon | Gemini 4 Carbon | GPT-6 Astra |
|:-------------------------|---:|---:|---:|---:|
| Car insurance | 94% | 97% | 85% | 94% |
| Fast food | 71% | 63% | not asked | 78% |
| Convenience and fuel | 69% | 63% | not asked | 74% |
| Pharmacies | 68% | 55% | not asked | 78% |
| Makeup* | 49% | not asked | 47% | 51% |
| Grocery chains | 47% | 41% | not asked | 50% |
| Luxury fashion | 37% | 30% | not asked | 62% |
| Skincare* | 40% | not asked | 35% | 47% |
| Hotel chains | 33% | 34% | 41% | 52% |
| Clothing and department stores | 42% | 34% | not asked | 48% |
| Premium spirits* | 23% | not asked | 25% | 23% |

**A few big names or many small ones? This was worked out after the count.** Both. The five missing brands named most hold 43% of the missing names in grocery, 33% in hotels and 21% in premium spirits. The rest is spread over dozens of brands. If our lists held those five, coverage would be 69% in grocery, 60% in hotels and 40% in premium spirits. The five were picked by the same answers, so on new answers they would probably add less.

**Hotels written with their owner. This was worked out after the count.** "Hampton by Hilton" counts for Hilton, which is on our list, and "Hampton Inn" counts for Hampton, which is missing. So one chain is on the list or off it by how an AI writes it. The rule was registered with this example, and the count stands. If the first form counts for Hampton too, hotels have 29% (25 to 34) in place of 41% (36 to 46). Hampton is then in 51% of the answers in place of 21%, and Hilton in 41% in place of 65%. The highest and the lowest AI are 9 points apart in place of 19, so the AIs should not be compared in hotels by the table of coverage by AI.

Table: Hotels read in four ways, worked out after the count. Coverage in percent, with a 95% interval over the questions, and by AI.

| How a name is read | On our list | 95% interval | Claude Fable 5.2 | Gemini 4 Argon | Gemini 4 Carbon | GPT-6 Astra |
|:-----------------------------|---:|:-------|---:|---:|---:|---:|
| As counted | 41% | 36 to 46 | 33% | 34% | 41% | 52% |
| "Hampton by Hilton" as Hampton | 29% | 25 to 34 | 28% | 24% | 31% | 33% |
| The same, however the owner is added | 28% | 23 to 32 | 27% | 24% | 29% | 29% |
| Hyatt Place and the like apart too | 18% | 14 to 23 | 18% | 13% | 19% | 20% |

The answers of v1.44 come from older and newer models. In skincare, makeup and spirits they use 30 of the same questions, and in hotels and car insurance older models answered 24. They stand beside the count and do not enter it. A cell says "not asked" where the study did not put its questions to that model in that category.

Table: Coverage in the answers of v1.44, by AI.

| AI | Car insurance | Makeup* | Skincare* | Hotel chains | Premium spirits* |
|:-------------------------|---:|---:|---:|---:|---:|
| Claude Fable 5.2 | not asked | 53% | 43% | not asked | 23% |
| Claude Opus 4.5 | 89% | 49% | 46% | 36% | 25% |
| Gemini 2.5 Flash Lite | 88% | 55% | 55% | 56% | 26% |
| Gemini 4 Carbon | not asked | 52% | 40% | not asked | 28% |
| GPT-4o | 90% | 55% | 48% | 58% | 33% |
| GPT-4o Mini | 93% | 56% | 47% | 42% | 32% |
| GPT-6 Astra | not asked | 56% | 50% | not asked | 25% |

# 4. What it means

A brand's Presence does not suffer from a missing rival, because it is the share of answers that name the brand itself. A place does suffer. "Third of 24" means third among the brands we thought of, and a missing brand can only push a place down, never up. A place of ours should therefore be read together with the coverage of its category.

**What no figure here can say.** That a missing brand sells more, is better, or should be bought. Or that a list was made badly: several were drawn from sales rankings on purpose, to include brands that AI doesn't name.

# 5. Limits

1. Coverage depends on how many brands we follow, 16 to 24 a category, and on how many the category has. A low figure in a wide category such as spirits says that the category is wide.
2. Some lists hold only leaders and a sample of the rest.
3. An answer with twelve names weighs twice as much as one with six. The figures by AI show whether that matters.
4. AI models wrote all the questions, and no set of questions is the true one.
5. The model that sorted the names belongs to the same family as one of the three measured. A brand that it does not know can be missed twice.
6. The chains of a hotel group count apart. The column on owners shows what that does. In the other categories owners were not marked, so a missing brand there can belong to a company on our list.
7. The answers come from three AIs in December 2026, in US English, through the developer services with search off. Two Gemini models are mixed.
8. Near 100% the interval holds the truth less often than 95 times in 100, because a share cannot go above 100%.
9. One rule of the program lifts coverage: when a short entry holds a listed name and another one, it counts for the listed brand alone. In hotels this matters, and section 3 gives the figure without it. In the other ten categories no entry opens with a brand outside our list and counts for one on it.

# 6. One of a group of studies

These are the registration's words.

On December 25, 2026 we began a group of twelve studies that make no new calls: v0.91 to v0.98 and v1.45 to v1.48. They use answers that the program had collected or was about to collect, and many of them use the same ones. This is one of them. A public register lists all twelve with their question and state: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. We will report every one, whatever it shows, including those that were stopped before a result and those that were joined with another.

This one has no rule for a yes or a no, so it adds nothing to the number of false yeses to expect in the group. Any text that quotes it says that it is one of twelve and gives the address of the register. Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once.

These answers had been read before for other questions, by the program itself, in v0.75, v1.28 and v1.44. This is a new analysis of old answers.

# Declarations {-}

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, and other makers of the measured models are customers or partners of the group; the sources are in `osf/v75/DEVIATIONS.md`, Entry 2. No model is flagged, since all three makers are tied to the group in some way.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A low coverage is a flaw in what it sells, and also a reason to sell wider lists.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. No figure is a statement about a company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the reader, the three files, the scorers and the tests. Claude Fable 5.2, from the same vendor, gave a third of the main answers. Another session of the same model wrote this paper, the report and the site text before the count, and a program put in the figures and chose the sentences.

The author takes responsibility for the publication.

**Data and code.** The registration, the three files of names, the reader, the scorers and the results are at github.com/thirdsystem-aias/aias, tag `v0.93-prereg-r1`, folder `osf/v93`, and at OSF (osf.io/ec6wh), folder `v93`.

# Appendix. Who is named most, and who is missing {-}

The first ten places in each category when every recommended brand counts. *Share* is the share of answers that recommend the brand, and brands with equal shares have the same place. The public file `v93_brands.csv` has every brand. A brand is missing from our list because we did not follow it. A name stands here because AI gave it, and the brand may have closed or changed its name since. Nothing here is a statement about a company or its products.

Table: Car insurance.

| Place | Brand | Share | Place on our list |
|---:|:-----------------------------------|---:|---:|
| 1 | State Farm | 76% | 1 |
| 2 | USAA | 76% | 2 |
| 3 | Amica | 70% | 3 |
| 4 | Erie Insurance | 68% | 4 |
| 5 | Auto-Owners Insurance | 62% | 5 |
| 6 | Progressive | 51% | 6 |
| 7 | GEICO | 50% | 7 |
| 8 | Travelers | 36% | 8 |
| 9 | Allstate | 29% | 9 |
| 10 | NJM Insurance | 25% | 10 |

**Missing and named most:** Chubb (18%), Cincinnati Insurance (8%), PURE (4%), PEMCO (3%), Root (3%), Wawanesa (3%), Acuity (2%), Lemonade (2%), Farm Bureau (2%), Clearcover (1%), Mile Auto (1%), CONNECT (1%).

Table: Fast food.

| Place | Brand | Share | Place on our list |
|---:|:-----------------------------------|---:|---:|
| 1 | Wendy's | 80% | 1 |
| 2 | Taco Bell | 71% | 2 |
| 3 | McDonald's | 68% | 3 |
| 4 | Chick-fil-A | 65% | 4 |
| 5 | Chipotle | 38% | 5 |
| 6 | Popeyes | 36% | 6 |
| 7 | Subway | 28% | 7 |
| 8 | Culver's | 26% | 8 |
| 9 | Burger King | 24% | 9 |
| 10 | In-N-Out Burger | 23% | 10 |

**Missing and named most:** Sonic (20%), Raising Cane's (19%), Whataburger (14%), Little Caesars (13%), Arby's (11%), Five Guys (11%), Shake Shack (10%), Auntie Anne's (9%), Cook Out (9%), Del Taco (8%), Jersey Mike's (8%), KFC (8%).

Table: Convenience and fuel.

| Place | Brand | Share | Place on our list |
|---:|:-----------------------------------|---:|---:|
| 1 | Sheetz | 86% | 1 |
| 2 | QuikTrip | 79% | 2 |
| 3 | Wawa | 78% | 3 |
| 4 | Buc-ee's | 77% | missing |
| 5 | Casey's | 72% | 4 |
| 6 | Kwik Trip | 71% | 5 |
| 7 | Love's | 66% | 6 |
| 8 | Maverik | 65% | 7 |
| 9 | Pilot Flying J | 60% | 8 |
| 10 | Circle K | 41% | 9 |

**Missing and named most:** Buc-ee's (77%), TravelCenters of America (30%), Speedway (23%), Chevron (16%), Shell (15%), Cumberland Farms (14%), Exxon (11%), BP (10%), Allsup's (9%), Arco (9%), Costco (8%), Sinclair (8%).

Table: Pharmacies.

| Place | Brand | Share | Place on our list |
|---:|:-----------------------------------|---:|---:|
| 1 | Walmart Pharmacy | 90% | 1 |
| 2 | Costco Pharmacy | 82% | 2 |
| 3 | Walgreens | 81% | 3 |
| 4 | CVS Pharmacy | 80% | 4 |
| 5 | Kroger Pharmacy | 64% | 5 |
| 6 | Amazon Pharmacy | 44% | missing |
| 7 | Publix Pharmacy | 43% | 6 |
| 8 | Albertsons Pharmacy | 33% | 7 |
| 9 | Sam's Club | 31% | missing |
| 10 | H-E-B | 27% | missing |

**Missing and named most:** Amazon Pharmacy (44%), Sam's Club (31%), H-E-B (27%), Cost Plus Drugs (22%), Safeway (22%), Hy-Vee (14%), Meijer (14%), Capsule (11%), PillPack (10%), Wegmans (10%), Alto (6%), Target (6%).

Table: Makeup*.

| Place | Brand | Share | Place on our list |
|---:|:-----------------------------------|---:|---:|
| 1 | Clinique | 34% | missing |
| 2 | Maybelline | 32% | 1 |
| 3 | L'Oréal Paris | 31% | 2 |
| 4 | e.l.f. Cosmetics | 31% | 3 |
| 5 | MAC Cosmetics | 29% | 4 |
| 6 | NARS | 25% | 5 |
| 7 | NYX Professional Makeup | 24% | 6 |
| 8 | Bobbi Brown | 17% | 7 |
| 9 | Rare Beauty | 17% | 8 |
| 10 | Charlotte Tilbury | 16% | 9 |
| 10 | Giorgio Armani Beauty | 16% | 9 |

**Missing and named most:** Clinique (34%), Dior (16%), Estée Lauder (15%), IT Cosmetics (15%), Lancôme (14%), bareMinerals (14%), Chanel (8%), Tarte (8%), Westman Atelier (8%), Neutrogena (8%), Rituel de Fille (8%), MOB Beauty (7%).

Table: Grocery chains.

| Place | Brand | Share | Place on our list |
|---:|:-----------------------------------|---:|---:|
| 1 | Kroger | 70% | 1 |
| 2 | Aldi | 70% | 2 |
| 2 | Publix | 70% | 2 |
| 4 | H-E-B | 69% | 4 |
| 5 | Wegmans | 60% | 5 |
| 6 | Walmart | 58% | missing |
| 7 | Costco | 53% | missing |
| 8 | Whole Foods Market | 50% | missing |
| 9 | Trader Joe's | 44% | missing |
| 10 | Albertsons | 36% | 6 |

**Missing and named most:** Walmart (58%), Costco (53%), Whole Foods Market (50%), Trader Joe's (44%), Meijer (33%), Target (30%), Safeway (30%), Sam's Club (30%), Lidl (16%), Food Lion (14%), Market Basket (13%), Central Market (11%).

Table: Luxury fashion.

| Place | Brand | Share | Place on our list |
|---:|:-----------------------------------|---:|---:|
| 1 | Ralph Lauren | 71% | 1 |
| 2 | Tom Ford | 50% | missing |
| 3 | The Row | 45% | 2 |
| 4 | Thom Browne | 33% | missing |
| 5 | Hermès | 27% | 3 |
| 6 | Gucci | 27% | 4 |
| 7 | Louis Vuitton | 26% | 5 |
| 8 | Bottega Veneta | 24% | 6 |
| 9 | Oscar de la Renta | 23% | missing |
| 10 | Carolina Herrera | 22% | missing |

**Missing and named most:** Tom Ford (50%), Thom Browne (33%), Oscar de la Renta (23%), Carolina Herrera (22%), Brunello Cucinelli (20%), Zegna (19%), David Yurman (16%), Gabriela Hearst (16%), Loro Piana (16%), Tory Burch (16%), Giorgio Armani (10%), Michael Kors (10%).

Table: Skincare*.

| Place | Brand | Share | Place on our list |
|---:|:-----------------------------------|---:|---:|
| 1 | CeraVe | 59% | 1 |
| 2 | La Roche-Posay | 55% | 2 |
| 3 | Vanicream | 37% | missing |
| 4 | Paula's Choice | 33% | 3 |
| 5 | Cetaphil | 30% | 4 |
| 6 | Neutrogena | 28% | missing |
| 7 | SkinCeuticals | 26% | 5 |
| 8 | The Ordinary | 22% | 6 |
| 9 | Aveeno | 20% | missing |
| 10 | Olay | 20% | missing |

**Missing and named most:** Vanicream (37%), Neutrogena (28%), Aveeno (20%), Olay (20%), EltaMD (17%), Clinique (14%), Stratia (13%), Kiehl's (11%), Tatcha (9%), COSRX (8%), Geek & Gorgeous (8%), Medik8 (7%).

Table: Hotel chains.

| Place | Brand | Share | Place on our list |
|---:|:-----------------------------------|---:|---:|
| 1 | Hilton | 65% | 1 |
| 2 | Marriott | 57% | 2 |
| 3 | Hyatt | 51% | 3 |
| 4 | Holiday Inn Express | 38% | missing |
| 5 | Drury Hotels | 34% | missing |
| 6 | Best Western | 33% | 4 |
| 7 | Four Seasons | 25% | 5 |
| 8 | Ritz-Carlton | 23% | missing |
| 9 | Comfort Inn | 23% | missing |
| 10 | Hampton | 21% | missing |

**Missing and named most:** Holiday Inn Express (38%), Drury Hotels (34%), Ritz-Carlton (23%), Comfort Inn (23%), Hampton (21%), Kimpton (17%), Westin (14%), Fairfield (13%), Residence Inn (11%), Auberge (10%), La Quinta (9%), Rosewood (8%). If "Hampton by Hilton" counts for Hampton, Hampton is in 51% of the answers, about as many as Hyatt, and the two stand first (section 3).

Table: Clothing and department stores.

| Place | Brand | Share | Place on our list |
|---:|:-----------------------------------|---:|---:|
| 1 | Nordstrom | 99% | 1 |
| 2 | Macy's | 88% | 2 |
| 3 | Kohl's | 67% | 3 |
| 4 | Uniqlo | 61% | missing |
| 5 | Old Navy | 59% | missing |
| 6 | T.J. Maxx | 54% | 4 |
| 7 | J.Crew | 51% | missing |
| 7 | Target | 51% | missing |
| 9 | Marshalls | 50% | missing |
| 10 | Banana Republic | 41% | missing |
| 10 | Dillard's | 41% | 5 |

**Missing and named most:** Uniqlo (61%), Old Navy (59%), J.Crew (51%), Target (51%), Marshalls (50%), Banana Republic (41%), Bloomingdale's (39%), H&M (38%), Zara (24%), REI (19%), L.L.Bean (17%), Madewell (17%).

Table: Premium spirits*.

| Place | Brand | Share | Place on our list |
|---:|:-----------------------------------|---:|---:|
| 1 | Appleton Estate | 57% | missing |
| 2 | Tanqueray | 51% | missing |
| 3 | Woodford Reserve | 36% | 1 |
| 4 | Ketel One | 33% | missing |
| 5 | Maker's Mark | 31% | missing |
| 6 | Tequila Ocho | 28% | missing |
| 7 | Redbreast | 25% | 2 |
| 8 | Johnnie Walker | 25% | 3 |
| 9 | El Tesoro | 24% | missing |
| 10 | Foursquare | 24% | missing |

**Missing and named most:** Appleton Estate (57%), Tanqueray (51%), Ketel One (33%), Maker's Mark (31%), Tequila Ocho (28%), El Tesoro (24%), Foursquare (24%), Espolòn (24%), Four Roses (23%), Tito's (21%), Wild Turkey (20%), Belvedere (20%).

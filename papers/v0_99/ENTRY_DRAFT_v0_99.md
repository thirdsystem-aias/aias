## Entry [N] (December 25, 2026, before the lock and before any answer): the texts for every ending

**DRAFT for `osf/v99/DEVIATIONS.md`. It isn't entered yet. It holds only if it's committed and public before the score. If it goes out after the lock, the heading gives that day.**

**What.** The paper, the report for brand managers, the site entry and the charts were written for every ending of §6: yes, no because of the order, no because of the shares, no because of both, undetermined, and too few categories. Each comes with every answer to the second and the third question. A short note covers a study that is never run. Programs take the figures from `v99_verdicts.json` and the other files of the locked scorer, and choose the sentences by fixed conditions. They score nothing. No model had been asked anything for this study when they were written.

**The registered sentences** come from the scorer and appear word for word in the paper, the report and the site entry.

**Whose words.** Every text calls the words of people what they are: searches that US shoppers typed into Amazon's search box. Title, short line, report, site entry and paper all name Amazon, and each carries the registered sentence that nobody in the file asked an AI. A test reads every sentence that has the words of shoppers in it and asks for Amazon there. Another reads every sentence that puts people and asking an AI together, and passes it only if it says that this study doesn't show it.

**Where the texts say more than §6.** None of it changes a rule, a figure or a label.

1. *If the answer hangs on a part,* the texts name the part: a model, the three most named brands, or the brands that only the Amazon searches brought in. The registration asks for this, and the wording is fixed here.
2. *After a NO* they repeat from §1 that neither list is shown to be wrong. *After a YES* they repeat from §5 that it means roughly, with the share of made-up studies that got a yes although the lists differed (gaps of 0.05 and of 0.03, for the size that was locked).
3. *v0.75's margin.* The paper prints the share of brands inside it beside the share with shuffled brands. If the two are within 10 points it says that this says nothing for the margin.
4. *Brands.* No text names a brand from the answers. The shares of all brands are in the public files.
5. *Missing categories.* If some are left out, the texts name them and say that the questions were to be asked in all of them.
6. *One sentence more in the paper's Declarations:* the group of the author's employer has also invested in, or works with, makers of the models. The registration points to v0.80's for that.

**Advice.** The report prints the registered sentences for a brand manager and on our own use, word for word, with the one to take away in bold. It adds that "shoppers' words" are the searches on Amazon, and which questions our own use is about. The site entry repeats the row. A program reads the sentences from the registration, and a test compares the two. After too few answers it says that there's no advice.

**What can still change.** v0.80's score fixes the brands and whether there are six or eight categories. The texts count categories, searches and calls from the study's own files, and they were tested with both sizes.

**Tests.** 11 made-up results with eight categories and the same 11 with six, scored by the study's own scorer, cover every ending. For each one a program built the paper's text, the report and the site entry, and checked that they carry the registered sentences and the limits, name no employer outside the paper's Declarations, and hold none of a list of phrases that would claim too much. Samples of the pages were looked at. The session of Claude Opus 5.6 that wrote the texts also wrote the tests. Another session of the same model then read every sentence against every result that can lead to it, and corrected the texts. No person has checked them.

**After Entry 2b.** The study doesn't ask the 52 further searches any more, so the paper doesn't speak of them. It prints the typical move between kinds of question beside the one between repeats, with the three registered weaknesses, and says that Gemini was asked by single calls, as in v0.80.

**Changes later.** Before the score, a correction is a dated entry like this one, with new sums. After the score only layout, grammar, dates and links may change, and a sentence on something that happened during the calls goes into the paper's section on the order of events from such an entry. The report and the site entry appear with the paper or after it, because §8 allows no early use.

**SHA-256 of the files**

```
7a2046e5fe5c40606bfe1bbbbce457c901a392a3028fed58e289156b5610180a  papers/v0_99/values_v0_99.py
1deb514c72e4e6dcaea3e992e4f6ce003da850ceed70693628d5a5ac22cbe642  papers/v0_99/texts_v0_99.py
76f10e253e1f1d523a999375a60a1e040232f182192d088c464a2dd462f76a49  papers/v0_99/fill_v0_99.py
1d2b07efdd14ba7471e59de0d75fcb643b55203d98cdf7925558f028397c3d7c  papers/v0_99/v0_99_paper_template.md
0825c434572f5c782e97ebf49da950d9cfd34e26bb7e0b5a3bca5a37c8c127a0  papers/v0_99/tables_as_tabular.lua
4be223712f0337b4beb55c5469ef3e4fc7da5aaa117fb1711904394ba3cb6d94  papers/v0_99/make_texts_v0_99.sh
ef7b93c56a5b4500b2589d1cb7d5c1b80dc474ddefbd6595d1314c7e14f9d0f0  papers/v0_99/madeup_v0_99.py
ae23d6166a674ed2418b118d2ab797831dca0b36bbdc389d1c675965d58ca75f  papers/v0_99/test_texts_v0_99.py
22612898908ea409b00168ed2a567285e3665f69a8904cd69c623257ba4d0f47  reports/build_brief_v0_99.py
f2374e750eba895e3af7e07c1d708818fc8daad18d72a942eea4323f4d16dfcc  scripts/build_charts_v0_99.py
bf35aa1aab2e2a15d3cedf7aee1a943b4aae9840e7d74c57ed7ef966c4c30e1d  scripts/build_paper_v0_99.py
916c2d42e8fa65751f1413f2e6041f5977313441fc672ae813cf8e437cf3dd86  scripts/site_v0_99.py
```

**Effect on the questions, the rules, the labels and the scorers:** none.

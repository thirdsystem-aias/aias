## Entry 3 (after the score, December 25, 2026): one row beside the test, and corrections to the texts

**Why.** The study was scored on December 25, 2026 (commit 1379f2d1), and the texts of Entry 2 were filled from `v146_verdict.json`. Another session of the same AI model then worked out the figures again from the public answers with a program of its own. The main figure, its interval, the eight categories, the pairs told apart and ten of the eleven variations agree to nine decimals. So do six of the seven ways of counting in the services. The seventh, the odds, wasn't worked out again. One variation doesn't agree with the text of the registration.

**One row isn't what the registration describes.** Section 4 asks for the result "with every brand named at least once". The scorers' row `brands from 0%` holds every brand of the lists, because a floor of zero lets a share of zero in. Of 156 brands, 26 were in no answer. All three scorers read it that way, so their agreement couldn't show it. By the words of the registration the row is:

| | Figure | Pairs, plain share | Pairs, share of mentions |
|---|---|---|---|
| As scored, all 156 brands | 0.8803 (0.7343 to 1.0555) | 64.9% | 64.2% |
| Brands named at least once, 130 | 0.8796 (0.7324 to 1.0564) | 64.4% | 63.4% |

Both round to 0.88 (0.73 to 1.06). The row has no verdict. The paper now calls the scored row what it is and gives the other figure beside it. `posthoc/named_v1_46.py` works it out with the scorer's own functions. The scorer's file stays as it is.

**Two roundings in the registration.** Section 6 prints 0.91 for line 2 and 28 for line 9. The file `power_v1_46.json` has 0.9155 and 28.5, and the paper prints 0.92 and 29. The caption now says so.

**Corrections to the texts.** No sentence on what the result means is stronger than before.
1. *Which average.* The average moves of 0.50 and 0.44 are geometric means. The paper said "on average", and a reader who averages the table gets 0.54 and 0.47.
2. *Seven of eight.* The share of mentions moves less in seven of the eight categories, and by 10% or more in only three. The paper and the brief now say both.
3. *The third scorer.* The paper said that it was written from the registration alone. It now adds that it read one word in another way and was corrected before the lock (Entry 1).
4. *Grammar.* "In 1 of them" is "in one of them".
5. *Site.* The entry no longer lists the categories as industries, because the site gives none for studies of method.
6. The texts point to this entry.

**SHA-256 of the files that changed or are new**

```
be63ab8e7ededf92b9790b4d4133455e9f7ae96b50dedb388a208d6d137cfeab  papers/v1_46/test_texts_v1_46.py
047180cf3bb135c705b38881f22b1384bad6a002a71c6c0cd8c34be5e58355aa  papers/v1_46/texts_v1_46.py
69ae585270321c96290dfdc8ce0cfc52e6af3b5405d36b280773d01153a297c9  papers/v1_46/v1_46_paper_template.md
b37faf2662ee0d12771184044c9962089ea3ed9303778135c9472ce9f99f49ff  papers/v1_46/values_v1_46.py
2fb74e4816535af6f4812c858f786056e5f16fb9c9953a7e584bd9d339046530  reports/brief_v1_46_content.py
2080ee13019857ff18981447e93777d6282a9bc90b01358518fe05dd34cd67d6  scripts/site_v1_46.py
7befabcef5d32ef67f356f2fe122fd1f780d92d9e167392592f3062d0694dc19  osf/methodology/v1_46/posthoc/named_v1_46.py
d7eef89e45849ae323e9c0eb91de7273325480cd4544b24ec1e8e6223bb8cc0c  osf/methodology/v1_46/posthoc/named_v1_46.json
```

The other files of Entry 2 are as they were.

**Effect on the question, the data, the rules, the scorers and the word:** none.

# Short brand names, recount of December 25, 2026

Our software looked for each brand's full name, so an answer that said only "MAC" added nothing for MAC Cosmetics. We read the stored answers of v0.19 to v0.23, of their repeats and of the rounds on newer models again.

- `added_mentions.csv`: every mention that was missed, with the words around it.
- `values_before_and_after.json`: the values of the papers that use these answers, before and after.

A bare "L'Oréal" isn't counted, because the parent group has the same name. "Dior" and "Tom Ford" count where the answer names them as a brand of the category. The reading was done twice, by separate programs written with AI assistance, and the added words were read in their context. No person checked them. No model was called for this.

- `second_readings.json`: twelve tests of v0.62, v0.64, v0.65, v1.14, v1.22, v1.26 and v1.29 that read differently with short names.

One rule holds for all: a count made after the result never replaces a registered verdict, whichever way it goes. The registered verdicts stand, and the second reading is printed beside them. v1.22's HB3 goes from no verdict to CONFIRMED (0.545, with exactly the 30 brands it needs), and two checks of v1.26 on the newest models become MARGINAL (0.340 and 0.426).

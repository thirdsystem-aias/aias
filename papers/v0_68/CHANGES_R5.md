# Changes from draft r4 (commit `129ad547`) to draft r5, December 24, 2026

A fresh reading by a session of Claude (Opus 5.6) that had written none of the papers. It computed the figures again from the raw answers. No verdict and no registered figure changes. No person has checked it.

**1. v0_68_paper_draft.md. Why:** the new draft.

*Before:*

> DRAFT r4, 24 December 2026.

*After:*

> DRAFT r5, 24 December 2026.

**2. v0_68_paper_draft.md. Why:** the comparison with shuffled names tests how evenly a brand is named. It does not test which model names it, and a direct test finds a weak trace of that.

*Before:*

> so there is no sign that the pattern of which model names which brand carried over.

*After:*

> so there is no sign that evenness itself carried over.

**3. v0_68_paper_draft.md. Why:** the same.

*Before:*

> The data therefore give no sign that the pattern of which model names which brand carried over.

*After:*

> The data therefore give no sign that how evenly a brand is named carried over beyond the questions.

**4. v0_68_paper_draft.md. Why:** the direct test (`posthoc_vendor_v0_68.py`).

*Before:*

> **A change inside one generation.**

*After:*

> **Which vendor's model favors a brand.** Evenness does not say which model names a brand more than the others do. For each brand, take a model's naming rate less the mean of its set, and less the model's own mean in the category. Between the older and the newest model of the same vendor these values correlate at 0.28 (0.06 to 0.47) over the 51 brands. Paired across vendors, they average −0.06. When the same models are asked again, half of the runs against the other half, the figure is 0.92 or more. With GPT-4o mini in the seat of GPT-4o it is 0.19 (−0.04 to 0.41). A weak trace of each vendor's leanings may therefore outlive the change, and most of the pattern does not.
>
> **A change inside one generation.**

**5. v0_68_paper_draft.md. Why:** the same.

*Before:*

> The score rests on which of the models name a brand, and nothing here shows that this pattern outlives a change of models (Section 3.2).

*After:*

> The score rests on how evenly the models name a brand, and nothing here shows that this evenness outlives a change of models (Section 3.2). Of which model favors which brand, only a weak trace may remain (Section 3.7).

**6. v0_68_paper_draft.md. Why:** the closest figures in print, read in the abstract of the preprint.

*Before:*

> Brand order agreed less between the versions than between two runs of one version.

*After:*

> Brand order agreed less between the versions than between two runs of one version (Kendall's tau-b of 0.78 against 0.90).

**7. v0_68_paper_draft.md. Why:** a reader of the Declarations should find the brands in the paper.

*Before:*

> names four more brands with an agency tie. It gives

*After:*

> names four more brands with an agency tie, which the Appendix marks. It gives

**8. v0_68_paper_draft.md. Why:** the public folder holds them (read on December 24, 2026).

*Before:*

> The registration is also at OSF (osf.io/ec6wh), in `v68/`.

*After:*

> The registration, the answers and the results are also at OSF (osf.io/ec6wh), in `v68/`.

**9. v0_68_paper_draft.md. Why:** who did the work of this draft.

*Before:*

> read the paper again as a critic. No person checked the code.

*After:*

> read the paper again as a critic. A last session, which had written none of the paper, computed the figures again from the raw answers with its own reader and corrected this draft. No person checked the code.

**10. v0_68_supplement_draft.md. Why:** the new draft.

*Before:*

> DRAFT r4, 24 December 2026.

*After:*

> DRAFT r5, 24 December 2026.

**11. v0_68_supplement_draft.md. Why:** the new script.

*Before:*

> It also gives the registered figures for H1 and H5 again.

*After:*

> It also gives the registered figures for H1 and H5 again. The figures on which vendor's model favors a brand come from `posthoc_vendor_v0_68.py`.

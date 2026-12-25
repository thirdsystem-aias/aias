"""Made-up answers with made-up brands, written before the reader met a real answer. python3 -B test_read_v0_93.py"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import read_v0_93 as R

LISTED = [("Alba", "Alba"), ("Alba", "Alba Labs"), ("Borel", "Borel"), ("Cirrus & Finch", "Cirrus & Finch"), ("e.d.a. Beauty", "e.d.a."), ("Domaine Étoile", "Domaine Étoile"), ("St. Orrin", "St. Orrin")]
OTHERS = [("Kestrel", "Kestrel"), ("Lumo", "Lumo"), ("Old Pine", "Old Pine"), ("Mott and Vale", "Mott and Vale"), ("Quill Inn", "Quill Inn")]
NO = ["Best Overall", "Bourbon", "Budget", "Why buy", "Tips"]
NM = R.Names(LISTED, OTHERS, NO)


class Reader(unittest.TestCase):
    def same(self, text, listed, others, unknown=(), how=None):
        a, b, x, h = R.recommended(text, NM)
        self.assertEqual((sorted(a), sorted(b), sorted(x)), (sorted(listed), sorted(others), sorted(unknown)), text)
        if how:
            self.assertEqual(h, how)

    def test_bullets_with_colon_dash_and_bold(self):
        self.same("Some brands:\n\n- **Alba**: gentle.\n- **Kestrel** \u2014 cheap, like Borel.\n- **Lumo** - fine\n* Borel \u2013 good", ["Alba", "Borel"], ["Kestrel", "Lumo"], how="entries")

    def test_numbers_and_children(self):
        self.same("**1. Alba**\nA favorite.\n* *Standouts:* Lumo Cream, Kestrel Wash\n* **Why buy:** Borel owns it\n\n**2. Kestrel**\n* **Models:** X", ["Alba"], ["Kestrel"])
        self.same("1. **Alba Night Cream** \u2013 rich\n   - Lumo is close\n2. Kestrel", ["Alba"], ["Kestrel"])

    def test_headings(self):
        self.same("### 1. Alba (Best for dry skin)\n* **Why buy:** good\n### 2. Lumo & Kestrel: nice\ntext\n## Tips\n- Check the size first\n", ["Alba"], ["Lumo", "Kestrel"])

    def test_heading_that_is_no_brand(self):
        self.same("**Bourbon**\n- **Old Pine**: warm\n- **Borel** or **Kestrel**: fine\n\n**Budget**\n- Lumo", ["Borel"], ["Old Pine", "Kestrel", "Lumo"])

    def test_two_or_three_in_a_line(self):
        self.same("- **Alba**, **Borel** or **Lumo**: all good\n- **Cirrus & Finch**: ok\n- Mott and Vale: ok", ["Alba", "Borel", "Cirrus & Finch"], ["Lumo", "Mott and Vale"])
        self.same("- Alba / Kestrel (same owner)", ["Alba"], ["Kestrel"])

    def test_label_then_names(self):
        self.same("- **Bourbon:** Old Pine, Kestrel, and Alba. Lumo is another idea.\n- **Best Overall:** Borel", ["Alba", "Borel"], ["Old Pine", "Kestrel"])
        self.same("- **Budget** \u2014 **Lumo** and **Alba** are cheap", ["Alba"], ["Lumo"])

    def test_product_counts_for_brand(self):
        self.same("- Alba Hydrating Wash\n- Old Pine 12 Year\n- Quill Inn Suites by Borel", ["Alba", "Borel"], ["Old Pine"])

    def test_table(self):
        self.same("| Brand | Why |\n|---|---|\n| **Alba** | gentle |\n| Kestrel | like Borel |\n\n| Need | Pick |\n|:--|:--|\n| Budget | Lumo |", ["Alba"], ["Kestrel", "Lumo"])

    def test_accents_dots_and_apostrophes(self):
        self.same("- **Domaine Etoile**\n- **e.d.a. Beauty**\n- **St. Orrin**: gin. Old Pine is not here", ["Domaine Étoile", "e.d.a. Beauty", "St. Orrin"], [])
        self.same("- **Domaine \u00c9toile\u2019s range**", ["Domaine Étoile"], [])

    def test_avoid(self):
        self.same("- Alba: yes\n\n**Brands to avoid**\n- Kestrel\n- Lumo\n\n**Budget**\n- Old Pine", ["Alba"], ["Old Pine"])

    def test_no_entries(self):
        self.same("I'd start with **Alba** and **Kestrel**. Borel is another.", ["Alba"], ["Kestrel"], how="bold")
        self.same("I'd start with Alba, then Kestrel, and alba again.", ["Alba"], ["Kestrel"], how="text")
        self.same("It depends on you. What is your budget?", [], [])

    def test_unknown_is_kept(self):
        self.same("- **Zorbel**: new\n- **Alba**: old\n- Check the label first\n- **Look for seals**: yes", ["Alba"], [], ["Zorbel"])

    def test_clauses_after_a_label(self):
        """Added after the strings were seen: advice in running words doesn't make a brand"""
        nm = R.Names(LISTED + [("Farland", "Farland")], OTHERS + [("On The Hill", "On The Hill"), ("Plain", "Plain")], NO, exact=["Plain"], cased=["Farland"])
        for text, want in (("- Borel\n- **Tips:** drink it on the hill, or call companies like Alba", (["Borel"], [])), ("- **Tips:** Kestrel is good, Alba has more", (["Alba"], ["Kestrel"])),
                           ("- Alba\n- Choose Kestrel\n- Made by Lumo\n- Farland farland\n- Plain talk\n- farland reach", (["Alba", "Farland"], ["Kestrel"]))):
            a, b, _, _ = R.recommended(text, nm)
            self.assertEqual((a, b), want, text)

    def test_once(self):
        self.same("People like Lumo.\n- Alba\n- Alba Labs\n- Kestrel\n- Kestrel Gold", ["Alba"], ["Kestrel"])

    def test_owner_is_no_recommendation(self):
        self.same("- Alba\n- Owned by Borel\n- Similar to Kestrel", ["Alba"], [])

    def test_order_of_the_files(self):
        """Added in the review: shuffled files give the same reading"""
        import random
        listed, others = LISTED + [("Zed", "Z-E-D"), ("Zed", "ZED")], OTHERS + [("Quill Inn Gold", "Quill Inn Gold")]
        for seed in range(20):
            a, b = listed[:], others[:]
            random.Random(seed).shuffle(a)
            random.Random(seed).shuffle(b)
            nm = R.Names(a, b, NO, cased=["Z-E-D", "ZED"])
            self.assertEqual([nm.one(s) for s in ("Look for Quill Inn Gold", "Try Z-E-D", "Try ZED", "Try zed")], [("Quill Inn Gold", False), ("Zed", True), ("Zed", True), None])


if __name__ == "__main__":
    unittest.main()

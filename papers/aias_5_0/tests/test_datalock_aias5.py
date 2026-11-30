"""Tests for the DRAFT AIAS 5.0 data lock (papers/aias_5_0/datalock_aias5.py) on SYNTHETIC outputs only.
Run: python3 papers/aias_5_0/tests/test_datalock_aias5.py"""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import datalock_aias5 as DL  # noqa: E402
import tokens_aias5 as T  # noqa: E402

SCORER = ROOT / "rehearsal/scripts/rehearse_scorer_aias5.py"
FACTS = json.loads((ROOT / "rehearsal/facts1_aias5_SYNTHETIC.json").read_text())


def outputs(case, *args):
    d = Path(tempfile.mkdtemp(prefix=f"dl5_{case}_"))
    subprocess.run([sys.executable, str(SCORER), case, str(d), "--perms", "50", *args], check=True,
                   capture_output=True)
    return d / "outputs"


class DataLock(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g5 = outputs("G5")

    def test_every_pending_key_but_the_build_facts(self):
        doc, rc = DL.lock(self.g5, FACTS, "/tmp/figs", True)
        self.assertEqual(rc, 0)
        missing = set(T.PENDING) - set(doc["values"]) - set(DL.UPDATE_KEYS)
        self.assertEqual(missing, set())
        self.assertTrue(doc["synthetic"])

    def test_real_run_refused_without_a_locked_prereg(self):
        with self.assertRaises(SystemExit):
            DL.lock(self.g5, FACTS, "/tmp/figs", False)

    def test_no_aias4_part_exits_4(self):
        self.assertEqual(DL.lock(outputs("N3"), FACTS, "/tmp/figs", True), (None, 4))

    def test_class_c_exits_3(self):
        self.assertEqual(DL.lock(outputs("G5", "--seed", "8", "--share", "5", "--t6-noise", "1.3"), FACTS,
                                 "/tmp/figs", True), (None, 3))

    def test_not_adopted_wording(self):
        rd = lambda n: json.loads((self.g5 / n).read_text())  # noqa: E731
        cal = copy.deepcopy(rd("aias_5_0_calibration.json"))
        cal["composite"]["verdict"] = "NOT ADOPTED"
        w = DL.wording(rd("aias_5_0_meta.json"), cal, rd("aias_5_0_dissociation.json"),
                       rd("t6_stability_SYNTHETIC.json"), rd("v43_stage2_SYNTHETIC.json"), "A")
        self.assertTrue(w["CAL_COMPOSITE_SENTENCE"].startswith("No combined score passed"))

    def test_four_score_branch_says_no_new_part(self):
        doc, _ = DL.lock(outputs("F4"), FACTS, "/tmp/figs", True)
        self.assertEqual(doc["values"]["PART4_NAME"], "Sentiment")
        self.assertFalse(doc["flags"]["PART5_PRESENT"])
        self.assertTrue(doc["values"]["PART5_SENTENCE"].startswith("No third part"))

    def test_score_count_comes_from_the_scored_parts(self):
        """STILL_NEEDS D1: titles and copy print the count of scored parts, never a fixed "five"."""
        g5, _ = DL.lock(self.g5, FACTS, "/tmp/figs", True)
        self.assertEqual(len(g5["parts"]), 5)
        self.assertEqual({k: g5["values"][k] for k in ("N_SCORES", "N_SCORES_CAP", "N_OTHERS", "N_LATER_PARTS")},
                         {"N_SCORES": "five", "N_SCORES_CAP": "Five", "N_OTHERS": "four",
                          "N_LATER_PARTS": "two more parts"})
        for case in ("G4", "F4"):
            doc, _ = DL.lock(outputs(case), FACTS, "/tmp/figs", True)
            self.assertEqual(len(doc["parts"]), 4, case)
            self.assertEqual({k: doc["values"][k] for k in ("N_SCORES", "N_SCORES_CAP", "N_OTHERS", "N_LATER_PARTS")},
                             {"N_SCORES": "four", "N_SCORES_CAP": "Four", "N_OTHERS": "three",
                              "N_LATER_PARTS": "one more part"}, case)
            text, _ = __import__("build_aias5").fill(
                (HERE.parent / "aias_5_0_release_paper_template.md").read_text(encoding="utf-8"), "final", doc)
            self.assertIn('title: "Four Parts of AI Availability, Validated', text, case)
            self.assertNotRegex(text, r"\b[Ff]ive (?:scores|parts|Parts)\b", case)
        with self.assertRaises(SystemExit):
            DL.count_values(3)

    def test_section_3_2_names_only_the_scored_parts(self):
        g5, _ = DL.lock(self.g5, FACTS, "/tmp/figs", True)
        self.assertRegex(g5["values"]["OWN_INSTRUMENTS_SENTENCE"], r"^\w+ and \w+ are scored by their own locked instruments\.$")
        for case, part in (("G4", "Grounding"), ("F4", "Sentiment")):
            doc, _ = DL.lock(outputs(case), FACTS, "/tmp/figs", True)
            self.assertEqual(doc["values"]["OWN_INSTRUMENTS_SENTENCE"], f"{part} is scored by its own locked instrument.")
            text, _ = __import__("build_aias5").fill(
                (HERE.parent / "aias_5_0_release_paper_template.md").read_text(encoding="utf-8"), "final", doc)
            self.assertIn(f"{part} is scored by its own locked instrument.", text, case)
            self.assertNotIn("no new part are scored", text, case)

    def test_abstract_and_site_line_without_a_third_part(self):
        g5, _ = DL.lock(self.g5, FACTS, "/tmp/figs", True)
        self.assertIn("the part that passed its own gate third", g5["values"]["PART5_ABSTRACT_SENTENCE"])
        for case, part in (("G4", "Grounding"), ("F4", "Sentiment")):
            doc, _ = DL.lock(outputs(case), FACTS, "/tmp/figs", True)
            v = doc["values"]
            self.assertTrue(v["PART5_ABSTRACT_SENTENCE"].startswith("No third part passed its gate"), case)
            self.assertIn(f"Coverage and {part})", v["PART5_SITE_CLAUSE"], case)
            text, _ = __import__("build_aias5").fill(
                (HERE.parent / "aias_5_0_release_paper_template.md").read_text(encoding="utf-8"), "final", doc)
            self.assertNotIn("adds no new part", text, case)
            self.assertNotIn("(No third part", text, case)


if __name__ == "__main__":
    unittest.main(verbosity=1)

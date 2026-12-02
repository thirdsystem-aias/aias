#!/usr/bin/env python3
"""Tests for paperB_lock_v1_11.py, the Paper B packet script and the forms mock. No network, no model call.
Run: PYTHONDONTWRITEBYTECODE=1 python3 -m unittest osf/methodology/v1_11/paperB/lock/test_paperB_lock_v1_11.py"""
import json, os, re, shutil, subprocess, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paperB_lock_v1_11 as L

OUT = None


def setUpModule():
    global OUT
    OUT = L.rebuild_packets()


def tearDownModule():
    shutil.rmtree(OUT, ignore_errors=True)


class Guide(unittest.TestCase):
    def test_saved_pages_have_recorded_hashes(self):
        self.assertEqual(L.sha256(L.P["page1"]), "fc577e17cc7664dad1e6d85fe6c6b00e5e9762f62c56ae98d3cdd62dee4c1744")
        self.assertEqual(L.sha256(L.P["page2"]), "806cd6313650b33b99a3fd8e557ddb67c0dd27068852b42ea233e5e4fafa9d23")

    def test_guide_markdown_is_generated_from_pages(self):
        self.assertEqual(L.read(L.P["guide_md"]), L.guide_markdown() + "\n")

    def test_page2_equals_judge_rules_and_scale(self):
        d = L.diff_guide()
        self.assertTrue(d["identical"], d["differences"])
        self.assertEqual((d["judge_lines"], d["rules"], d["scale_lines"]), (14, 7, 5))

    def test_recorded_diff_file_is_current(self):
        self.assertEqual(json.load(open(L.P["diff"], encoding="utf-8")), L.diff_guide())

    def test_diff_detects_a_changed_word_a_missing_line_and_a_quote_style(self):
        g = L.guide_block()
        j = L.judge_block()
        g1 = list(g); g1[3] = g1[3].replace("Plain facts", "Simple facts")
        self.assertEqual([x["line"] for x in L.diff_guide(g1, j)["differences"]], [4])
        self.assertFalse(L.diff_guide(g[:-1], j)["identical"])
        g3 = list(g); g3[2] = g3[2].replace('"Top picks:"', "“Top picks:”")
        self.assertFalse(L.diff_guide(g3, j)["identical"])

    def test_judge_block_comes_from_the_locked_prompt(self):
        j = L.judge_block()
        self.assertEqual(j[0], "Rules:")
        self.assertTrue(j[-1].startswith("-2 = strongly unfavourable"))
        self.assertEqual(L.sha256(L.P["judge"]), "bcc079d38c677bd3eb616e6532e15b799c36d976431e3f4d09fc605979c1c284")


class Forms(unittest.TestCase):
    def test_questions_and_options_match_page1(self):
        f = L.check_forms()
        self.assertTrue(all(v["same"] for v in f.values()), f)
        self.assertEqual(len(f["titles"]["guide"]), 4)
        self.assertEqual(len(f["tone"]["guide"]), 6)

    def test_forms_check_detects_a_changed_option(self):
        code = L.read(L.P["code"]).replace("'Quoted sources'", "'Quoted sources (reviews)'")
        self.assertFalse(L.check_forms(code)["source"]["same"])

    def test_code_statement_equals_r2_statement_file(self):
        self.assertEqual(L.code_statement(), L.statement_r2_paragraphs())
        self.assertEqual(len(L.statement_r2_paragraphs()), 8)          # 2 headings + 5 lines + 1 paragraph
        self.assertEqual(len(L.statement_paragraphs()), 7)             # r1 invitation statement, unchanged
        self.assertEqual(L.code_prolific_statement(), L.statement_r2_prolific_paragraphs())
        self.assertEqual(len(L.statement_r2_prolific_paragraphs()), 7)  # 2 headings + 4 lines + 1 paragraph
        self.assertIn("December 28", L.statement_r2_paragraphs()[5])
        self.assertIn("December 28", L.statement_r2_prolific_paragraphs()[4])

    def test_code_signup_equals_live_record(self):
        s = L.code_signup()
        self.assertEqual(s, L.signup())
        self.assertIn("Part 2", s["description"])
        self.assertIn("About 50 minutes", s["description"])
        self.assertEqual(len(s["questions"]), 4)

    def test_forms_r2_detects_a_changed_part2_item(self):
        code = L.read(L.P["code"]).replace("says something about who I am.", "says a lot about who I am.")
        self.assertEqual(L.check_forms_r2(code)["P2_TITLES"]["missing"], ["Buying this brand says a lot about who I am."])
        self.assertTrue(all(not v["missing"] for v in L.check_forms_r2().values()))

    def test_js_literal_round_trip(self):
        import ast
        for s in ["plain", "it's", 'say "hi"', "it's \"both\""]:
            self.assertEqual(ast.literal_eval(L.js_literal(s)), s)

    def test_sync_is_idempotent(self):
        before = {k: L.read(L.P[k]) for k in ("code", "prereg")}
        L.sync()
        after = {k: L.read(L.P[k]) for k in ("code", "prereg")}
        self.assertEqual(before, after)

    def test_mock_run_builds_forms_and_parses_labels(self):
        r = subprocess.run(["zsh", os.path.join(L.PB, "forms", "mock_run.sh"), OUT], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        o = r.stdout
        self.assertIn("LOG: All 18 forms built.", o)
        pro = json.loads(re.search(r"^PROCHECK (.*)$", o, re.M).group(1))
        self.assertEqual((pro["n_student"], pro["n_prolific"], pro["first"]), (7, 11, "R08"))
        self.assertEqual(pro["first_item"], ["addTextItem", "Your Prolific ID", True])
        self.assertIn("completion code is: MOCKR08", pro["confirmation"])
        self.assertNotIn("April 21", pro["confirmation"])
        self.assertEqual(pro["student_confirmation"], "Thank you. Your labels are in. See you on April 21.")
        for k in ("desc_has_prolific_statement", "desc_has_prolific_guide", "no_april_classmates_video_sva",
                  "student_has_april_line", "part1_questions_same_as_student", "part2_titles_same"):
            self.assertTrue(pro[k], k)
        self.assertFalse(pro["desc_has_student_statement"])
        self.assertTrue(pro["rater_types"].startswith("R01:student,") and pro["rater_types"].endswith("R18:prolific"))
        pid = json.loads(re.search(r"^PIDCHECK (.*)$", o, re.M).group(1))
        self.assertEqual(pid["rows"], [["R08", "note 0"]])
        self.assertEqual(pid["labels_for_prolific"], pid["expected"])
        self.assertTrue(pid["id_not_in_labels"])
        m = re.search(r"map rows (\d+) expected (\d+)", o)
        self.assertEqual(m.group(1), m.group(2))
        self.assertGreater(int(m.group(1)), 5180)                     # 5 x 1,036 Part 1 rows + Part 2 rows
        self.assertIn("DESC_HAS_STATEMENT true", o)
        self.assertIn('"equals_live_description":true', o)
        p2 = json.loads(re.search(r"^P2CHECK (.*)$", o, re.M).group(1))
        self.assertTrue(p2["nav_ok"])
        self.assertTrue(p2["order_ok"])
        self.assertEqual(p2["brands"], p2["pages"])
        self.assertEqual(p2["brands"], p2["know_items"])
        self.assertEqual(p2["know"], ["Yes", "Only the name", "No"])
        self.assertEqual(p2["scale"], ["1 · Not at all", "2 · A little", "3 · Somewhat", "4 · Quite a lot", "5 · Very much"])
        self.assertEqual(p2["skip"], [["Yes, go to Part 2", "CONTINUE"], ["No, skip Part 2 and submit my labels", "SUBMIT"]])
        self.assertFalse(p2["p2_required"])
        n = re.search(r"identity rows (\d+) expected (\d+)", o)
        self.assertEqual(n.group(1), n.group(2))
        idc = json.loads(re.search(r"^IDCHECK (.*)$", o, re.M).group(1))
        self.assertTrue(idc["brands_in_order"])
        self.assertEqual([r[2] for r in idc["first"]], ["Yes", "Only the name", "No"])   # know_answer
        self.assertEqual([r[3] for r in idc["first"]], [True, True, False])              # know
        q = json.loads(re.search(r"^QCHECK (.*)$", o, re.M).group(1))
        g = L.guide_page1()
        self.assertEqual([x["title"] for x in q], g["titles"])
        self.assertEqual([x["choices"] for x in q], [g["tone"], g["both"], g["source"], g["sure"]])
        tone = json.loads(re.search(r"^TONECHECK (.*)$", o, re.M).group(1))
        self.assertEqual([t[1] for t in tone], [2, 1, 0, -1, -2, ""])
        self.assertEqual([t[2] for t in tone], [True] * 5 + [False])
        n = int(re.search(r"label rows (\d+) expected (\d+)", o).group(1))
        self.assertEqual(n, int(re.search(r"label rows (\d+) expected (\d+)", o).group(2)))


class Statement(unittest.TestCase):
    def test_consistency_check_flags_disagreement(self):
        page1 = ["about 55 short AI answers", "ABOUT 45 MINUTES", "LABELS DUE", "Dec 4",
                 "withdraw your labels until December 18 by emailing x"]
        ok = ("**What you do.** You read about 55 short AI answers. It takes about 45 minutes, on your own time, "
              "by December 4.\n\n**Your choice.** You can withdraw your labels until December 18 by emailing me.")
        r = L.statement_vs_guide(ok, page1)
        self.assertTrue(all(v["same"] for v in r.values()), r)
        bad = ok.replace("December 18", "February 1")
        self.assertFalse(L.statement_vs_guide(bad, page1)["withdraw_until"]["same"])

    def test_prereg_is_r1_and_amendment_carries_r2(self):
        self.assertEqual(L.sha256(L.P["prereg"]), L.r1_manifest_sha(L.P["prereg"]))
        self.assertTrue(L.prereg_equals_r1_tag())
        self.assertIn("**Status: r1, locked (2026-11-11).**", L.read(L.P["prereg"]))
        am = L.read(L.P["amendment"])
        self.assertIn(L.AMENDMENT_STATUS, am)
        self.assertIn("r1 (`v1.11-paperB-prereg-r1`, locked 2026-11-11) stays as it is", am)

    def test_prolific_consent_check_detects_a_missing_element(self):
        self.assertEqual(L.prolific_consent_missing(), [])
        t = L.read(L.P["prolific_text"]).replace("they will be deleted before analysis", "they will be kept")
        self.assertEqual(L.prolific_consent_missing(t), ["they will be deleted before analysis"])

    def test_sync_never_writes_the_prereg(self):
        self.assertNotIn("open(P[\"prereg\"], \"w\"", open(L.__file__, encoding="utf-8").read())


class Packets(unittest.TestCase):
    def test_variant_b_counts_and_coi(self):
        pk = L.check_packets(OUT)
        self.assertTrue(pk["byte_identical_to_recorded"])
        self.assertEqual((pk["units"], pk["labels"], pk["seed"], pk["variant"]), (518, 1036, 111023, "b"))
        self.assertEqual(pk["loads"], {"58": 10, "57": 8, "other": 0})
        self.assertEqual(pk["n_students"], 18)
        self.assertEqual(pk["design_sha256"], "8fed001e759f3afe4b9ddbf5ac6fced7e267296dd96f878611bae45dd22fb27c")
        self.assertTrue(pk["every_unit_two_distinct_students"])
        self.assertTrue(pk["no_student_sees_a_unit_twice"])
        self.assertEqual(pk["recognition_units"], 0)
        self.assertEqual(pk["coi_target_brand_hits"], [])
        self.assertEqual(pk["sample_sha256"], "94d120f4a752d72f4fe96f90523fb3be663b3feba92fc3ff0dcdd2a11da0295e")

    def test_rebuild_is_deterministic(self):
        d2 = L.rebuild_packets()
        try:
            a = json.load(open(os.path.join(OUT, "packet_design.json")))["outputs_sha256"]
            b = json.load(open(os.path.join(d2, "packet_design.json")))["outputs_sha256"]
            self.assertEqual(a, b)
        finally:
            shutil.rmtree(d2, ignore_errors=True)

    def test_packets_never_show_hidden_fields(self):
        import csv
        head = next(csv.reader(open(os.path.join(OUT, "packets", "packets_all.csv"), encoding="utf-8")))
        self.assertEqual(head, ["student_id", "position", "n_items", "item_id", "target_brand", "category",
                                "question", "text_type", "text"])


class Prereg(unittest.TestCase):
    def test_samsung_only_in_coi_and_ai_use_after_ethics(self):
        res = {r["check"]: r["ok"] for r in L.checks(packets=False)}
        self.assertTrue(res["Samsung named only in the COI section"])
        self.assertTrue(res["AI-use statement verbatim, after Ethics"])
        self.assertTrue(res["no open placeholder in the pre-registration"])

    def test_coi_wording_copied_from_v063(self):
        pr = L.read(L.P["prereg"])
        src = subprocess.run(["git", "-C", L.REPO, "show", "v0.63-prereg-r1:osf/v63/prereg/PRE_REGISTRATION_v0_63.md"],
                             capture_output=True, text=True, check=True).stdout.splitlines()
        v019 = src[183].split(" In this study Denon remains")[0]       # line 184: the v0.19 item, verbatim part
        v022 = src[185].split(" These are supply relationships")[0]  # line 186: the v0.22 item, verbatim part
        self.assertIn(v019, pr)
        self.assertIn(v022, pr)
        self.assertIn(src[189].split(". ")[-1], pr)                   # closing sentence (line 190)


class Manifest(unittest.TestCase):
    def test_manifest_round_trip_and_tamper(self):
        d = tempfile.mkdtemp()
        try:
            f = os.path.join(d, "a.txt")
            open(f, "w").write("x")
            m = os.path.join(d, "m.sha256")
            open(m, "w").write(f"{L.sha256(f)}  a.txt\n")
            self.assertEqual(L.verify_manifest(m, d), [])
            open(f, "w").write("y")
            self.assertEqual(L.verify_manifest(m, d), ["a.txt"])
        finally:
            shutil.rmtree(d)

    def test_locked_files_exist_and_tag_is_the_proposed_one(self):
        missing = [L.REL(p) for p in L.LOCKED if not os.path.exists(p)]
        self.assertEqual(missing, [])
        self.assertEqual(L.TAG, "v1.11-paperB-prereg-r2")
        self.assertEqual(L.R1_TAG, "v1.11-paperB-prereg-r1")
        self.assertNotEqual(L.P["manifest"], os.path.join(L.PB, "prereg", "LOCK_MANIFEST_v1_11_paperB.sha256"))
        self.assertTrue(L.P["anchor"].endswith("git_anchor_v1_11_paperB_r2.json"))

    def test_r1_records_unchanged(self):
        """r2 changes only the files it amends; every r1 record (guide pages, statement, packets, sample) verifies."""
        bad = set(L.verify_manifest(os.path.join(L.PB, "prereg", "LOCK_MANIFEST_v1_11_paperB.sha256")))
        amended = {L.REL(p) for p in [os.path.join(L.PB, "packets", "packet_design_N19_b.json"),  # N = 18 replaces it
                                      L.P["code"], os.path.join(L.PB, "forms", "mock_test.js"),
                                      os.path.join(L.PB, "forms", "mock_driver.js"), os.path.abspath(L.__file__),
                                      os.path.join(L.HERE, "test_paperB_lock_v1_11.py"),
                                      os.path.join(L.PB, "LOCK_STEPS.md"),
                                      os.path.join(L.PB, os.pardir, "anchor", "DEVIATIONS.md")]}
        self.assertTrue(bad <= amended, bad - amended)
        for k in ("prereg", "page1", "page2", "guide_md", "diff", "statement", "sample", "judge", "make_packets"):
            self.assertNotIn(L.REL(L.P[k]), bad)


class GuideR2(unittest.TestCase):
    def test_pdf_is_the_locked_guide(self):
        self.assertEqual(os.path.getsize(L.P["pdf"]), 278163)
        self.assertEqual(L.sha256(L.P["pdf"]), "16a7b6965370bbcff7674a37b9ff98ba0de0d4a1486733ab483f421d14a7d058")
        self.assertIn("page 3 of 3", L.pdf_page_text(3))
        self.assertEqual(os.path.getsize(L.P["pdf_prolific"]), 221897)
        self.assertEqual(L.sha256(L.P["pdf_prolific"]), "1ed88b53d2f790fa737358d28e04161c1c3735c1a6618e882e64778d1dbf1fcf")
        self.assertEqual(L.sha256(L.P["pdf_v3"]), "709d57ba9357f061328b1f250ec4eb8a5dfaffa69e410290bb9c03693d4eb23d")

    def test_prolific_guide_page2_and_consent(self):
        d = L.diff_guide_r2(L.guide_block_r2(L.pdf_page_lines(2, L.P["pdf_prolific"])))
        self.assertTrue(d["identical"], d["differences"])
        self.assertEqual(L.statement_r2_prolific_in_guide(),
                         {"How your labels will be used": True, "Same terms as Part 1": True})
        md = L.read(L.P["statement_r2_prolific"]).replace("December 28", "December 18")
        self.assertFalse(L.statement_r2_prolific_in_guide(md)["How your labels will be used"])

    def test_r2_markdown_is_generated_from_pdf(self):
        self.assertEqual(L.read(L.P["guide_md_r2"]), L.guide_markdown_r2() + "\n")

    def test_r2_page2_equals_judge_rules_and_scale(self):
        d = L.diff_guide_r2()
        self.assertTrue(d["identical"], d["differences"])
        self.assertEqual((d["judge_lines"], d["rules"], d["scale_lines"]), (14, 7, 5))
        self.assertEqual(json.load(open(L.P["diff_r2"], encoding="utf-8")), d)

    def test_r2_line_join_and_diff_detect_changes(self):
        lines = L.pdf_page_lines(2)
        g = L.guide_block_r2(lines)
        self.assertEqual(len(g), 14)
        bad = [l.replace("Plain facts", "Simple facts") for l in lines]
        self.assertEqual([x["line"] for x in L.diff_guide_r2(L.guide_block_r2(bad))["differences"]], [4])

    def test_r2_statement_occurs_in_guide_and_detects_a_change(self):
        self.assertEqual(L.statement_r2_in_guide(), {"How your labels will be used": True, "Same terms as Part 1": True})
        md = L.read(L.P["statement_r2"]).replace("only I keep the key", "only we keep the key")
        self.assertFalse(L.statement_r2_in_guide(md)["How your labels will be used"])

    def test_signup_agrees_with_guide_and_detects_a_change(self):
        r = L.signup_vs_guide()
        self.assertTrue(all(v["same"] for v in r.values()), r)
        self.assertEqual(r["minutes"]["guide"], "50")
        bad = L.signup()["description"].replace("About 50 minutes", "About 45 minutes")
        self.assertFalse(L.signup_vs_guide(bad)["minutes"]["same"])

    def test_identity_load_overlap(self):
        il = L.il_overlap()
        self.assertEqual(L.sha256(L.P["il"]), L.IL_SOURCE_SHA256)
        self.assertEqual((il["pairs"], il["names"], il["il_rows"]), (48, 47, 72))
        self.assertEqual(il["by_substrate"], {"v0.20": 17, "v0.21": 17, "v0.22": 14})

    def test_write_anchor_refuses_without_osf_note(self):
        with self.assertRaises(SystemExit):
            L.write_anchor("  ")


if __name__ == "__main__":
    unittest.main()

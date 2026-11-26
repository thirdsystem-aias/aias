#!/usr/bin/env python3
"""
Token-map and placeholder tests for the AIAS 5.0 drafts (paper template, report content, website study page) and
the t6 pre-registration draft. Forked from papers/aias_3_0/tests/test_tokens_aias3.py (6f27101). Nothing public;
builds go to a temporary folder outside the repository.

Fails when: a {{L:KEY}} or {{P:KEY}} is unmapped; a mapped placeholder is used nowhere or names an unknown input;
a locked key does not resolve at its commit; a final build leaves any token or template syntax; a final build
does not refuse a missing value, an unmapped token or a synthetic values file in real mode; the register rules
break (AI-use verbatim; employer only in the paper's Declarations COI, conformed to v1.12's locked text; held
studies absent; chart titles never repeat or paraphrase finding titles; one chart per finding; no typed number);
the t6 draft loses its AI-use statement, its COI placement, its [VERIFY AT LOCK] model placeholders or its
[OPEN] markers, or names a held study.

  PYTHONDONTWRITEBYTECODE=1 python3 papers/aias_5_0/tests/test_tokens_aias5.py
"""
import importlib.util
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
ROOT = PAPER.parents[1]
sys.path.insert(0, str(PAPER))
import sources_aias5 as S  # noqa: E402
import tokens_aias5 as T  # noqa: E402
import build_aias5 as B  # noqa: E402

TPL = (PAPER / "aias_5_0_release_paper_template.md").read_text(encoding="utf-8")
SITE_PATH = PAPER / "site" / "aias-5-0.json"
SITE = json.loads(SITE_PATH.read_text(encoding="utf-8"))
T6 = (ROOT / "osf" / "t6" / "prereg" / "PRE_REGISTRATION_t6_DRAFT_r0.md").read_text(encoding="utf-8")
STILL = (PAPER / "STILL_NEEDS_aias_5_0.md").read_text(encoding="utf-8")
_spec = importlib.util.spec_from_file_location("rc5", ROOT / "reports" / "aias5_release_report_content.py")
RC = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RC)
REPORT = {k: getattr(RC, k) for k in dir(RC) if k.isupper()}
AI_USE = ("During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study "
          "design, analysis and writing. The author reviewed and edited all content and takes full responsibility "
          "for it.")
HELD = ("v0.38", "v0.39", "roaster", "aillio", "bellwether")
EMPLOYER = ("Samsung", "Harman", "Cheil")


def synthetic_values(drop=None, flags=None):
    vals = {k: f"SYNTHETIC-{k}" for k in T.PENDING if k != drop}
    return {"synthetic": True, "values": vals, "flags": dict({f: True for f in T.FLAGS}, **(flags or {}))}


def walk(obj, reqs=()):
    if isinstance(obj, str):
        yield obj, set(reqs)
    elif isinstance(obj, dict):
        r = tuple(reqs) + tuple(obj.get("requires", ()))
        for k, v in obj.items():
            if k != "requires" and not str(k).startswith("_"):
                yield from walk(v, r)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            yield from walk(v, reqs)


def body_sections(text):
    return text[text.index("# Abstract"):text.index("# Declarations")]


class TestMapping(unittest.TestCase):
    def test_every_token_is_mapped(self):
        used = T.keys_in(TPL) | T.keys_in(REPORT) | T.keys_in(SITE)
        self.assertTrue(used)
        self.assertEqual(sorted(k for kind, k in used if kind == "P" and k not in T.PENDING), [])
        self.assertEqual(sorted(k for kind, k in used if kind == "L" and k not in S.LOCKED), [])

    def test_every_mapped_placeholder_is_used_and_names_a_known_input(self):
        used = {k for kind, k in T.keys_in(TPL) | T.keys_in(REPORT) | T.keys_in(SITE) if kind == "P"}
        self.assertEqual(sorted(set(T.PENDING) - used), [], "placeholders mapped but used nowhere")
        for k, (inp, where, what) in T.PENDING.items():
            self.assertIn(inp, T.INPUTS, k)
            self.assertTrue(where and what, k)
        for name, i in T.INPUTS.items():
            for f in ("what", "file", "step", "prereg", "pablo", "earliest"):
                self.assertTrue(i.get(f), f"{name}.{f}")

    def test_every_locked_key_resolves_at_its_commit(self):
        for k in S.LOCKED:
            p = S.provenance(k)
            self.assertTrue(p["value"] not in ("", "None"), k)
            self.assertRegex(p["commit"], r"^[0-9a-f]{40}$", k)

    def test_unmapped_tokens_are_refused(self):
        with self.assertRaises(T.TokenError):
            B.fill(TPL + "\n{{P:NOT_A_KEY}}\n", "draft")
        with self.assertRaises(S.SourceError):
            B.fill(TPL + "\n{{L:not.a.key}}\n", "draft")
        with self.assertRaises(T.TokenError):
            T.fill_content({"x": "{{P:NOT_A_KEY}}"}, "final", synthetic_values())

    def test_requires_flags_are_known(self):
        for doc in (REPORT, SITE):
            for _, reqs in walk(doc):
                for r in reqs:
                    self.assertIn(r.lstrip("!"), T.FLAGS)


class TestBuilds(unittest.TestCase):
    def test_draft_fills_every_locked_token_and_shows_every_placeholder(self):
        text, used = B.fill(TPL, "draft")
        self.assertNotIn("{{L:", text)
        self.assertNotIn("{{P:", text)
        for k in used["P"]:
            self.assertIn("P:" + k.replace("_", r"\_"), text.replace("[P:", "P:"))

    def test_final_build_leaves_no_token(self):
        v = synthetic_values()
        text, _ = B.fill(TPL, "final", v)
        self.assertIsNone(T.ANY_TEMPLATE.search(text))
        for doc in (REPORT, SITE):
            out = json.dumps(T.fill_content(doc, "final", v), ensure_ascii=False)
            self.assertNotIn("{{", out)
            self.assertNotIn("{%", out)

    def test_final_build_refuses_each_missing_value(self):
        all_docs = [TPL, REPORT, SITE]
        for k in T.PENDING:
            v = synthetic_values(drop=k)
            raised = False
            for doc in all_docs:
                try:
                    if isinstance(doc, str):
                        B.fill(doc, "final", v)
                    else:
                        T.fill_content(doc, "final", v)
                except T.TokenError:
                    raised = True
            self.assertTrue(raised, k)

    def test_final_build_refuses_template_syntax_left(self):
        with self.assertRaises(T.TokenError):
            B.fill(TPL + "\n{{ stray }}\n", "final", synthetic_values())

    def test_cli_refuses_synthetic_values_in_real_mode_and_builds_outside_the_repo(self):
        with tempfile.TemporaryDirectory() as d:
            vf = Path(d) / "values.json"
            vf.write_text(json.dumps(synthetic_values()), encoding="utf-8")
            with self.assertRaises(SystemExit):
                B.main(["--mode", "final", "--values", str(vf), "--out", str(Path(d) / "o")])
            with self.assertRaises(SystemExit):
                B.main(["--mode", "final", "--values", str(vf), "--synthetic", "--out", str(PAPER / "tmp_out")])
            self.assertEqual(B.main(["--mode", "final", "--values", str(vf), "--synthetic", "--out",
                                     str(Path(d) / "o")]), 0)
            out = (Path(d) / "o" / "aias_5_0_release_paper.md").read_text(encoding="utf-8")
            self.assertNotIn("{{", out)
            with self.assertRaises(SystemExit):
                B.main(["--mode", "draft", "--out", str(PAPER / "tmp_out")])
        self.assertFalse((PAPER / "tmp_out").exists())

    def test_builder_points_at_this_worktree_not_the_main_tree(self):
        src = (PAPER / "build_aias5.py").read_text(encoding="utf-8")
        self.assertNotIn("/Users/pablou/aias/papers", src)
        self.assertEqual(B.ROOT.resolve(), ROOT.resolve())

    def test_flags_drop_items_in_final_mode(self):
        v = synthetic_values(flags={"KEEPA_RUN": False})
        out = T.fill_content(REPORT["FINDINGS"], "final", v)
        self.assertEqual(len(out), len(REPORT["FINDINGS"]) - 1)


class TestRegisterRules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paper, _ = B.fill(TPL, "final", synthetic_values())

    def test_ai_use_verbatim(self):
        self.assertIn(AI_USE, self.paper)
        self.assertEqual(REPORT["DISCLOSURES"]["ai_use"], AI_USE)
        self.assertIn(AI_USE, T6)

    def test_employer_only_in_the_papers_declarations_coi(self):
        a, z = self.paper.index("## Conflict of interest"), self.paper.index("## Funding")
        outside = self.paper[:a] + self.paper[z:]
        for w in EMPLOYER:
            self.assertNotIn(w, outside)
        for doc in (REPORT, SITE):
            text = json.dumps(doc, ensure_ascii=False)
            for w in EMPLOYER:
                self.assertNotIn(w, text)

    def test_t6_draft_employer_only_in_its_coi(self):
        a, z = T6.index("**Conflict of interest.**"), T6.index("**Funding.**")
        outside = T6[:a] + T6[z:]
        for w in EMPLOYER:
            self.assertNotIn(w, outside, w)
        for s in ("Denon", "September 23, 2025", "Harman International"):
            self.assertIn(s, T6[a:z])

    def test_coi_is_v112s_locked_text(self):
        locked = S.resolve("coi.v112")
        self.assertIn(locked, self.paper)
        rcoi = REPORT["DISCLOSURES"]["conflicts_of_interest"]
        for s in ("Denon", "September 23, 2025", "November 10, 2026", "Chevrolet", "Eucerin", "Declarations"):
            self.assertIn(s, rcoi)

    def test_held_studies_never_appear(self):
        for text in (self.paper.lower(), json.dumps(REPORT, ensure_ascii=False).lower(),
                     json.dumps(SITE, ensure_ascii=False).lower(), T6.lower(), STILL.lower()):
            for w in HELD:
                self.assertNotIn(w, text)
        self.assertFalse(SITE["held"])

    def test_t6_models_are_placeholders_and_open_items_are_marked(self):
        self.assertGreaterEqual(T6.count("[VERIFY AT LOCK]"), 3)
        self.assertIn("[OPEN]", T6)
        self.assertIn("DRAFT", T6.splitlines()[0] + T6.splitlines()[2])

    def test_one_chart_per_finding_and_titles_never_repeat(self):
        charts = REPORT["CHARTS"]
        seen = set()
        for f in REPORT["FINDINGS"]:
            self.assertIn(f["chart"], charts)
            self.assertNotIn(f["chart"], seen)
            seen.add(f["chart"])
        stop = {"of", "the", "and", "a", "on", "by", "for", "each", "with", "per", "at", "in", "to", "every"}
        for f in REPORT["FINDINGS"]:
            ft = f["title"]
            for name, c in charts.items():
                self.assertNotEqual(c["title"], ft)
                cw = set(re.findall(r"[a-z]+", c["title"].lower())) - stop
                fw = set(re.findall(r"[a-z]+", ft.lower())) - stop
                self.assertLess(len(cw & fw) / max(1, len(cw)), 0.6, f"{name} paraphrases '{ft}'")

    def test_no_typed_number_in_report_or_site(self):
        allowed = {"0", "100", "1.0", "2.0", "3.0", "4.0", "5.0", "6.0", "2025", "2026", "2027", "10", "23", "01",
                   "02", "03", "04", "05", "06"}
        for doc in ({k: v for k, v in REPORT.items() if k not in ("TIER",)}, SITE):
            for s, _ in walk(doc):
                bare = T.TOKEN.sub(" ", s)
                bare = re.sub(r"\b(?:fig_|report_fig_)\d+\w*|v\d+\.\d+|chart_\d+|Stage \d"
                              r"|aias[-_]\d[-_]\d\w*|osf\S*|Section \d+"
                              r"|\b(?:Jan|Feb|Mar|Sep|Nov|Dec)\w* \d{1,2}(?:, 20\d\d)?", " ", bare)
                for n in re.findall(r"(?<![\w.])\d+(?:\.\d+)?", bare):
                    self.assertIn(n, allowed, f"typed number {n!r} in: {bare[:100]}")

    def test_no_typed_number_in_the_papers_body(self):
        body = T.TOKEN.sub(" ", body_sections(TPL))
        body = re.sub(r"(?m)^#.*$", " ", body)
        strip = [r"!\[.*?\]\(.*?\)\{.*?\}", r"\bStage \d\b",
                 r"\b\d{1,2} (?:January|February|March|November|December) 20\d\d\b",
                 r"\b(?:SSRN|Report No\.|Working Paper) [\d-]+", r"v\d+\.\d+(?:--v\d+\.\d+)?", r"AIAS \d\.\d",
                 r"\b(?:Methodology|Section|Sections|Claim) [\d.]+(?: and \d+)?", r"§\d+(?:\.\d+)?",
                 r"\$t_\d\$|t_\d|N3", r"\b(?:19|20)\d\d\b", r"26-132", r"aias-\d\.\d-draft"]
        for p in strip:
            body = re.sub(p, " ", body)
        left = re.findall(r"(?<![\w.])\d+(?:\.\d+)?", body)
        self.assertEqual(left, [], f"typed numbers in the paper's body: {left}")


class TestStillNeeds(unittest.TestCase):
    def test_still_needs_is_dated_and_lists_the_required_items(self):
        for s in ("Fri 2027-02-12", "2027-03-10", "Fri 2027-03-12", "Keepa", "12/14", "Dec 6",
                  "nothing goes to students", "OSF Registries", "Zenodo", "Fri 2027-03-19", "[OPEN]"):
            self.assertIn(s, STILL, s)


if __name__ == "__main__":
    unittest.main(verbosity=1)

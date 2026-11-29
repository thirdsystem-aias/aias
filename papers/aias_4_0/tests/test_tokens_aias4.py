#!/usr/bin/env python3
"""
Token-map and placeholder tests for the AIAS 4.0 release drafts (paper template, report content, website study
page), for BOTH part profiles (Grounding, in line; Sentiment, its replacement if Grounding's gate does not pass).
Nothing public; builds go to a temporary folder outside the repository.

Fails when: an {{L}}, {{P}} or {{X}} token is unmapped; a placeholder or part key is used nowhere; the two part
profiles do not carry the same keys; a locked key does not resolve at its commit; a final build leaves any token,
template syntax or [OPEN] marker; a final build does not refuse a missing value, an unmapped token, a values file
for the other part, a key still read from a draft commit, or a synthetic values file in real mode; the register
rules break (AI-use verbatim; employer only in the paper's Declarations COI, conformed to v1.12's locked text; held
studies absent; one chart per finding and chart titles never paraphrase finding titles; no typed number); one
part's build names the other part; a published figure the paper reuses differs from its source commit; the
website copy differs.

  PYTHONDONTWRITEBYTECODE=1 python3 papers/aias_4_0/tests/test_tokens_aias4.py
"""
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
ROOT = PAPER.parents[1]
sys.path.insert(0, str(PAPER))
import sources_aias4 as S  # noqa: E402
import tokens_aias4 as T  # noqa: E402
import build_aias4 as B  # noqa: E402

TPL = (PAPER / "aias_4_0_release_paper_template.md").read_text(encoding="utf-8")
SITE_PATH = PAPER / "site" / "aias-4-0.json"
SITE = json.loads(SITE_PATH.read_text(encoding="utf-8"))
SITE_COPY = Path.home() / "aias/_worktrees/site-aias-4.0-draft/content/pending/aias-4-0.json"
_spec = importlib.util.spec_from_file_location("rc4", ROOT / "reports" / "aias4_release_report_content.py")
RC = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RC)
REPORT = {k: getattr(RC, k) for k in dir(RC) if k.isupper()}
AI_USE = ("During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study "
          "design, analysis and writing. The author reviewed and edited all content and takes full responsibility "
          "for it.")
HELD = ("v0.38", "v0.39", "roaster", "aillio", "bellwether")
EMPLOYER = ("Samsung", "Harman", "Cheil")
REUSED_FIGS = {"reports/figs/v113/chart_07_legs_bands.pdf": S.C["v113_paper"]}
PARTS = T.PART_NAMES
OTHER_WORDS = {"grounding": ("Sentiment", "TONE", "tone"), "sentiment": ("Grounding", "G\\*", "search-on")}


def synthetic_values(part="grounding", drop=None, flags=None):
    vals = {k: f"SYNTHETIC-{k}" for k in T.PENDING if k != drop}
    return {"synthetic": True, "part": part, "values": vals,
            "flags": dict({f: True for f in T.FLAGS}, **(flags or {}))}


def expand_x(obj, part):
    """Replace {{X:KEY}} by the part's text (L and P tokens kept), recursively."""
    if isinstance(obj, str):
        for _ in range(3):
            obj = re.sub(r"\{\{X:([A-Za-z0-9_.]+)\}\}", lambda m: T.PARTS[part][m.group(1)], obj)
        return obj
    if isinstance(obj, dict):
        return {k: (v if str(k).startswith("_") else expand_x(v, part)) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [expand_x(v, part) for v in obj]
    return obj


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


def all_used():
    used = T.keys_in(TPL) | T.keys_in(REPORT) | T.keys_in(SITE)
    for p in PARTS:
        used |= T.part_keys(p)
    return used


class TestMapping(unittest.TestCase):
    def test_every_token_is_mapped(self):
        used = all_used()
        self.assertEqual(sorted(k for kind, k in used if kind == "P" and k not in T.PENDING), [])
        self.assertEqual(sorted(k for kind, k in used if kind == "L" and k not in S.LOCKED), [])
        for p in PARTS:
            self.assertEqual(sorted(k for kind, k in used if kind == "X" and k not in T.PARTS[p]), [], p)

    def test_part_profiles_carry_the_same_keys_and_every_key_is_used(self):
        self.assertEqual(set(T.PARTS["grounding"]), set(T.PARTS["sentiment"]))
        used_x = {k for kind, k in T.keys_in(TPL) | T.keys_in(REPORT) | T.keys_in(SITE) if kind == "X"}
        unused = set(T.PARTS["grounding"]) - used_x - {"SYM_MATH"}
        self.assertEqual(sorted(unused), [], "part keys used nowhere")

    def test_every_mapped_placeholder_is_used_and_names_a_known_input(self):
        used = {k for kind, k in all_used() if kind == "P"}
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
        for p in PARTS:
            with self.assertRaises(T.TokenError):
                B.fill(TPL + "\n{{P:NOT_A_KEY}}\n", "draft", part=p)
            with self.assertRaises(S.SourceError):
                B.fill(TPL + "\n{{L:not.a.key}}\n", "draft", part=p)
            with self.assertRaises(T.TokenError):
                B.fill(TPL + "\n{{X:NOT_A_KEY}}\n", "draft", part=p)
            with self.assertRaises(T.TokenError):
                T.fill_content({"x": "{{P:NOT_A_KEY}}"}, "final", synthetic_values(p), part=p)

    def test_requires_flags_are_known(self):
        for doc in (REPORT, SITE):
            for _, reqs in walk(doc):
                for r in reqs:
                    self.assertIn(r.lstrip("!"), T.FLAGS)


class TestBuilds(unittest.TestCase):
    def test_draft_fills_every_locked_and_part_token_and_shows_every_placeholder(self):
        for p in PARTS:
            text, used = B.fill(TPL, "draft", part=p)
            for s in ("{{L:", "{{P:", "{{X:"):
                self.assertNotIn(s, text, p)
            for k in used["P"]:
                self.assertIn("P:" + k.replace("_", r"\_"), text.replace("[P:", "P:"))

    def test_final_build_leaves_no_token(self):
        for p in PARTS:
            v = synthetic_values(p)
            text, _ = B.fill(TPL, "final", v, p)
            self.assertIsNone(T.ANY_TEMPLATE.search(text))
            for doc in (REPORT, SITE):
                out = json.dumps(T.fill_content(doc, "final", v, part=p), ensure_ascii=False)
                self.assertNotIn("{{", out)

    def test_final_build_refuses_each_missing_value(self):
        for p in PARTS:
            used = {k for kind, k in T.keys_in(TPL) | T.part_keys(p) if kind == "P"}
            for k in used:
                with self.assertRaises(T.TokenError, msg=f"{p}:{k}"):
                    B.fill(TPL, "final", synthetic_values(p, drop=k), p)

    def test_final_build_refuses_template_syntax_open_marker_and_wrong_part(self):
        v = synthetic_values("grounding")
        with self.assertRaises(T.TokenError):
            B.fill(TPL + "\n{{ stray }}\n", "final", v, "grounding")
        with self.assertRaises(T.TokenError):
            B.fill(TPL + "\n[OPEN: something]\n", "final", v, "grounding")
        with self.assertRaises(T.TokenError):
            B.fill(TPL, "final", v, "sentiment")

    def test_final_build_refuses_a_key_from_a_draft_commit(self):
        # r1: no source is a draft any more (both re-pointed to lock tags); the guard is tested by marking
        # one key's commit as a draft for the duration of the test.
        self.assertEqual([k for k in S.LOCKED if S.is_draft(k)], [])
        key = "gb.seed_hb2"
        S.DRAFT_COMMITS[S.LOCKED[key]["commit"]] = "test: synthetic draft marker"
        try:
            drafts = [k for k in S.LOCKED if S.is_draft(k)]
            self.assertIn(key, drafts)
            with self.assertRaises(T.TokenError):
                B.fill(TPL + "\n{{L:" + key + "}}\n", "final", synthetic_values(), "grounding")
            B.fill(TPL + "\n{{L:" + key + "}}\n", "draft", part="grounding")   # allowed in a draft
        finally:
            S.DRAFT_COMMITS.clear()

    def test_cli_refuses_synthetic_values_in_real_mode_and_builds_outside_the_repo(self):
        with tempfile.TemporaryDirectory() as d:
            vf = Path(d) / "values.json"
            vf.write_text(json.dumps(synthetic_values("sentiment")), encoding="utf-8")
            with self.assertRaises(SystemExit):
                B.main(["--mode", "final", "--part", "sentiment", "--values", str(vf), "--out", str(Path(d) / "o")])
            with self.assertRaises(SystemExit):
                B.main(["--mode", "final", "--part", "sentiment", "--values", str(vf), "--synthetic", "--out",
                        str(PAPER / "tmp_out")])
            with self.assertRaises(SystemExit):
                B.main(["--mode", "final", "--part", "grounding", "--values", str(vf), "--synthetic", "--out",
                        str(Path(d) / "o")])
            self.assertEqual(B.main(["--mode", "final", "--part", "sentiment", "--values", str(vf), "--synthetic",
                                     "--out", str(Path(d) / "o")]), 0)
            out = (Path(d) / "o" / "aias_4_0_release_paper.md").read_text(encoding="utf-8")
            self.assertNotIn("{{", out)
            with self.assertRaises(SystemExit):
                B.main(["--mode", "draft", "--out", str(PAPER / "tmp_out")])
        self.assertFalse((PAPER / "tmp_out").exists())

    def test_flags_drop_items_in_final_mode(self):
        v = synthetic_values(flags={"PRED_RESULT": False})
        out = T.fill_content(REPORT["FINDINGS"], "final", v)
        self.assertEqual(len(out), len(REPORT["FINDINGS"]) - 1)


class TestRegisterRules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.papers = {p: B.fill(TPL, "final", synthetic_values(p), p)[0] for p in PARTS}
        cls.docs = {p: [json.dumps(T.fill_content(d, "final", synthetic_values(p), part=p), ensure_ascii=False)
                        for d in (REPORT, SITE)] for p in PARTS}

    def test_ai_use_verbatim(self):
        for p in PARTS:
            self.assertIn(AI_USE, self.papers[p])
        self.assertEqual(REPORT["DISCLOSURES"]["ai_use"], AI_USE)

    def test_employer_only_in_the_papers_declarations_coi(self):
        for p in PARTS:
            paper = self.papers[p]
            outside = paper[:paper.index("## Conflict of interest")] + paper[paper.index("## Funding"):]
            for w in EMPLOYER:
                self.assertNotIn(w, outside, p)
                for text in self.docs[p]:
                    self.assertNotIn(w, text, p)
        for w in EMPLOYER:
            self.assertNotIn(w, json.dumps(T.PARTS, ensure_ascii=False))

    def test_coi_is_v112s_locked_text(self):
        src = S.blob(S.C["v112_paper"], S.S3.P112)
        locked = re.search(r"## Conflict of interest \{-\}\n\n(.+?)\n\n## Funding", src, re.S).group(1)
        for p in PARTS:
            self.assertIn(locked, self.papers[p])
        rcoi = REPORT["DISCLOSURES"]["conflicts_of_interest"]
        for s in ("Denon", "September 23, 2025", "November 10, 2026", "Chevrolet", "Eucerin", "Declarations"):
            self.assertIn(s, rcoi)

    def test_held_studies_never_appear(self):
        for p in PARTS:
            for text in [self.papers[p].lower()] + [t.lower() for t in self.docs[p]]:
                for w in HELD:
                    self.assertNotIn(w, text)
        self.assertFalse(SITE["held"])

    def test_one_part_never_names_the_other(self):
        for p in PARTS:
            body = self.papers[p][:self.papers[p].index("# Declarations")]
            for w in OTHER_WORDS[p]:
                self.assertNotIn(w, body, f"{p} build names {w!r}")
                for text in self.docs[p]:
                    self.assertNotIn(w, text, f"{p} report/site names {w!r}")

    def test_one_chart_per_finding_and_titles_never_repeat(self):
        stop = {"of", "the", "and", "a", "on", "by", "for", "each", "with", "per", "at", "in", "to", "every", "is"}
        for p in PARTS:
            charts = expand_x(REPORT["CHARTS"], p)
            findings = expand_x(REPORT["FINDINGS"], p)
            seen = set()
            for f in findings:
                self.assertIn(f["chart"], charts)
                self.assertNotIn(f["chart"], seen)
                seen.add(f["chart"])
            for f in findings:
                fw = set(re.findall(r"[a-z]+", f["title"].lower())) - stop
                for name, c in charts.items():
                    self.assertNotEqual(c["title"], f["title"])
                    cw = set(re.findall(r"[a-z]+", c["title"].lower())) - stop
                    self.assertLess(len(cw & fw) / max(1, len(cw)), 0.6, f"{p}: {name} paraphrases '{f['title']}'")

    def test_no_typed_number_in_report_site_or_part_wording(self):
        allowed = {"0", "100", "50", "1.0", "2.0", "3.0", "4.0", "5.0", "5.2", "5.5", "6", "4", "2025", "2026",
                   "10", "23", "01", "02", "03", "04", "05", "1.12", "1.13", "1.19", "1.20", "1.21", "1.22", "0.43",
                   "1.9", "8"}
        for p in PARTS:
            for doc in ({k: v for k, v in REPORT.items() if k not in ("TIER",)}, SITE):
                for s, _ in walk(expand_x(doc, p)):
                    bare = T.TOKEN.sub(" ", s)
                    bare = re.sub(r"\b(?:fig_|report_fig_)\d+\w*|v\d+\.\d+|H\d+(?:-H\d+)?|chart_\d+|Stage \d"
                                  r"|aias[-_]\d[-_]\d\w*|v1_\d+|osf/\S+|Section \d+|§\d+|\$t_\d\$|figs/v\d+"
                                  r"|\b(?:Jan|Feb|Mar|Sep|Nov|Dec)\w* \d{1,2}(?:, 20\d\d)?", " ", bare)
                    for n in re.findall(r"(?<![\w.])\d+(?:\.\d+)?", bare):
                        self.assertIn(n, allowed, f"{p}: typed number {n!r} in: {bare[:120]}")

    def test_no_typed_number_in_the_papers_results_text(self):
        for p in PARTS:
            tpl = expand_x(TPL, p)
            body = T.TOKEN.sub(" ", tpl[tpl.index("# Abstract"):tpl.index("# Declarations")])
            body = re.sub(r"(?m)^#.*$", " ", body)
            strip = [r"!\[.*?\]\(.*?\)\{.*?\}", r"\bTable \d+\b", r"\bStage \d\b",
                     r"\b\d{1,2} (?:January|February|March|November|December) 20\d\d\b",
                     r"\b(?:SSRN|Report No\.|Working Paper) [\d-]+", r"v\d+\.\d+(?:--v\d+\.\d+)?", r"AIAS \d\.\d",
                     r"\b(?:Methodology|Section|Sections|Claim) [\d.]+(?: and \d+)?", r"§\d+(?:\.\d+)?",
                     r"\$t_\d\$|t_\d|N3", r"\b(?:19|20)\d\d\b", r"(?:Fable|Opus|Gemini) \d(?:\.\d)?", r"GPT-\d",
                     r"aias-\d\.\d-draft", r"26-132", r"\bth\b", r"\b0--100\b|\bfrom 0 to 100\b"]
            for pat in strip:
                body = re.sub(pat, " ", body)
            left = re.findall(r"(?<![\w.])\d+(?:\.\d+)?", body)
            self.assertEqual(left, [], f"{p}: typed numbers in the paper's body: {left}")

    def test_reused_published_figures_are_unchanged(self):
        for path, commit in REUSED_FIGS.items():
            here = subprocess.run(["git", "-C", str(ROOT), "hash-object", path], capture_output=True, text=True,
                                  check=True).stdout.strip()
            src = subprocess.run(["git", "-C", str(ROOT), "rev-parse", f"{commit}:{path}"], capture_output=True,
                                 text=True, check=True).stdout.strip()
            self.assertEqual(here, src, path)
            self.assertIn(path.split("/")[-1], json.dumps(T.PARTS))

    def test_site_copy_in_the_website_branch_is_identical(self):
        if not SITE_COPY.exists():
            self.skipTest("website worktree not present")
        self.assertEqual(SITE_COPY.read_bytes(), SITE_PATH.read_bytes())


if __name__ == "__main__":
    unittest.main(verbosity=1)

#!/usr/bin/env python3
"""Tests on invented text only. Network blocked. Run as a file: python test_v1_36.py"""
import json
import socket
import subprocess
import sys
import unittest
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))


def _no(*a, **k):
    raise RuntimeError("network blocked in tests")


socket.socket.connect = _no
import audit_v1_36 as A
import config_v1_36 as K

FORMS, BRANDS = A.load_forms(), A.brands()


def hit(sub, text, named=()):
    mc = {k: int(n in named) for k, n in BRANDS[sub]}
    return {(h["brand"], h["class"]) for h in A.audit_answer(sub, text, mc, FORMS, BRANDS[sub])}


class Rules(unittest.TestCase):
    def test_registry_and_forms_agree(self):
        self.assertEqual(sum(map(len, BRANDS.values())), 112)
        names = {(s, n) for s, v in BRANDS.items() for _, n in v}
        self.assertFalse([k for k in list(FORMS) if k not in names])

    def test_no_form_belongs_to_two_brands(self):
        for s, v in BRANDS.items():
            c = Counter(A.fold(f) for _, n in v for k in (2, 3) for f, _ in FORMS[(s, n)][k])
            self.assertFalse([f for f, n in c.items() if n > 1], s)
            for _, n in v:
                for f, _ in FORMS[(s, n)][2]:
                    self.assertFalse([m for _, m in v if m != n and A.name_regex(m).search(A.fold(f))], f)

    def test_typography(self):
        for s, t, b in (("v22", "a Mercedes\u2011Benz sedan", "Mercedes-Benz"), ("v22", "**Rolls\u2011Royce** Ghost", "Rolls-Royce"),
                        ("v20", "La\u00a0Roche\u2011Posay", "La Roche-Posay"), ("v19", "Audio\u2013Technica", "Audio-Technica"),
                        ("v23", "Fernet\u2011Branca", "Fernet-Branca"), ("v23", "Re\u0301my Martin", "Rémy Martin"), ("v23", "Patro\u0301n", "Patrón")):
            self.assertEqual(hit(s, t), {(b, 1)}, t)

    def test_short_and_ambiguous(self):
        self.assertIn(("Dior Beauty", 2), hit("v20", "Dior makes it"))
        self.assertIn(("Volkswagen", 2), hit("v22", "a VW Golf"))
        self.assertIn(("e.l.f. Cosmetics", 2), hit("v21", "try e.l.f. primer"))
        self.assertIn(("MAC Cosmetics", 3), hit("v21", "try MAC lipstick"))
        self.assertIn(("Final Audio", 3), hit("v19", "Final makes these"))
        self.assertEqual(hit("v22", "older VWs and Chevys, a Beemer"), {("Volkswagen", 2), ("Chevrolet", 2), ("BMW", 3)})
        self.assertEqual(hit("v19", "HiFi Man"), {("HiFiMan", 2)})
        self.assertEqual(hit("v22", "a Civic, a Mustang, a Corvette, a Model Y and an F-150"), set())      # products alone: never counted
        self.assertEqual(hit("v19", "the final choice, a high grade of headphones"), set())

    def test_near_miss_and_silence(self):
        self.assertIn(("Sennheiser", 4), hit("v19", "Senheiser HD 600"))
        self.assertEqual(hit("v22", "Nothing here names a car maker."), set())
        self.assertEqual(hit("v20", "They are rare.\nBeauty matters."), set())

    def test_found_brand_is_never_a_miss(self):
        self.assertEqual(hit("v22", "Mercedes-Benz and Mercedes", ["Mercedes-Benz"]), set())

    def test_doubtful_finds(self):
        self.assertIn(("Mercury", 6), hit("v22", "mercury levels in fish", ["Mercury"]))
        self.assertIn(("Focal", 6), hit("v19", "the focal length", ["Focal"]))
        self.assertEqual(hit("v19", "Focal Utopia", ["Focal"]), set())
        self.assertIn(("Estée Lauder", 6), hit("v20", "owned by Estée Lauder Companies", ["Estée Lauder"]))

    def test_unmatched_names(self):
        self.assertEqual(A.unmatched_names("v22", "**Zebulon** and **Toyota Camry**\n- Quillmark: good", FORMS, BRANDS["v22"]),
                         [x for x in ["Zebulon", "Toyota Camry", "Quillmark"] if not (x == "Toyota Camry" and any(n == "Toyota" for _, n in BRANDS["v22"]))])


class Flow(unittest.TestCase):
    def test_audit_and_rule(self):
        mk = lambda named: {k: int(n in named) for k, n in BRANDS["v22"]}
        rows = [{"wave": "t4", "call_id": str(i), "substrate": "v22", "model": "m", "condition": "S0", "text": "BMW and Mercedes\u2011Benz" if i == 0 else "BMW"} for i in range(30)]
        codes = {str(i): mk(["BMW"]) for i in range(30)}
        hits, new, _, tot = A.run_audit(rows, codes, lambda t: t, FORMS, BRANDS)
        self.assertEqual((sum(new["0"].values()), sum(codes["0"].values()), tot["all"]), (2, 1, 30))
        r = A.summarize(hits, tot)
        self.assertAlmostEqual(r["by_category"]["v22"]["missed_share"], 1 / 31)
        self.assertEqual(r["result"], "NOT MET")          # empty categories never pass
        full, h = Counter({s: 100 for s in K.SUBS}, all=500), lambda c, n: [{"class": c, "substrate": "v21"}] * n      # noqa: E731
        for hs, want in ((hits, "MET"), (h(1, 5), "MET"), (h(3, 5), "MET"), (h(3, 6), "BETWEEN"), (h(4, 6), "BETWEEN"), (h(2, 3) + h(3, 3), "BETWEEN"), (h(2, 6), "NOT MET"), (h(6, 50), "MET")):
            self.assertEqual(A.summarize(hs, full)["result"], want, want)

    def test_the_papers_text_is_filled_in_for_every_result(self):
        p = {"below_floor_t4": 48, "below_floor_t4_on_market": 42, "of_those_recognized_by_all_three": 45, "still_below_t5": 46, "newly_below_t5": 3, "rho_t4_t5": 0.968, "rho_t3_t4": 0.827}
        full = Counter({s: 100 for s in K.SUBS}, all=500)
        for n, want in ((0, "MET"), (3, "MET"), (10, "BETWEEN")):
            c = {**A.summarize([{"class": 3, "substrate": "v21"}] * n, full), "figures_published": p, "figures_with_misses_added": p, "figures_upper": p, "brands_that_move": [], "no_longer_below_floor_t4": []}
            t = A.paper_text(c)
            self.assertTrue(t.startswith("# Result: " + want) and "- None." in t and "{" not in t and A.LIMIT in t)
        c = {**A.summarize([{"class": 2, "substrate": "v21"}] * 10, full), "figures_published": p, "figures_with_misses_added": {**p, "below_floor_t4": 47, "rho_t3_t4": 0.69}, "figures_upper": p,
             "brands_that_move": [{"wave": "t4", "category": "cosmetics", "brand": "X", "before": 0.1, "after": 0.2}], "no_longer_below_floor_t4": ["X"]}
        t = A.paper_text(c)
        for w in ("NOT MET", "cosmetics (9.1 percent)", "Replace 48 by 47", "0.827 published, 0.690", "doesn't hold once", "X is no longer below"):
            self.assertIn(w, t)

    def test_guards(self):
        import tempfile
        from types import SimpleNamespace as NS
        real, anchor, data = A.subprocess.run, K.ANCHOR, K.DATA
        ls = f"obj\trefs/tags/{K.PREREG_TAG}\nabc\trefs/tags/{K.PREREG_TAG}^{{}}\n"
        fake = lambda changed, out: lambda a, *x, **k: NS(returncode=changed if a[1] == "diff" else 0, stdout=out)      # noqa: E731
        with tempfile.TemporaryDirectory() as d:
            K.ANCHOR, K.DATA = Path(d) / "anchor", Path(d) / "data"
            K.ANCHOR.mkdir(), K.DATA.mkdir()
            try:
                def refuses(word):
                    with self.assertRaises(SystemExit) as e:
                        A.run_guard()
                    self.assertIn(word, str(e.exception))
                A.subprocess.run = fake(0, "")
                refuses("not on origin")
                A.subprocess.run = fake(1, ls)
                refuses("differs")
                A.subprocess.run = fake(0, ls)
                refuses("anchor")
                (K.ANCHOR / "osf_anchor_v1_36.json").write_text(json.dumps({"commit": "abc"}))
                self.assertEqual(A.run_guard(), "abc")
                (K.DATA / "x").write_text("x")
                refuses("not empty")
            finally:
                A.subprocess.run, K.ANCHOR, K.DATA = real, anchor, data

    def test_rho(self):
        x = {(s, i): i for s in K.SUBS for i in range(5)}
        self.assertAlmostEqual(A.rho_pw(x, x), 1.0)
        self.assertAlmostEqual(A.rho_pw(x, {k: -v for k, v in x.items()}), -1.0)


class Safety(unittest.TestCase):
    def test_nothing_here_can_send(self):
        for f in HERE.glob("*.py"):
            t = f.read_text(encoding="utf-8")
            if f.name.startswith("osf_verify"):
                continue          # reads the deposit back, after the lock
            self.assertFalse([w for w in ("import requests", "urllib", "http.client", "API_KEY", "import anthropic") if w in t], f.name)


if __name__ == "__main__":
    unittest.main()

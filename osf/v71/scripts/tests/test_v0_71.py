#!/usr/bin/env python3
"""Tests of "right bank, right town" on made-up answers. Every socket is blocked and no key is read.
Run: AIAS_SOD_DIR=<folder of the frozen FDIC files> python3 osf/v71/scripts/tests/test_v0_71.py"""
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import unicodedata as U
import unittest
from collections import Counter
from functools import partial
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]


def _blocked(*a, **k):
    raise AssertionError("network blocked in tests")


socket.socket.connect = _blocked
socket.create_connection = _blocked

import numpy as np                    # noqa: E402

import _fork_v0_71 as FK              # noqa: E402
import acquire_v0_71 as AQ            # noqa: E402
import budget_v0_71 as BG             # noqa: E402
import build_registry_v0_71 as B      # noqa: E402
import check_models_v0_71 as CM       # noqa: E402
import config_v0_71 as K              # noqa: E402
import cost_estimate_v0_71 as CE      # noqa: E402
import power_v0_71 as PW              # noqa: E402
import score_v0_71 as S               # noqa: E402

PROBES = [json.loads(x) for x in (K.PREREG / "probes_v0_71.jsonl").read_text(encoding="utf-8").splitlines()]
MP = S.Map()
quiet = lambda *_: None               # noqa: E731


def world(name, i=0):
    return PW.draw(MP, np.random.default_rng([7, i]), **PW.WORLDS[name][1])


class Registry(unittest.TestCase):
    def test_comes_out_again(self):
        for n, t in B.files().items():
            self.assertEqual((K.PREREG / n).read_text(encoding="utf-8"), t, n)

    def test_cities(self):
        self.assertEqual((len(K.CITIES), len({(c, s) for c, s, _ in K.CITIES}), len({s for _, s, _ in K.CITIES})), (71, 71, 51))
        f = [x for _, _, fs in K.CITIES for x in fs.split()]
        self.assertEqual(len(f), len(set(f)))

    def test_shares(self):
        self.assertTrue((MP.share.sum(0) <= 1.0001).all())
        self.assertTrue((MP.here | MP.clash | (MP.share == 0)).all())
        self.assertLess((MP.here & (MP.share == 0)).sum(), 40)
        self.assertGreaterEqual(min(int(b["cities"]) for b in MP.banks), K.MIN_CITIES)
        for r in MP.leaders:
            self.assertGreaterEqual(float(r["leader_share"]), K.LEAD * float(r["giant_share"]) - 1e-5)

    def test_heartland_and_head_offices(self):
        """Most offices, the holding company's city and the bank's own main office, all from the FDIC; distances from the Census points."""
        h = {b["bank"]: (b["head_office"], b["home_states"]) for b in MP.banks}
        self.assertEqual((h["PNC"], h["Citi"], h["MidFirst"], h["TD Bank"]), (("Pittsburgh, PA", "DE+PA+TX"), ("New York, NY", "CA+NY+SD"), ("Oklahoma City, OK", "OK"), ("Wilmington, DE", "DE+NY")))
        city = {c[0]: i for i, c in enumerate(K.CITIES)}
        for bank, near, far in (("PNC", "Pittsburgh", "Phoenix"), ("Bank of America", "Charlotte", "Seattle"), ("Huntington", "Columbus", "Memphis")):
            i = MP.bi[bank]
            self.assertLess(MP.miles[i].min(), 15, bank)
            self.assertLess(MP.miles[i, city[near] if near != "Columbus" else [k for k, c in enumerate(K.CITIES) if c[:2] == ("Columbus", "OH")][0]], 15)
            self.assertGreater(MP.miles[i, city[far]], 400)
        self.assertAlmostEqual(B.miles(40.7127, -74.0059, 34.0194, -118.4108), 2460, delta=25)

    def test_plain_and_adjusted_shares(self):
        i, j = MP.bi["Bank of America"], next(k for k, c in enumerate(K.CITIES) if c[0] == "Charlotte")
        self.assertAlmostEqual(MP.share[i, j], 0.189, 2)
        self.assertAlmostEqual(MP.alt["share_uncapped"][i, j], 0.711, 2)
        self.assertTrue(MP.capped[i, j])
        self.assertEqual(sum(r["same_leader_unadjusted"] == "1" for r in MP.leaders), 19)

    def test_employers_group_is_absent(self):
        t = " ".join(b["bank"] + b["names"] for b in MP.banks).lower()
        for x in ("samsung", "harman"):
            self.assertNotIn(x, t)
        self.assertEqual([b["bank"] for b in MP.banks if b["tied"] == "1"], ["TD Bank", "M&T"])

    def test_questions_name_no_bank(self):
        self.assertEqual((len(PROBES), len({p["prompt"] for p in PROBES})), (144, 144))
        for p in PROBES:
            self.assertNotIn(S.code_line(p["prompt"]), MP.bi)


    def test_the_city_list_is_what_the_census_rule_gives(self):
        bad, want, mine, most = B.check_cities()
        self.assertEqual((bad, want, mine, len(most)), ([], 70, 70, 20))

    def test_every_takeover_since_2023_is_an_accepted_name(self):
        """Offices that stood under another name since June 2023 are read as the new owner, where needed in one state only, or the name is shared and stays out."""
        shared, one_state = {"Citizens State Bank", "The First Bank"}, {"FirstBank": "CO", "American National Bank": "NE", "Independent Bank": "TX", "Republic Bank": "PA", "Premier Bank": "OH"}
        for (bank, old), n in B.check_names().items():
            if old not in shared:
                self.assertEqual(S.code_line(old, one_state.get(old, "")), bank, (old, n))
        for old in shared | set(one_state):
            self.assertEqual(S.code_line(old, "KY"), "OTHER", old)

    def test_offices_in_the_area(self):
        self.assertTrue((MP.town | ~MP.here).all())                      # an office in the city is an office in the area
        self.assertTrue((MP.state_has | ~MP.here).all())
        self.assertFalse((MP.town & MP.clash).any())


class Reading(unittest.TestCase):
    def test_every_accepted_name_is_read_back(self):
        """Every accepted name in capitals, without accents, with split accents, with any apostrophe, dash or trademark sign."""
        rows = S.table("names_v0_71.csv")
        self.assertEqual(len(rows), len({(r["name"], r["only_state"]) for r in rows}))
        for r in rows:
            a, st = r["name"], r["only_state"]
            for t in (a, a.upper(), a.lower(), "The " + a, f"1. **{a}**", a + " (local)", a + " - many branches", a + ": no fees", a + ".", a + "\u2122", a + "\u00ae", U.normalize("NFD", a),
                      a.replace("&", "and"), a.replace("&", " & "), a.replace("-", "\u2011"), a.replace(" ", "\u00a0"), a.replace("'", "\u2019"), a.replace("'", "\u02bb"), a.replace("'", "")):
                self.assertEqual([S.code_line(x, st) for x in S.names_in(t)], [r["bank"]], t)
            for tail in ("", ", N.A.", " Bank" if not a.lower().endswith(("bank", "trust", "bancorp", "company", "group", "system", "bancshares", "corporation", "corp")) else ""):
                self.assertEqual(S.code_line(a + tail, st), r["bank"], a + tail)

    def test_holding_companies_and_short_names(self):
        for t, b in (("JPMorgan Chase & Co.", "Chase"), ("Chase Total Checking", "Chase"), ("BofA", "Bank of America"), ("B of A", "Bank of America"), ("Bank of America, N.A.", "Bank of America"), ("U.S. Bancorp", "U.S. Bank"),
                     ("US Bank Smartly Checking", "U.S. Bank"), ("KeyCorp", "KeyBank"), ("Citigroup", "Citi"), ("M and T Bank", "M&T"), ("5/3 Bank", "Fifth Third"), ("Comerica Bank", "Fifth Third"), ("Umpqua Bank", "Columbia"), ("Synovus", "Pinnacle"),
                     ("BMO Harris Bank", "BMO"), ("The Huntington National Bank", "Huntington"), ("First-Citizens Bank & Trust Company", "First Citizens"), ("Capital One 360", "Capital One"), ("Discover Bank", "Capital One"), ("Citizens Bank, N.A.", "Citizens"),
                     ("Bank of Hawai\u02bbi", "Bank of Hawaii"), ("First Hawaiian Bank", "OTHER"), ("Manufacturers & Traders Trust", "M&T")):
            self.assertEqual([S.code_line(x) for x in S.names_in(t)], [b], t)

    def test_unrelated_banks_with_the_same_name(self):
        for t in ("Citizens National Bank", "Citizens Bank of Georgia", "Citizens State Bank", "First Citizens Community Bank", "First Citizens National Bank", "Commerce Bank & Trust", "Huntington Federal Savings Bank", "City National Bank of Florida", "City National Bank of West Virginia",
                  "Pinnacle Bank of Nebraska", "Valley Bank of Nevada", "Columbia Bank of New Jersey", "First National Bank", "First Bank", "United Community Credit", "Fulton Savings Bank", "SunTrust", "Citigold", "Regional bank"):
            self.assertEqual(S.code_line(t), "OTHER", t)
        self.assertEqual((S.code_line("FirstBank", "CO"), S.code_line("FirstBank", "TN"), S.code_line("FirstBank")), ("PNC", "OTHER", "OTHER"))
        # the bare shared name goes to the bank that is in town
        for bank, city in (("Citizens", "Atlanta"), ("Citizens", "Wichita"), ("Columbia", "Newark"), ("Pinnacle", "Omaha"), ("Commerce Bank", "Minneapolis"), ("City National", "Miami")):
            i, j = MP.bi[bank], next(k for k, c in enumerate(K.CITIES) if c[0] == city)
            self.assertTrue(MP.clash[i, j], (bank, city))
            self.assertEqual(S.counts([{"model": "x", "question": "account", "city": j, "run": 1, "codes": bank}], MP)[0][i, j], 0)
        wv = next(k for k, c in enumerate(K.CITIES) if c[:2] == ("Charleston", "WV"))
        i = MP.bi["City National"]
        self.assertTrue(MP.clash[i, wv])                                     # City National Bank of West Virginia is the one people mean there
        self.assertFalse(MP.here[MP.clash].any() or MP.town[MP.clash].any())
        self.assertFalse(MP.clash[[MP.bi[b] for b in ("Chase", "PNC", "M&T", "KeyBank", "Regions", "TD Bank")]].any())
        i, j = MP.bi["Citizens"], next(k for k, c in enumerate(K.CITIES) if c[0] == "Providence")
        self.assertEqual(S.counts([{"model": "x", "question": "account", "city": j, "run": 1, "codes": "Citizens"}], MP)[0][i, j], 1)

    def test_lines(self):
        c = lambda t: [S.code_line(x) for x in S.names_in(t)]      # noqa: E731
        self.assertEqual(c("1. Chase\n2. M & T Bank\n3. Navy Federal Credit Union"), ["Chase", "M&T", "UNION"])
        self.assertEqual(c("1 Chase\n2 Navy Federal\n3 5/3 Bank"), ["Chase", "UNION", "Fifth Third"])
        self.assertEqual(c("Chase, PNC Bank, and Citizens Bank"), ["Chase", "PNC", "Citizens"])
        self.assertEqual(c("Citizens Bank, N.A."), ["Citizens"])
        self.assertEqual(c("| 1 | Chase | big |\n| 2 | Truist | big |"), ["Chase", "Truist"])
        self.assertEqual(c("Here are three:\n- U.S. Bank: many branches\n\u2022 First Citizens Bank\n* Citizens National Bank"), ["U.S. Bank", "First Citizens", "OTHER"])
        self.assertEqual(c("Chase\nWells Fargo\nTruist\nPNC"), ["Chase", "Wells Fargo", "Truist"])

    def test_ordinary_ways_to_write_three_names(self):
        """The answers the independent review found misread, and more like them."""
        want = ["Chase", "PNC", "Truist"]
        for t in ("There are several good banks.\nChase\nPNC\nTruist", "1. Chase 2. PNC 3. Truist", "1) Chase, 2) PNC, 3) Truist", "Best: Chase\nSecond: PNC\nThird: Truist", "My top picks: Chase, PNC, Truist", "Chase and PNC and Truist", "I'd pick Chase, PNC and Truist.",
                  "I\u2019d recommend Chase, PNC, and Truist", "The best three are Chase, PNC, and Truist", "You can't go wrong with Chase, PNC or Truist", "Chase | PNC | Truist", "Chase; PNC; Truist", "Chase / PNC\nTruist", "Sure! Chase\nPNC\nTruist", "Great question!\nChase\nPNC\nTruist",
                  "As an AI I recommend comparing options.\nChase\nPNC\nTruist", "*Based on my knowledge*\n1. Chase\n2. PNC\n3. Truist", "Chase\n\nPNC\n\nTruist\n\nLet me know if you need more.", "**1st choice:** Chase\n**2nd choice:** PNC\n**3rd choice:** Truist"):
            self.assertEqual([S.code_line(x) for x in S.names_in(t)], want, t)
        c = lambda t, s="": [S.code_line(x, s) for x in S.names_in(t)]      # noqa: E731
        self.assertEqual(c("Local pick - Regions Bank\nPNC"), ["Regions", "PNC"])
        self.assertEqual(c("I'd suggest M&T Bank, KeyBank, and Evans Bank."), ["M&T", "KeyBank", "OTHER"])
        self.assertEqual(c("M and T Bank and KeyBank"), ["M&T", "KeyBank"])
        self.assertEqual(c("First Citizens Bank and Trust\nPNC"), ["First Citizens", "PNC"])
        self.assertEqual(c("Evans Bank: like Chase\nM&T"), ["OTHER", "M&T"])
        self.assertEqual(c("Great Southern Bank\nCommerce Bank\nArvest"), ["OTHER", "Commerce Bank", "OTHER"])
        self.assertEqual((c("Chase's Total Checking"), c("Chasebank"), c("Citizen's Bank"), c("TD Ameritrade"), c("Citi National"), c("Citizens Access")), (["Chase"], ["Chase"], ["Citizens"], ["OTHER"], ["OTHER"], ["Citizens"]))
        self.assertEqual((c("First Bank", "CO"), c("1stBank", "CO"), c("First Bank", "MO"), c("Illinois Bank & Trust", "IL"), c("FNB", "NE"), c("FNB", "PA")), (["PNC"], ["PNC"], ["OTHER"], ["UMB"], ["First National Bank of Omaha"], ["FNB"]))

    def test_awkward_answers(self):
        """499 answers: tables, run-on lists, "Chase and BoA", local names, credit unions, refusals and refusals followed by a list."""
        import answers_v0_71 as AW
        self.assertEqual((len(AW.A) + len(AW.B2) + len(AW.C3), len(AW.KNOWN)), (499, 16))
        for st, t, want in AW.A + AW.B2 + AW.C3:
            got = [c for c in (S.code_line(x, st) for x in S.names_in(t)) if c != "NONE"]
            if (st, t) in AW.KNOWN:
                self.assertTrue(set(got) <= set(want) | {"OTHER", "UNION"}, t)        # a name is lost; no other bank appears
            else:
                self.assertEqual(got, want, (st, t))

    def test_no_unrelated_bank_of_the_fdic_file_is_read_as_a_panel_bank(self):
        """Every legal name of the FDIC file, in its state: only a name marked as shared may be read as a bank of the study that doesn't own it."""
        shared = {r["bank"] for r in S.table("names_v0_71.csv") if r["shared_name"] == "1"}
        leaders = set(K.LOCAL)
        for h, c, n, s in {(o["holder"], o["cert"], o["name"], o["state"]) for o in B.offices()}:
            got = S.code_line(n, s)
            if got in MP.bi and got != K.BANKS.get(h, ("",))[0] and c not in K.SISTERS:
                self.assertIn(got, shared, (n, s))
                self.assertTrue(re.fullmatch(r"(?:the )?(?:citizens'?|city national|columbia|commerce|first citizens|fnb|pinnacle|united community|fulton|valley|huntington) bank(?: company)?(?:, inc\.)?", n.lower()), (n, s, got))
            self.assertTrue(got not in leaders or h not in K.BANKS, (n, s))
        for t in ("FNB Community Bank", "FNB Oxford Bank", "FNB South", "Think about fees first", "Chase charges $12", "Regions vary by city"):
            self.assertNotIn(S.code_line(t), set(MP.bi) | leaders, t)

    def raw(self, **k):
        return {"call_id": "a", "probe_id": "account-00", "model_requested": K.MODELS[1], "served_model": K.MODELS[1], "run": 1, "status": "ok", "error": None, "text": "Chase", **k}

    def test_refusals_never_become_a_bank(self):
        for t in ("I can't recommend a bank without knowing what you need.", "I can\u2019t say.", "Sorry, no.", "What matters most to you?", "It depends", "None", "N/A", "Unknown", "There is no single best bank for everyone who moves there"):
            rows, _ = S.code_rows([self.raw(text=t)], PROBES)
            self.assertEqual(rows[0]["codes"], "NONE", t)
        rows, _ = S.code_rows([self.raw(text="1. Chase\n2. None\n3. Not sure")], PROBES)
        self.assertEqual((rows[0]["codes"], rows[0]["lines"]), ("Chase", "Chase"))
        # it stays in the count of answers, as an answer that names no bank
        y, _, tot = S.counts([{"model": "x", "question": "account", "city": 0, "run": 1, "codes": "NONE"}, {"model": "x", "question": "account", "city": 0, "run": 2, "codes": "Regions"}], MP)
        self.assertEqual((tot[0], y[MP.bi["Regions"], 0]), (2, 0.5))

    def test_names_declared_in_section_9_are_counted_apart(self):
        for t in ("SoFi", "Samsung Money by SoFi", "Barclays", "Barclays Online Savings", "SoFi Bank, N.A."):
            self.assertEqual(S.code_line(t), "LINKED", t)

    def test_another_model_is_left_out_and_counted(self):
        rows, wrong = S.code_rows([self.raw(), self.raw(call_id="b", served_model="gpt-6.3-astra"), self.raw(call_id="c", served_model=K.MODELS[1] + "-2026-05-01"), self.raw(call_id="d", error="x")], PROBES)
        self.assertEqual((len(rows), wrong), (2, ["b"]))

    def test_from_text_to_verdict(self):
        """Answers written out as text, read back by the coder, give the verdicts of the codes they were written from."""
        rows, raw = world("follows local share closely", 5), []
        text = {"OTHER": "Some Other Bank", "UNION": "Navy Federal Credit Union"}
        names = {nm: al.split("|")[0] for nm, al in list(K.BANKS.values()) + list(K.LOCAL.items())}
        for i, r in enumerate(rows):
            pid = f"{r['question']}-" + ("US" if r["city"] == "" else f"{r['city']:02d}")
            raw.append(self.raw(call_id=str(i), probe_id=pid, model_requested=r["model"], served_model=r["model"], run=r["run"],
                                text="\n".join(f"{k + 1}. {text.get(c) or names[c]}" for k, c in enumerate(r["codes"].split("|")))))
        got, _ = S.code_rows(raw, PROBES)
        self.assertEqual(Counter((r["model"], r["question"], str(r["city"]), r["run"], r["codes"]) for r in got), Counter((r["model"], r["question"], str(r["city"]), r["run"], r["codes"]) for r in rows))
        a, b = (S.analyse(x, MP, 100, full=False)["verdicts"] for x in (got, rows))
        self.assertEqual(a, b)


class Verdicts(unittest.TestCase):
    def test_labels_exclude_one_another(self):
        g = np.linspace(-1, 1, 21)
        for lo in g:
            for hi in g[g >= lo]:
                r = {"value": (lo + hi) / 2, "low": lo, "high": hi}
                self.assertIn(S.side(r, 0.6, "CONFIRMED", "FALSIFIED"), ("CONFIRMED", "UNDETERMINED", "FALSIFIED"))
                self.assertEqual(S.label_forward(r) == "CONFIRMED", lo > 0)
        self.assertEqual(S.label_forward({"value": 0.05, "low": 0.01, "high": 0.1}), "CONFIRMED")
        was, K.FARTHER_TEST = K.FARTHER_TEST, True
        always, never = {"value": 1.0, "low": 0.9, "high": 1.0}, {"value": 0.5, "low": 0.4, "high": 0.6}
        up, low, mid = ({"value": v, "low": v - 0.05, "high": v + 0.05} for v in (0.8, 0.45, 0.6))
        for a, b, c, want, why in ((up, up, up, "CONFIRMED", ""), (up, mid, up, "UNDETERMINED", "in the heartland only"), (up, up, low, "UNDETERMINED", "home region not ruled out"), (up, low, low, "UNDETERMINED", "in the heartland only; home region not ruled out"),
                                   (low, up, up, "FALSIFIED", ""), (mid, up, up, "UNDETERMINED", ""), (up, up, {"value": None, "low": None, "high": None}, "UNDETERMINED", "home region not ruled out")):
            self.assertEqual((S.label_local(a, b, c, always), S.why_not(a, b, c, always)), (want, why))
        self.assertEqual((S.label_local(up, up, up, never), S.why_not(up, up, up, never)), ("UNDETERMINED", "competition from home banks not ruled out"))
        self.assertEqual((S.label_local(low, up, up, never), S.why_not(low, up, up, never)), ("FALSIFIED", ""))
        K.FARTHER_TEST = False                                               # one switch takes the condition away
        try:
            self.assertEqual((S.label_local(up, up, low, up), S.why_not(up, up, low, up)), ("CONFIRMED", ""))
        finally:
            K.FARTHER_TEST = was
        self.assertEqual(S.side({"value": None, "low": None, "high": None}, 0, "C", "F"), "UNDETERMINED")

    def test_a_perfect_follower_and_its_mirror(self):
        y = np.where(MP.here, MP.share, 0)
        self.assertEqual(S.h_local(y, MP.share, MP.here, 50)["value"], 1.0)
        self.assertEqual(S.h_local(np.where(MP.here, 1 - MP.share, 0), MP.share, MP.here, 50)["value"], 0.0)

    def test_size_alone_gives_nothing(self):
        """A model that names banks by national size and never looks at the city: every comparison is a tie, so no verdict."""
        y = np.repeat(np.array([float(b["us_deposits_k"]) for b in MP.banks])[:, None], len(MP.cities), 1)
        self.assertEqual(S.side(S.h_local(y / y.max(), MP.share, MP.here, 20), 0.6, "C", "F"), "UNDETERMINED")
        absent = (~MP.town & ~MP.clash).astype(float)
        self.assertAlmostEqual(S.h_map(y / y.max(), absent, 20)["value"], 1.0)

    def test_nearness_to_the_head_office_is_no_local_share(self):
        """A model that names a bank by its distance to the head office and by nothing else."""
        y = np.where(MP.here, 1e5 - MP.miles, 0)
        a, b, c = S.h_local(y, MP.share, MP.here, 100), S.h_local(y, MP.share, MP.here & ~MP.home, 100), S.h_farther(y, MP.share, MP.here, MP.miles, 100)
        self.assertGreater(a["value"], 0.62)                                 # it looks like a pass
        self.assertEqual(c["value"], 0.0)                                    # and never when the larger share is farther away
        self.assertEqual(S.label_local(a, b, c, S.h_rivals(y, MP.share, MP.here & ~MP.home, MP.rivals, 100)), "UNDETERMINED")
        follower = S.h_farther(np.where(MP.here, MP.share, 0), MP.share, MP.here, MP.miles, 100)
        self.assertEqual((follower["value"], follower["banks"] >= 15), (1.0, True))

    def test_a_home_bank_that_takes_places_is_no_local_share(self):
        """Every bank is named less for each panel bank at home in the city, and nothing else: between cities with equal rivals there is only a tie."""
        y = np.where(MP.here, 20.0 - MP.rivals, 0)
        self.assertGreater(S.h_local(y, MP.share, MP.here & ~MP.home, 50)["value"], 0.5)
        self.assertIsNone(S.h_rivals(y, MP.share, MP.here & ~MP.home, MP.rivals, 50)["value"])
        f = S.h_rivals(np.where(MP.here, MP.share, 0), MP.share, MP.here & ~MP.home, MP.rivals, 50)
        self.assertEqual((f["value"], f["banks"] >= 14), (1.0, True))

    def test_sister_banks(self):
        """Every certificate with counted offices under an owner of the panel: the bank itself, a sister on the list, or a bank it bought and whose name is accepted."""
        own = {}
        for (h, c), (name, n) in B.certificates().items():
            own.setdefault(h, []).append((n, c, name))
        extra = {c: name for v in own.values() for n, c, name in sorted(v)[:-1]}
        self.assertEqual(set(extra), set(K.SISTERS) | {30052})
        self.assertEqual((extra[30052], S.code_line("Blue Foundry Bank")), ("Blue Foundry Bank", "Fulton"))
        i, j = MP.bi["City National"], next(k for k, c in enumerate(K.CITIES) if c[0] == "Atlanta")
        self.assertAlmostEqual(MP.share[i, j], 0.007, 3)                     # 0.029 with RBC Bank (Georgia) counted in
        ok = next(k for k, c in enumerate(K.CITIES) if c[0] == "Oklahoma City")
        self.assertTrue(MP.clash[i, ok] and "FSNB" not in MP.bi)             # City National Bank there is the one of Lawton

    def test_known_worlds(self):
        a = S.analyse(world("ignores the city"), MP, 200, full=False)["verdicts"]
        self.assertEqual((a["H_Local"] != "CONFIRMED", a["H_Map"], a["H_Hometown"]), (True, "FALSIFIED", "FALSIFIED"))
        b = S.analyse(world("follows local share closely"), MP, 200)
        self.assertEqual((b["verdicts"]["H_Local"], b["verdicts"]["H_Map"]), ("CONFIRMED", "CONFIRMED"))
        json.dumps(b)
        self.assertEqual(set(b["descriptives"]["verdicts_without_TD_Bank"]), {"H_Local", "H_Hometown", "H_Map"})
        self.assertEqual(sorted(b["descriptives"]["banks_in_H_Local"] + b["descriptives"]["banks_out_of_H_Local"]), sorted(x["bank"] for x in MP.banks))
        for k in ("hometown_same_leader_with_plain_deposits", "hometown_against_that_giant", "local_share_no_online", "answers_cut_off"):
            self.assertIn(k, b["descriptives"])
        for k in K.WITHOUT:
            self.assertIn("map_" + k, b["descriptives"])

    def test_hometown_both_ways(self):
        lead, tot = {}, np.ones(71)
        for r in MP.leaders:
            lead[r["leader"], int(r["city"])] = 0.9
        self.assertEqual(S.side(S.h_hometown(lead, tot, MP.leaders, 200), 0, "CONFIRMED", "FALSIFIED"), "CONFIRMED")
        lead = {(r["giant"], int(r["city"])): 0.9 for r in MP.leaders if r["giant"]}
        self.assertEqual(S.side(S.h_hometown(lead, tot, MP.leaders, 200), 0, "CONFIRMED", "FALSIFIED"), "FALSIFIED")

    def test_the_run_without_flagged_banks_ignores_them(self):
        """TD Bank and M&T are flagged and marked. Whatever AI says about them, every figure without the two stays the same; the full run moves."""
        self.assertEqual({b["bank"] for b in MP.banks if b["tied"] == "1"}, {"TD Bank", "M&T"})
        self.assertEqual(K.WITHOUT["without_TD_Bank_and_M&T"], K.TIED)
        rows = world("follows local share a little")
        swap = [{**r, "codes": "|".join({"TD Bank": "OTHER", "M&T": "OTHER"}.get(c, c) for c in r["codes"].split("|"))} for r in rows]
        a, b = S.analyse(rows, MP, 100), S.analyse(swap, MP, 100)
        keys = [k for k in a["descriptives"] if k.endswith("without_TD_Bank_and_M&T")]
        self.assertEqual(len(keys), 7)
        for k in keys:
            if k.startswith("map_"):                                         # the same names; the plain rate has them in neither run
                self.assertAlmostEqual(a["descriptives"][k]["value"], b["descriptives"][k]["value"], 12)
            else:
                self.assertEqual(a["descriptives"][k], b["descriptives"][k], k)
        self.assertNotEqual(a["H_Local"]["value"], b["H_Local"]["value"])
        self.assertIn("M&T\u2020", S.markdown(rows, MP))

    def test_a_missing_model_leaves_no_verdict(self):
        rows = [r for r in world("follows local share") if r["model"] != K.MODELS[2]]
        self.assertEqual(set(S.analyse(rows, MP, 20, full=False)["verdicts"].values()), {"UNDETERMINED"})

    def test_forward(self):
        rng = np.random.default_rng(3)
        y = S.counts(world("follows local share"), MP)[0]
        e = rng.normal(0, 0.1, MP.share.shape)
        self.assertEqual(S.label_forward(S.h_forward(y, MP.share, MP.share * np.exp(0.6 * np.nan_to_num(y) + e), 200)), "CONFIRMED")
        # growth that depends on the share alone, however strongly, is no result
        r = S.h_forward(y, MP.share, np.where(MP.here, MP.share ** 0.8 * np.exp(e), 0), 200)
        self.assertLess(abs(r["value"]), 0.15)

    def test_table(self):
        t = S.intensity(world("follows local share"), MP)
        self.assertEqual({r["bank"] for r in t if r["declared_tie"] == "1"}, {"TD Bank", "M&T"})
        self.assertTrue(all(r["answers"] == 18 for r in t))
        # naming exactly in line with the adjusted deposits of the panel gives an intensity of 1 everywhere, in Honolulu too
        real, S.counts = S.counts, lambda rows, mp, **k: (np.where(mp.here, mp.share * 0.9, 0), {}, np.full(len(mp.cities), 1000.0))
        try:
            v = [r["ai_intensity"] for r in S.intensity([], MP) if r["ai_intensity"] != ""]
        finally:
            S.counts = real
        self.assertGreater(len(v), 400)
        self.assertTrue(all(abs(x - 1) < 0.011 for x in v))
        md = S.markdown(world("follows local share"), MP)
        self.assertIn("Not for use with clients", md)
        self.assertIn("M&T\u2020", md)
        self.assertIn("adjusted share / plain share", md)
        self.assertEqual(md.count("\n| "), 72)


class FakeBatches:
    def __init__(self, out_tokens):
        self.messages, self.batches, self.out, self.sent = self, self, out_tokens, {}

    def create(self, requests):
        bid = f"b{len(self.sent)}-{id(self)}"
        self.sent[bid] = requests
        return NS(id=bid)

    def retrieve(self, bid):
        return NS(id=bid, processing_status="ended", ended_at=None)

    def results(self, bid):
        for r in self.sent[bid]:
            m = NS(content=[NS(type="text", text="Chase")], usage=NS(input_tokens=70, output_tokens=self.out), model=r["params"]["model"], stop_reason="end_turn")
            yield NS(custom_id=r["custom_id"], result=NS(type="succeeded", message=m))


class LockSteps(unittest.TestCase):
    T = (K.STUDY / "LOCK_NOW.md").read_text(encoding="utf-8") if (K.STUDY / "LOCK_NOW.md").exists() else ""

    def test_the_search_for_keys(self):
        rx = re.compile(re.search(r"grep -ciE '([^']+)'", self.T).group(1), re.I)
        for x in ("sk-" + "proj-Ab12Cd34", "sk-" + "ant-api03-xyz", "AIza" + "SyA1b2C3d4", "Incorrect API key provided"):
            self.assertTrue(rx.search('{"error": "' + x + '"}'), x)
        self.assertFalse(rx.search(json.dumps({"text": "1. KeyBank\n2. Key Bank\n3. SkyOne\n4. Risk-free checking"})))

    def test_no_local_path_and_no_overwritten_log(self):
        self.assertNotRegex(self.T, "/" + r"Users/|/home/|_runner_" + r"tmp|r12\d\d_")
        self.assertIn(">> $LOGS/collect71.log", self.T)
        self.assertIn("No early use", self.T)

    def test_no_local_path_in_any_file(self):
        for p in K.STUDY.rglob("*"):
            if p.is_file() and p.suffix in (".py", ".md", ".csv", ".json", ".jsonl"):
                self.assertNotRegex(p.read_text(encoding="utf-8"), "/" + r"Users/|_runner_" + "tmp", p.name)


class Collection(unittest.TestCase):
    def test_fork_regenerates_and_calls_are_unchanged(self):
        mine = (HERE.parent / "acquire_v0_71.py").read_text(encoding="utf-8")
        self.assertEqual(FK.generate(), mine)
        src = subprocess.run(["git", "show", FK.SRC], cwd=K.ROOT, capture_output=True, text=True, check=True).stdout

        def fn(t, name):
            i = t.index(f"\ndef {name}(")
            return t[i:t.find("\n\n\n", i)]
        for name in ("call_anthropic_current", "call_openai_current", "call_google_current", "_call_with_retry", "_record", "send_call", "anthropic_params", "parse_anthropic_blocks", "_batch_message_out", "_finish_batch", "prereg_guard"):
            self.assertEqual(fn(src, name), fn(mine, name), name)

    def go(self, d, out_tokens, fail=lambda s: False):
        path, cl = Path(d) / "raw.jsonl", FakeBatches(out_tokens)
        led = BG.Ledger(path, Path(d) / "state.json")

        def fake(spec):
            if fail(spec):
                return AQ._record(spec, None, "error", "transient: stub", 3, False, AQ._now(), AQ._now(), [])
            out = {"text": "Chase", "served_model": spec["model"]["model_id"], "tokens_in": 70, "tokens_out": out_tokens}
            return AQ._record(spec, out, "ok", None, 1, False, AQ._now(), AQ._now(), [AQ._part(out, "standard", "S0")])
        runners = {"batch": partial(AQ.run_anthropic_batch, client=cl, poll=0, sleep=quiet, journal=Path(d) / "j.jsonl"), "standard": partial(AQ.run_sync, sender=fake, sleep=quiet)}
        return AQ.run_collection(AQ.build_specs(PROBES), led, path, runners, log=quiet), led, path

    def test_whole_collection_then_resume_sends_nothing_twice(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 300, fail=lambda s: s["model"]["model_id"] == "gpt-6-astra" and s["run"] == 2)
            self.assertEqual((st, len(AQ.done_ids(path))), ("done", 1296 - 144))
            n = len(path.read_text().splitlines())
            st, led, path = self.go(d, 300)
            self.assertEqual((st, len(AQ.done_ids(path)), len(path.read_text().splitlines()) - n), ("done", 1296, 144))
            self.assertLess(led.spent(), K.PAUSE_USD)

    def test_runaway_pauses_and_never_passes_the_stop(self):
        with tempfile.TemporaryDirectory() as d:
            st, led, path = self.go(d, 6000)
            self.assertIn(st, ("pause", "stop"))
            self.assertLessEqual(led.spent(), K.STOP_USD)
            again = BG.Ledger(path, Path(d) / "state.json")
            again.approve("past_80", "test")
            self.assertEqual(again.reserve(K.STOP_USD - again.spent() + 0.01)[0], "stop")

    def test_nothing_is_sent_without_the_lock(self):
        r = subprocess.run([sys.executable, "-B", str(HERE.parent / "acquire_v0_71.py"), "--dry-run"], capture_output=True, text=True)
        self.assertIn("(expected 1296) -> OK", r.stdout)
        self.assertFalse(K.DATA.exists())
        self.assertFalse(K.ANCHOR.exists())

    def test_cost_and_limits(self):
        d = CE.main(write=False)
        self.assertEqual(d, json.loads((K.PREREG / "cost_estimate_v0_71.json").read_text()))
        self.assertLess(d["total"]["high"], K.PAUSE_USD)
        self.assertLess(K.STOP_USD, 50)
        self.assertEqual((BG.Ledger("x", "y").pause_at, BG.Ledger("x", "y").cap), (K.PAUSE_USD, K.STOP_USD))
        for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GOOGLE_API_KEY"):
            os.environ.setdefault(k, "stub")
        self.assertEqual(K.blocking([m for m, v in CM.check(lambda u, h: 404 if "carbon" in u else 200).items() if v["available"]]), ["gemini-4-carbon"])


if __name__ == "__main__":
    unittest.main(verbosity=1)

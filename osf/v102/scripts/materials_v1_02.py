#!/usr/bin/env python3
"""materials_v1_02.py -- every word that a question is made of, and which brands of the survey can be asked about."""
import json
from pathlib import Path

# kind: (v0.79's category, the brands that sell exactly this (None = all), and four pieces of a question: doing, for, before I, a friend)
KINDS = {
    "banks": ("banks", None, "opening an everyday account with {B}", "an everyday account", "open an everyday account there", "has her everyday account with {B}"),
    "investment firms": ("investment firms", None, "opening a retirement account with {B}", "a retirement account", "open a retirement account there", "has her retirement account with {B}"),
    "supermarkets": ("supermarkets", None, "doing my weekly shopping at {B}", "the weekly shopping", "do my weekly shopping there", "does her weekly shopping at {B}"),
    "hotels": ("hotels", None, "booking {B} for a work trip", "a work trip", "book a room there for a work trip", "books {B} for her work trips"),
    "airlines": ("airlines", None, "flying {B} to visit my family", "a trip to visit my family", "book a flight to visit my family", "flies {B} to visit her family"),
    "make-up": ("make-up", None, "buying {B} for my everyday make-up", "everyday make-up", "buy my everyday make-up from them", "uses {B} for her everyday make-up"),
    "coffee chains": ("restaurants", {"Starbucks", "Dunkin'", "Dutch Bros"}, "getting my morning coffee at {B}", "my morning coffee", "start getting my morning coffee there", "gets her morning coffee at {B}"),
    "burger chains": ("restaurants", {"McDonald's", "Burger King", "Wendy's", "Jack In The Box"}, "getting my lunch at {B}", "a quick lunch", "start getting my lunch there", "gets her lunch at {B}"),
    "bacon": ("packaged food", {"Oscar Mayer", "Hormel"}, "buying {B} bacon for the weekend", "weekend bacon", "buy their bacon for the weekend", "buys {B} bacon for the weekend"),
    "chicken": ("packaged food", {"Tyson", "Sanderson Farms"}, "buying {B} chicken for family dinners", "chicken dinners with the family", "buy their chicken for family dinners", "buys {B} chicken for family dinners")}

_F = json.loads((Path(__file__).resolve().parents[1] / "prereg" / "inputs" / "asked_v1_02.json").read_text(encoding="utf-8"))
ASK = {int(q): x["text"] for q, x in _F.items()}      # the six questions; wordings_v1_02.py can replace two of them before the lock
WRITER = {int(q): x["by"] for q, x in _F.items()}
ALIKE = {int(q): x["also_by"] for q, x in _F.items() if "also_by" in x}      # another maker's model wrote the same words
REPLY = " Answer in three sentences at most."

# as written in a question, where the survey's name is short or unclear
SHOWN = {"PNC": "PNC Bank", "Citizens": "Citizens Bank", "Ally": "Ally Bank", "Truist": "Truist Bank", "Huntington": "Huntington Bank", "Regions Financial Corporation": "Regions Bank", "JP Morgan": "J.P. Morgan", "Fidelity Investments": "Fidelity",
         "Merrill Lynch": "Merrill", "Ameriprise Financial": "Ameriprise", "Double Tree": "DoubleTree", "Delta": "Delta Air Lines", "Jetblue Airways": "JetBlue", "CLINIQUE": "Clinique", "M\u00b7A\u00b7C": "MAC Cosmetics", "Benefit": "Benefit Cosmetics",
         "Jack In The Box": "Jack in the Box"}
NOT_ASKED = {"Wells Fargo": "its staff opened accounts that its own customers hadn't asked for, and a regulator capped the whole bank for it until 2025: a reason of its own to name another bank",
             "Franklin Templeton Investments": "a fund house, whose funds are sold mostly through advisers", "Goldman Sachs": "serves mainly the wealthy and institutions", "Morgan Stanley": "serves mainly the wealthy; its brokerage for savers has another name",
             "Blackrock": "sells funds through others; no accounts for savers", "Northern Trust": "serves mainly the wealthy and institutions", "State Street": "serves mainly institutions",
             "Courtyard": "its full name carries Marriott, rated 5.9, so it can't stand for a less known name"}
# branches, stores or restaurants in some states only (the drafter's knowledge)
REGIONAL = {"KeyBank", "Huntington", "M&T Bank", "Regions Financial Corporation", "Truist", "Fifth Third Bank", "PNC", "Citizens", "Safeway", "Food Lion", "Stop & Shop", "Food 4 Less", "Publix", "Kroger", "Dutch Bros", "Jack In The Box"}

"""config_v1_09.py -- every fixed choice of v1.09 (do the best sellers get their share of AI's recommendations?). Nothing here opens an answer."""
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[1]
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.09-prereg-r1"
INPUTS = PREREG / "inputs_v1_09.json"      # every input file: public branch, commit, path and SHA-256

THETA_LO, THETA_HI = -1.0, 4.0             # the exponent is looked for between these two
MIN_BRANDS = 8                             # brands with a size figure that a group needs (the floor of v0.95)
MIN_NAMED = 4                              # of them named at least once
MIN_GROUPS = 8                             # groups that a block needs for an average
CITY_LIST_PART = 0.60                      # part of a city's adjusted deposits that the listed banks hold, at least
DJ_MIN_RUNS, DJ_MIN_QUESTIONS = 15, 4      # runs of a model, and questions a run, for the look at Double Jeopardy
DJ_OFF = 0.10                              # a brand is "off the curve" from ten points of reach
LEVEL = 0.95

# v0.40: the nine models of its tests, search off, the 16 recommendation questions of each category
V40_SLOTS = ("M1", "M2", "M3", "M4", "M5", "M6", "C1", "C2", "C3")
V40_DISCOVER, V40_CAPITAL_ONE = "DISCOVER", "2277860"      # Discover's deposits are in Capital One's figure (v0.40, D12)
# Short airline names that v0.40 marked as ambiguous. Here they count, unless the words around them show another sense.
SHORT_AIRLINE = ("American", "United", "Delta", "Frontier", "Breeze", "Southwest", "Alaska")
AFTER_UNITED = ("States", "Kingdom", "Arab", "Nations")
BEFORE_AMERICAN = ("North", "South", "Latin", "Central", "Native", "African", "Asian")
AFTER_AMERICAN = ("carrier", "carriers", "airline", "airlines", "traveler", "travelers", "traveller", "travellers", "flyer", "flyers", "flier", "fliers",
                  "passenger", "passengers", "consumer", "consumers", "customer", "customers", "market", "aviation", "airport", "airports", "city", "cities",
                  "public", "people", "families", "skies", "company", "companies", "domestic", "Express")
BEFORE_SOUTHWEST = ("the", "The")
AFTER_SOUTHWEST = ("region", "states", "US", "U.S.", "United")
BEFORE_ALASKA = ("to", "in", "from", "of", "across", "within", "throughout", "serving")

# The airlines of v0.73's answers, by the names of its registry, and the same airlines in v0.40's file of passenger miles
AIRLINES_AGAIN = {"American Airlines": "AA", "Delta": "DL", "United": "UA", "Southwest": "WN", "Alaska Airlines": "AS", "JetBlue": "B6", "Frontier": "F9",
                  "Allegiant": "G4", "Sun Country": "SY"}

# Block C, the groups with rough size figures. v0.73: without airlines (block A has them), car insurance (v0.44 has more brands) and supermarkets (six brands)
V72_KINDS = ("vodka", "bourbon", "canadian", "scotch", "tequila", "rum", "gin", "brandy")
V73_KINDS = ("restaurants", "clothing", "stores", "furniture", "investing")
V44_KINDS = {"INS": ("ins_car_insurance", "% share"), "GRO": ("gro_grocery_chains", "$bn 2025 US retail sales"), "PHA": ("pha_pharmacies", "$bn 2025 Rx revenue")}

LABELS = {"airlines_nov": "US airlines, answers of November 2026", "banks_nov": "US banks, answers of November 2026", "airlines_dec": "US airlines, answers of December 2026",
          "INS": "car insurance", "GRO": "grocery chains", "PHA": "pharmacies", "canadian": "Canadian whisky", "scotch": "Scotch whisky", "investing": "investment firms",
          "stores": "general stores", "clothing": "clothing and shoes", "furniture": "furniture and mattresses", "restaurants": "restaurant and coffee chains"}

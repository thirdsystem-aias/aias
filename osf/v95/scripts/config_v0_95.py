"""config_v0_95.py -- every fixed number of v0.95 (how closely AI naming follows a brand's size). Nothing here opens a figure."""
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[1]
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
INPUTS = PREREG / "inputs"
PREREG_TAG = "v0.95-prereg-r1"

LEVEL = 0.95
MIN_BRANDS = 8
MIN_NAMED = 4              # a set in which fewer brands are ever named gives no order
MIN_SETS, MIN_STUDIES = 10, 5
REL_NAMING, REL_SIZE = 0.72, 0.80        # both from v0.67's registration
SEED = 950001

# Public commits. Every input is read from one of them.
AT = {"v0.26": "0af9cb919720", "v0.40": "bb0b8030c636", "v0.44": "0af9cb919720", "v0.67": "08b6e3b9e250", "v0.72": "11f515c721c8", "v0.73": "bbc0fb076ede"}

# set: (study, family, kind, reach of the size measure, size measure, part)
# part: main = one set for each independent group of brands; twin = the same brands again; wide = size isn't measured in sales
SETS = {
    "airlines": ("v0.40", "airlines", "service", "US", "share of passenger miles", "main"),
    "banks": ("v0.40", "banks", "service", "US", "share of deposits", "main"),
    "car makes": ("v0.67", "cars", "goods", "US", "US sales", "main"),
    "fast food": ("v0.67", "restaurants", "service", "US", "US sales", "main"),
    "car insurance": ("v0.44", "insurance", "service", "US", "US premiums", "main"),
    "grocery": ("v0.44", "grocery", "service", "US", "US sales", "main"),
    "pharmacies": ("v0.44", "pharmacies", "service", "US", "prescription revenue", "main"),
    "clothing": ("v0.73", "apparel", "service", "company", "company sales", "main"),
    "stores": ("v0.73", "apparel", "service", "company", "company sales", "main"),
    "furniture": ("v0.73", "furniture", "goods", "company", "company sales", "main"),
    "investing": ("v0.73", "investing", "service", "company", "company revenue", "main"),
    **{k: ("v0.72", k, "goods", "one state", "liters sold in Iowa", "main") for k in ("vodka", "bourbon", "canadian", "scotch", "tequila", "rum", "gin", "brandy")},
    **{k: ("v0.26", k, "goods", "one shop", "Amazon sales rank", "main") for k in ("kitchen knives", "headphones", "skincare", "cosmetics")},
    "airlines (v0.73)": ("v0.73", "airlines", "service", "company", "company sales", "twin"),
    "car insurance (v0.73)": ("v0.73", "insurance", "service", "company", "company sales", "twin"),
    "supermarkets (v0.73)": ("v0.73", "grocery", "service", "company", "company sales", "twin"),
    "restaurants (v0.73)": ("v0.73", "restaurants", "service", "company", "company sales", "twin"),
    "fast food (v0.44)": ("v0.44", "restaurants", "service", "US", "US sales", "twin"),
    "clothing and department stores (v0.44)": ("v0.44", "apparel", "service", "US", "US sales", "twin"),
    "hotels": ("v0.44", "hotels", "service", "US", "locations, then rooms", "wide"),
    "convenience stores": ("v0.44", "convenience", "service", "US", "number of stores", "wide"),
    "fashion": ("v0.44", "fashion", "goods", "world", "brand value, then a popularity index", "wide"),
}
PRINTED = {"airlines", "banks", "car makes", "fast food"}        # the correlation is taken as published; the brands' figures aren't copied here

# The 21 ranks of v0.26 that belong to another maker's product, by the titles in its public file
NOT_OWN = {"kitchen knives": ["Shun", "Sabatier", "New West KnifeWorks", "CCK Chan Chi Kee", "Sunlong", "Au Nain", "Hengtai"],
           "headphones": ["Grado", "ZMF Headphones", "Spirit Torino", "Dan Clark Audio"],
           "skincare": ["Dior Beauty", "Rare Beauty", "SkinCeuticals", "Cetaphil"],
           "cosmetics": ["Tom Ford Beauty", "Chantecaille", "Fenty Beauty", "Haus Labs", "Pat McGrath Labs", "Kylie Cosmetics"]}

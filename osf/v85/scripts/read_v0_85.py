#!/usr/bin/env python3
"""read_v0_85.py -- which brands an answer names, by rule (section 3). No model and no person codes an answer.
--write   prereg/spellings_v0_85.csv, the list of accepted spellings"""
import csv
import io
import re
import sys
import unicodedata

import config_v0_85 as K

ALSO = {"Mercedes-Benz": ["mercedes", "mercedes benz"], "Chevrolet": ["chevy"], "Volkswagen": ["vw"], "Land Rover": ["range rover"], "Alfa Romeo": ["alfa"], "Lamborghini": ["lambo"], "Mini": ["mini cooper"], "Infiniti": ["infinity"],
        "McDonald's": ["mcdonalds"], "Wendy's": ["wendys"], "Arby's": ["arbys"], "Domino's": ["dominos"], "Papa John's": ["papa johns"], "Dunkin'": ["dunkin", "dunkin donuts"], "Popeyes": ["popeye s"],
        "Chipotle": ["chipotle mexican grill"], "KFC": ["kentucky fried chicken"], "Panera Bread": ["panera"], "Sonic Drive-In": ["sonic"], "Raising Cane's": ["raising canes", "canes", "cane s"], "Jersey Mike's": ["jersey mikes"],
        "Culver's": ["culvers"], "Little Caesars": ["little caesar s", "little caesar"], "Zaxby's": ["zaxbys"], "Jimmy John's": ["jimmy johns"], "Five Guys": ["5 guys"], "In-N-Out Burger": ["in n out", "in and out", "in and out burger"],
        "Hardee's": ["hardees"], "Carl's Jr.": ["carls jr", "carl s junior"], "Dutch Bros": ["dutch brothers", "dutch bros coffee"], "Firehouse Subs": ["firehouse"], "Marco's Pizza": ["marcos pizza", "marco s"],
        "McAlister's Deli": ["mcalisters deli", "mcalister s", "mcalisters"], "Freddy's": ["freddys"], "Checkers/Rally's": ["checkers", "rally s", "rallys", "checkers and rally s", "checkers and rallys"],
        "Church's Chicken": ["churchs chicken", "church s", "churchs", "church s texas chicken"], "Auntie Anne's": ["auntie annes", "auntie anne"], "Tim Hortons": ["tim horton s", "tim horton", "tims"], "Dairy Queen": ["dq"],
        "Chick-fil-A": ["chick fil a", "chickfila"], "Domino's Pizza": [], "Burger King": ["bk"], "Jack in the Box": ["jack in the box"], "Qdoba": ["qdoba mexican eats"], "Bojangles": ["bojangle s"], "Tropical Smoothie Cafe": ["tropical smoothie"],
        "Farmers Insurance": ["farmers"], "American Family Insurance": ["american family", "amfam"], "Auto-Owners Insurance": ["auto owners"], "Erie Insurance": ["erie"], "Mercury Insurance": ["mercury"], "Sentry Insurance": ["sentry"],
        "The Hartford": ["hartford"], "Shelter Insurance": ["shelter"], "NJM Insurance": ["njm", "new jersey manufacturers"], "COUNTRY Financial": ["country financial"], "Liberty Mutual": ["liberty"], "State Farm": ["statefarm"],
        "Marriott": ["marriott bonvoy", "bonvoy"], "Hilton": ["hampton", "hampton inn", "hilton honors"], "Hyatt": ["world of hyatt"], "IHG": ["intercontinental", "holiday inn"], "Choice Hotels": ["comfort inn"], "Motel 6": ["motel six"],
        "Four Seasons": ["four seasons hotels and resorts"], "Best Western": [], "Red Roof": ["red roof inn"], "Club Quarters": [], "Wyndham": ["la quinta", "days inn", "super 8"],
        "United": ["united airlines"], "Delta": ["delta air lines", "delta airlines"], "Southwest": ["southwest airlines"], "American Airlines": ["american"], "JetBlue": ["jet blue"], "Alaska Airlines": ["alaska"], "Sun Country": [],
        "Frontier": ["frontier airlines"], "Allegiant": ["allegiant air"],
        "Jack Daniel's": ["jack daniels", "jack daniel"], "Hendrick's": ["hendricks"], "Patrón": ["patron tequila"], "Rémy Martin": ["remy"], "Bacardi": [], "Casamigos": [], "The Balvenie": ["balvenie"], "St. George Spirits": ["st george"],
        "Fernet-Branca": ["fernet"], "Johnnie Walker": ["johnny walker"],
        "Levi's": ["levis", "levi strauss", "levi"], "Lands' End": ["lands end"], "Tilly's": ["tillys"], "The Children's Place": ["children s place", "childrens place"], "Carter's": ["carters"], "Ralph Lauren": ["polo ralph lauren", "polo"],
        "Columbia": ["columbia sportswear"], "Under Armour": ["under armor"], "Victoria's Secret": ["victorias secret"], "J.Jill": ["jjill"],
        "T.J. Maxx": ["tj maxx", "tjmaxx"], "Ross Dress for Less": ["ross"], "Macy's": ["macys"], "Kohl's": ["kohls"], "Dillard's": ["dillards"], "JCPenney": ["jc penney", "j c penney", "jcpenneys"],
        "Saks Fifth Avenue": ["saks"], "Burlington": ["burlington coat factory"], "Abercrombie & Fitch": ["abercrombie", "abercrombie and fitch"], "American Eagle": ["american eagle outfitters"], "Gap": ["the gap"], "Lululemon": ["lululemon athletica"]}
# more spellings of single words that are common words too; they count anywhere in a short answer, and only with a capital in a long one
LONG = 12          # words: above this an answer is prose
NOBODY = re.compile(r"^(none|no (brand|company|chain|one|name|store|airline|specific|particular|single)|nothing|nobody|n a|not sure|unknown|unsure|i (do not|don t|dont|can t|cannot|m not)|there (is|isn t))\b")
FILL = set("the a an brand brands company chain is it s its answer my pick recommendation recommend i i d would choose suggest suggestion go with for and or name best choice maybe possibly perhaps also from by of group motors motor inc co corp corporation".split())


def bare(s, low=True):
    """No accents, raised figures, link addresses or signs; an apostrophe, a dash or any other sign ends a word."""
    s = re.sub(r"[\u00b9\u00b2\u00b3\u2070-\u209f\u00ae\u2122]", " ", str(s))
    s = re.sub(r"\[([^\]\n]*)\]\([^)\n]*\)", r"\1", s)
    s = re.sub(r"https?://\S*?(?=[\u2014\u2013,|)\s]|$)", " ", s)
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).replace("&", " and ")
    s = re.sub(r"[^A-Za-z0-9]+", " ", s).strip()
    return s.lower() if low else s


def spellings(brand):
    return {bare(brand)} | {bare(x) for x in ALSO.get(brand, [])}


_CACHE = {}


def table():
    if not _CACHE:
        for r in csv.DictReader((K.PREREG / "inputs" / "naming_v0_85.csv").open(encoding="utf-8")):
            for s in sorted(spellings(r["brand"])):
                _CACHE.setdefault(r["kind"], {})[tuple(s.split())] = r["brand"]
        for r in csv.DictReader((K.PREREG / "assets_v0_85.csv").open(encoding="utf-8")):
            for s in sorted(spellings(r["owner"])) if r["owner"] else ():
                _CACHE[r["kind"]].setdefault(tuple(s.split()), r["owner"])
        j = K.DATA / "joins_v0_85.csv"      # spellings found in the list of other names, written and committed before the score
        for r in csv.DictReader(j.open(encoding="utf-8")) if j.exists() else ():
            _CACHE[r["kind"]][tuple(r["spelling"].split())] = r["brand"]
    return _CACHE


def spellings_file():
    """prereg/spellings_v0_85.csv: every accepted spelling, as the reader sees it."""
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["kind", "spelling", "brand"])
    w.writerows([k, " ".join(s), b] for k, t in table().items() for s, b in t.items())
    return f.getvalue()


def brand_in(piece, kind, prose):
    """The first brand of the kind in a piece of an answer; of two that start at the same word, the longer spelling."""
    t, w = table()[kind], bare(piece, low=False).split()
    low = [x.lower() for x in w]
    for i in range(len(w)):
        for n in range(min(6, len(w) - i), 0, -1):
            b = t.get(tuple(low[i:i + n]))
            if b and (not prose or w[i][0].isupper() or w[i][0].isdigit()):
                return b
    return None


def protect(text, kind):
    """Brand names with an "and", a comma or a slash inside are kept in one piece."""
    for a, b in (("Abercrombie & Fitch", "Abercrombie Fitch"), ("Abercrombie and Fitch", "Abercrombie Fitch"), ("Checkers/Rally's", "Checkers"), ("Checkers and Rally's", "Checkers"), ("Checkers & Rally's", "Checkers"),
                 ("In-and-Out", "In-N-Out"), ("In and Out", "In-N-Out")):
        text = re.sub(re.escape(a).replace("'", "['\u2019]"), b, text, flags=re.I)
    return text


def names(text, kind):
    """Every brand an answer names, in order, once each. A brand that isn't on the kind's list comes as "other: ...". No brand: an empty list."""
    text = re.sub(r"(?im)^\W*n/a\b", "none", protect(str(text), kind))
    prose = len(bare(text).split()) > LONG
    out = []
    for piece in re.split(r"[\n,;|/]|\s+(?:and|or)\s+|\s&\s|(?<=[a-z]{3})\.\s+", re.sub(r"\[([^\]\n]*)\]\([^)\n]*\)", r"\1", re.sub(r"https?://[^\s\u2014\u2013,|)]*", " ", text))):
        b = brand_in(piece, kind, prose)
        if b is None:
            w = bare(piece)
            left = [x for x in w.split() if x not in FILL]
            if "".join(left).isdigit() or len("".join(left)) < 2 or NOBODY.match(w) or prose:      # a list number, a stray letter, "none", or a sentence
                continue
            b = "other: " + w
        if b not in out:
            out.append(b)
    return out


def first(text, kind):
    n = names(text, kind)
    return n[0] if n else ""


if __name__ == "__main__":
    if sys.argv[1:] != ["--write"]:
        sys.exit(__doc__)
    (K.PREREG / "spellings_v0_85.csv").write_text(spellings_file(), encoding="utf-8")

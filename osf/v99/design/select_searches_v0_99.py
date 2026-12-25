#!/usr/bin/env python3
"""select_searches_v0_99.py -- repeats the program's part of the choice of searches from Amazon's own files and compares it with prereg/searches_read_v0_99.csv.
Usage: select_searches_v0_99.py FOLDER     with shopping_queries_dataset_examples.parquet and shopping_queries_dataset_sources.csv
(github.com/amazon-science/esci-data, Apache License 2.0; SHA-256 below). Needs pandas and pyarrow. The rest of the choice is reading, and its result
stands in the same table, by Amazon's number of the search."""
import csv
import hashlib
import re
import sys
import warnings
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SHA = {"shopping_queries_dataset_examples.parquet": "4a735b693b4a424a6fc67f5be6e4c811495c488bbf66d02a602d308b2744263a", "shopping_queries_dataset_sources.csv": "a5fed8ecc016443de40bf3c63098f0e3f23bbe4daa4236f1c38b8c3184778c50"}
# words that bring a search into a category
IN = {
    'jeans': r"\b(jeans?|denims?|jeggings?)\b",
    'makeup': r"\b(make ?up|mascaras?|lip ?sticks?|lip ?gloss(es)?|lip ?liners?|lip ?(stain|tint)s?|eye ?liners?|eye ?shadows?|foundation|concealers?|blush(es)?|bronzers?|highlighters?|eye ?brow (pencil|gel|pen|powder|pomade)s?|brow (pencil|gel|pen|pomade)s?|setting (powder|spray)|face (powder|primer)|bb cream|cc cream|cosmetics?)\b",
    'jackets': r"\b(jackets?|parkas?|wind ?breakers?|anoraks?|rain ?coats?|puffer|winter coats?|snow coats?|ski coats?|down coats?)\b",
    'skincare': r"\b(skin ?care|moisturi[sz]ers?|serums?|face (wash|cream|cleanser|lotion|mask|oil|scrub|toner|moisturi[sz]er)|facial (cleanser|wash|moisturi[sz]er|cream|serum|oil|toner|scrub|mask|lotion)|cleansers?|toners?|sun ?screens?|sun ?block|eye cream|night cream|day cream|retinol|retinoid|hyaluronic|niacinamide|vitamin c (serum|cream)|anti[ -]?aging|wrinkle|acne|body lotion|hand cream|exfoliat\w+|face|skin)\b",
    'mattresses': r"\b(mattress(es)?)\b",
    'cookware': r"\b(cook ?ware|frying pans?|fry pans?|skillets?|sauce ?pans?|saute pans?|stock ?pots?|dutch ovens?|pots and pans|pots? (and|&) pans?|pans? sets?|pots? sets?|woks?|cooking (pots?|pans?)|griddle pans?|grill pans?|non ?stick pans?|omelet\w* pans?|egg pans?|crepe pans?|cast iron|braiser|casserole (pot|dish)|pans?|pots?)\b",
    'luggage': r"\b(luggages?|suit ?cases?|carry[ -]?ons?|travel bags?|duff(el|le)s?( bags?)?|garment bags?|weekender( bag)?|trolley bag|spinner)\b",
    'shampoo': r"\b(shampoos?)\b",
}
# words that show another product
OTHER = {
    'jeans': r"jackets?|coats?|shorts?\b|skirts?|dress\b|overalls?|capris?|shirts?|tops\b|jumper|hangers?|accessories|patch\b|dye|paint|purses?|belts?|tape|scrub|vest|best\b|outfit|set\b|hat\b|basquiat|lully|rosenthal|oysters|jeggings?|fress|pants for women jeans|clothing|joggers",
    'jackets': r"potato|cat\b|dog|dust|book|water ?jackets?|\blife jackets?|life vest|folder|record|full metal|hanger|patch|kettle|heat|pipe|keyboard|lamp|yellow jackets?|jacket for (dogs|ps)|dresser|tank|barrel|wire|insulation jacket|engine|cylinder|dvd|movie|sewing|pattern|repair|lego",
    'skincare': r"brush|makeup remover|mirror|toy|costume|halloween|watch|clock|wall|phone|case|covers?|cat\b|dogs?\b|razor|shav|cutter|wipes?|towels?|masks? (for )?(kids|covid|reusable|washable|cotton|disposable)|masks?\b|shields?|skins\b|guitar|laptop|controller|carpet|printer|ink\b|hdmi|book|dvd|car\b|knife|tape|shirt|leggings|hair|nail|foot|feet|face ?plate|face ?book|foundation|paint|concealer|powder|primer|blush|contour|sheets?|supplement|gummies|capsules|pills|vitamins?$|drum|leather|lamp|light|led\b|tool|roller|steamer|vacuum|stickers?|decal|clown|bleach|ps4|xbox|switch|suit|gloves?|socks?|tights|poster|plush|scarf|bandana|neck gaiter|tint|toner cartridge|cartridge|brother|hp\b|canon|chicken|potato|onion|fruit|pork|sausage|doll|baby",
    'mattresses': r"toppers?|pads?\b|protectors?|covers?|sheets?|air\b|inflatable|blow ?up|crib|bassinet|futons?|camping|cot\b|frames?|bedframe|christmas|storage|slipping|layer|playard|pack n play|rocking|and mattress|with mattress|hideabed|bed and|suv|with car pump|kids play|cooling and heating",
    'cookware': r"cake|bak(e|ing)|bread|loaf|pie\b|pies|muffin|cup ?cake|pizza|bundt|plant|flower|cactus|succulent|bonsai|bonzai|orchid|tea ?pots?|tea\b|coffee|moka|instant|insta|crock|slow cooker|pressure|electric|neti|nettie|dust|broom|oil (drain )?pans?|drip|litter|holders?|lids? (for|only)|organizer|rack|protectors?|cleaner|remover|brush|recipes?|cookbooks?|peter pan|sheet|tart|quiche|madeleine|cheese|paint|sticker|costume|necklace|jigsaw|toys?|play|kids|doll|garden|seed|tree|saucer|drain|koi|water|shower|washer|toilet|smoking|foil|disposable|aluminum pans|hangers?|handles?|roast|donut|egg cooker|passat|engine|motor|critter|sill|book|ornament|planters?|terracotta|clay|expresso|liners?|splatter|mats?\b|markers?|air fryer|fondue|chaf|steam table|pot-|potey|houseplant|peat|nursery|cauldron|wax|melting|resin|jam|cat\b|dog|bbq|grate|bath",
    'luggage': r"tags?\b|locks?|covers?|straps?|scale|wheels?|rack|carts?|handles?|organizer|cubes|fidget|hub|fishing|lure|toy|spice|parts|lazy|gym|sports?|tactical|golf|diaper|cosmetic|makeup|toiletry|jewelry|dog|cat\b|pet\b|cooler|bike|car\b|motorcycle|doll|barbie|costume|belt|replacement|stickers?|vacuum|shoe bag",
    'shampoo': r"dog|cat\b|puppy|pet\b|carpet|car\b|horse|bottles?|dispenser|brush|bowl|chair|sink|cape|scrubber|massager|holder|upholstery|rug|lice|dogs|pets|cats|basin|beard|baby|auto|foam gun|tray",
}


def bag(s):
    s=re.sub(r"[^a-z0-9. ]"," ",s.lower().replace("'","").replace("’",""))
    for a,b in (("lip gloss","lipgloss"),("lip stick","lipstick"),("eye shadow","eyeshadow"),("eye liner","eyeliner"),("make up","makeup"),("rain coat","raincoat"),("wind breaker","windbreaker"),("sun screen","sunscreen"),("sun block","sunblock"),("skin care","skincare"),("sauce pan","saucepan"),("suit case","suitcase"),("carry-on","carry on"),("eskimo","eskimo")): s=s.replace(a,b)
    st=set("size sized for and with a an the of in to on".split())
    f=lambda w:{'women':'woman','womens':'woman','womans':'woman','ladies':'woman','lady':'woman','mens':'man','men':'man','jean':'jean','jeans':'jean'}.get(w,{'duffle':'duffel','duffles':'duffel','mattresses':'mattress','eyeshadows':'eyeshadow','pallet':'palette','highwaisted':'waisted'}.get(w) or w[:-1] if len(w)>3 and w.endswith('s') and not w.endswith('ss') else w)
    return ' '.join(sorted({f(w) for w in s.split() if w not in st}))


def program(folder):
    import pandas as pd
    for f, s in SHA.items():
        if hashlib.sha256((folder / f).read_bytes()).hexdigest() != s:
            sys.exit(f"STOP: {f} is another version")
    t = pd.read_parquet(folder / "shopping_queries_dataset_examples.parquet", columns=["query", "query_id", "product_locale"])
    q = t[t.product_locale == "us"][["query_id", "query"]].drop_duplicates().merge(pd.read_csv(folder / "shopping_queries_dataset_sources.csv"), how="left", on="query_id").sort_values("query_id")
    q = q[q.source != "nlqec"]
    names = list(csv.DictReader((HERE.parent / "v80/prereg/names_v0_80.csv").open(encoding="utf-8")))
    out = {}
    for c in IN:
        b = sorted({x.lower().replace("'", "") for r in names if r["category"] == c for x in (r["name"], r["brand"]) if len(x) > 2}, key=lambda x: (-len(x), x))
        rb, seen = re.compile(r"\b(" + "|".join(map(re.escape, b)) + r")s?\b"), set()
        for i, s in zip(q.query_id, q["query"].astype(str)):
            low = s.lower()
            if not re.search(IN[c], low):
                continue
            t = low.replace("'", "").replace("\u2019", "")
            why = "another product" if c in OTHER and re.search(OTHER[c], t) else "a brand" if rb.search(t) else ""
            if not why and bag(low) in seen:
                why = "same words as another search"
            if not why:
                seen.add(bag(low))
            out[c, int(i)] = why
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    warnings.simplefilter("ignore")
    got = program(Path(sys.argv[1]))
    read = {(r["category"], int(r["query_id"])): r["decision"] for r in csv.DictReader((HERE / "prereg/searches_read_v0_99.csv").open(encoding="utf-8"))}
    bad = [k for k in set(got) | set(read) if k not in got or k not in read or (read[k].startswith("program: ") and read[k] != "program: " + got[k])]
    print(len(got), "searches found;", sum(d == "usable" for d in read.values()), "usable;", "the table comes out the same" if not bad else f"DIFFERENT: {bad[:10]}")
    sys.exit(1 if bad else 0)

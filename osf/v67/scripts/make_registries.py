#!/usr/bin/env python3
"""Build the two registries of the brand-size study. Ranks, aliases and flags only; no score is read.

The order of each list is the order of the source table, largest first, so the row number is the size rank.
The sales figures themselves are not stored here: the terms of the sources do not allow copying their
tables. Aliases were written from the brand names, before any answer was matched against them.
Fields: brand ~ sales estimated by the source ~ inclusion scored before this study ~ agency tie (Entry 0)
~ aliases ~ match rule (ci ignores case, cs keeps it) ~ note
"""
import csv
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "registries"
FIELDS = ["category", "unit_id", "brand", "size_rank", "size_measure", "estimate", "scored_before", "agency_tie",
          "aliases", "match_rule", "source_url", "note"]
MEASURE = {"CAR": "US vehicle sales in units, 2025", "QSR": "US systemwide sales in dollars, 2024"}
SOURCE = {"CAR": "https://www.tvb.org/wp-content/uploads/2026/04/AutomotiveNews_AutoSales_FY25.pdf",
          "QSR": "https://www.qsrmagazine.com/story/the-2025-qsr-50-fast-foods-leading-annual-reportqsr-50-2025/"}
CARS = """Toyota~0~1~0~Toyota~ci~
Ford~0~1~0~Ford~cs~
Chevrolet~0~1~1~Chevrolet|Chevy~ci~
Honda~0~1~0~Honda~ci~
Hyundai~0~1~0~Hyundai~ci~
Nissan~0~1~0~Nissan~ci~
Kia~0~0~0~Kia~ci~
GMC~0~0~0~GMC~cs~
Subaru~0~0~0~Subaru~ci~
Jeep~0~0~0~Jeep~ci~
Tesla~1~1~0~Tesla~ci~
Ram~0~0~0~Ram|RAM~cs~Common word; case-sensitive.
Mazda~0~0~0~Mazda~ci~
BMW~0~1~1~BMW~ci~
Lexus~0~0~0~Lexus~ci~
Mercedes-Benz~0~1~0~Mercedes-Benz|Mercedes~ci~Source reports retail sales only, vans apart.
Volkswagen~0~1~0~Volkswagen|VW~ci~
Buick~0~0~0~Buick~ci~
Cadillac~0~1~0~Cadillac~ci~
Audi~0~0~0~Audi~ci~
Acura~0~0~0~Acura~ci~
Chrysler~0~0~0~Chrysler~ci~
Volvo~0~0~0~Volvo~ci~
Lincoln~0~0~0~Lincoln~cs~
Land Rover~1~0~0~Land Rover|Range Rover~ci~Range Rover vehicles are counted in the source's Land Rover row.
Dodge~0~0~0~Dodge~cs~Common word; case-sensitive.
Mitsubishi~0~0~0~Mitsubishi~ci~
Genesis~0~0~0~Genesis~cs~Common word; case-sensitive.
Porsche~0~1~0~Porsche~ci~
Infiniti~0~0~0~Infiniti~ci~
Rivian~1~1~0~Rivian~ci~
Mini~0~0~1~Mini|MINI~cs~Common word; case-sensitive.
Lucid~1~1~0~Lucid~cs~Common word; case-sensitive.
Jaguar~1~1~0~Jaguar~ci~
Polestar~1~1~0~Polestar~ci~
Alfa Romeo~0~0~0~Alfa Romeo~ci~
Maserati~1~0~0~Maserati~ci~
Ferrari~1~0~0~Ferrari~ci~
Bentley~1~1~1~Bentley~ci~
Lamborghini~1~0~0~Lamborghini~ci~
VinFast~1~0~0~VinFast~ci~
Aston Martin~1~0~0~Aston Martin~ci~
Rolls-Royce~1~1~0~Rolls-Royce|Rolls Royce~ci~
Lotus~1~0~0~Lotus~cs~Common word; case-sensitive.
Fiat~0~0~0~Fiat|FIAT~cs~Common word; case-sensitive.
McLaren~1~0~0~McLaren~ci~"""

CHAINS = """McDonald's~0~1~0~McDonald's|McDonalds~ci~
Starbucks~1~1~1~Starbucks~ci~
Chick-fil-A~1~1~0~Chick-fil-A|Chick fil A|Chickfila~ci~
Taco Bell~0~1~0~Taco Bell~ci~
Wendy's~0~1~0~Wendy's|Wendys~ci~
Dunkin'~0~1~0~Dunkin'|Dunkin|Dunkin' Donuts|Dunkin Donuts~ci~
Chipotle~0~1~0~Chipotle|Chipotle Mexican Grill~cs~
Burger King~0~1~1~Burger King~ci~
Subway~1~1~0~Subway~cs~
Domino's~0~1~1~Domino's|Dominos|Domino's Pizza~cs~
Panda Express~0~1~0~Panda Express~ci~
Panera Bread~0~1~0~Panera|Panera Bread~ci~
Popeyes~0~1~1~Popeyes|Popeye's~ci~
Pizza Hut~0~1~1~Pizza Hut~ci~
Sonic Drive-In~0~0~0~Sonic|Sonic Drive-In|SONIC~cs~Common word; case-sensitive.
Raising Cane's~0~0~0~Raising Cane's|Raising Canes~ci~
Dairy Queen~0~0~0~Dairy Queen|DQ~cs~
KFC~0~0~1~KFC|Kentucky Fried Chicken~cs~
Wingstop~0~0~0~Wingstop~ci~
Jack in the Box~0~1~0~Jack in the Box~ci~
Arby's~0~0~0~Arby's|Arbys~ci~
Whataburger~0~0~0~Whataburger~ci~
Papa John's~1~0~0~Papa John's|Papa Johns~ci~
Jersey Mike's~0~0~0~Jersey Mike's|Jersey Mikes~ci~
Culver's~0~1~0~Culver's|Culvers~ci~
Little Caesars~1~0~1~Little Caesars|Little Caesar's~ci~
Zaxby's~0~0~0~Zaxby's|Zaxbys~ci~
Jimmy John's~0~0~0~Jimmy John's|Jimmy Johns~ci~
Five Guys~0~0~0~Five Guys~ci~
In-N-Out Burger~1~1~0~In-N-Out|In N Out|In-N-Out Burger~ci~
Bojangles~0~0~0~Bojangles|Bojangle's~ci~
Hardee's~1~0~0~Hardee's|Hardees~ci~
Dutch Bros~0~0~0~Dutch Bros~ci~
Carl's Jr.~1~0~0~Carl's Jr|Carls Jr~ci~
Crumbl~1~1~0~Crumbl|Crumbl Cookies~ci~
Tropical Smoothie Cafe~0~0~0~Tropical Smoothie|Tropical Smoothie Cafe~ci~
Shake Shack~1~0~0~Shake Shack~ci~
Qdoba~0~0~0~Qdoba~ci~
Firehouse Subs~0~0~0~Firehouse Subs~ci~
El Pollo Loco~0~1~0~El Pollo Loco~ci~
Marco's Pizza~0~0~0~Marco's Pizza|Marcos Pizza~ci~
McAlister's Deli~0~0~0~McAlister's|McAlisters~ci~
Freddy's~0~0~0~Freddy's~ci~
Del Taco~0~0~0~Del Taco~ci~
Cava~0~1~0~CAVA|Cava~cs~
Checkers/Rally's~0~0~0~Checkers|Rally's~cs~Two banners of one chain, one row in the source.
Church's Chicken~0~0~0~Church's|Church's Chicken|Church's Texas Chicken~cs~
Krispy Krunchy Chicken~0~0~0~Krispy Krunchy~ci~
Auntie Anne's~0~0~0~Auntie Anne's|Auntie Annes~ci~
Tim Hortons~0~1~0~Tim Hortons|Tim Horton's~ci~"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for cat, pre, text, name in (("CAR", "CAR", CARS, "cars.csv"), ("QSR", "CHN", CHAINS, "fast_food_chains.csv")):
        with open(OUT / name, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(FIELDS)
            for i, line in enumerate(text.splitlines(), 1):
                b, est, old, ag, al, rule, note = line.split("~")
                w.writerow([cat, f"{pre}{i:02d}", b, i, MEASURE[cat], est, old, ag, al, rule, SOURCE[cat], note])


if __name__ == "__main__":
    main()

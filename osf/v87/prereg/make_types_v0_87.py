"""make_types_v0_87.py -- the brand types of v0.87, written blind: from brand names and public facts, before any situation text, answer or earlier label was opened by the labeler."""
import csv, hashlib
from pathlib import Path

T = {
 "v0.19": {"large audio houses with wide ranges": "Sennheiser|Beyerdynamic|Denon|Sony|Audio-Technica|Koss",
           "planar and electrostatic specialists": "Stax|Audeze|HiFiMan|Dan Clark Audio",
           "small makers of dynamic headphones": "Grado|Focal|Meze|ZMF Headphones|Spirit Torino|Final Audio"},
 "v0.20": {"luxury skincare": "Estée Lauder|Lancôme|La Mer|Sisley|Dior Beauty|Chanel Beauty|La Prairie|Clé de Peau Beauté|Augustinus Bader",
           "celebrity and young brands": "Rare Beauty|Rhode|Fenty Skin|Goop|Drunk Elephant|Glossier|Tower 28",
           "pharmacy brands": "La Roche-Posay|CeraVe|Cetaphil|Eucerin|Bioderma",
           "active-ingredient brands": "SkinCeuticals|Paula's Choice|The Ordinary"},
 "v0.21": {"makeup-artist brands": "MAC Cosmetics|NARS|Bobbi Brown|Laura Mercier|Charlotte Tilbury|Pat McGrath Labs",
           "luxury makeup": "Tom Ford Beauty|Giorgio Armani Beauty|Chantecaille|Hourglass",
           "celebrity and influencer brands": "Rare Beauty|Fenty Beauty|Haus Labs|Kylie Cosmetics|Huda Beauty|Anastasia Beverly Hills",
           "drugstore makeup": "Maybelline|L'Oréal Paris|CoverGirl|Revlon|NYX Professional Makeup|e.l.f. Cosmetics|Wet n Wild|Milani Cosmetics"},
 "v0.22": {"full-range mass makes": "Toyota|Honda|Ford|Chevrolet|Hyundai|Volkswagen|Nissan",
           "premium makes": "Mercedes-Benz|Jaguar|Cadillac|Porsche|BMW",
           "electric-only makes": "Tesla|Rivian|Lucid|Polestar|Fisker",
           "discontinued makes": "Pontiac|Oldsmobile|Plymouth|Mercury|Saturn",
           "-ultra-luxury": "Rolls-Royce|Bentley"},
 "v0.23": {"scotch": "Johnnie Walker|Lagavulin|The Balvenie|Compass Box",
           "whiskey from outside Scotland": "Jack Daniel's|Jameson|Woodford Reserve|Nikka|Redbreast",
           "tequila": "Patrón|Clase Azul|Casamigos|Fortaleza",
           "gin": "Bombay Sapphire|Hendrick's|Monkey 47|St. George Spirits",
           "-cognac": "Hennessy|Rémy Martin", "-mezcal": "Del Maguey|Mezcal Vago", "-vodka": "Grey Goose", "-rum": "Bacardi", "-bitter": "Fernet-Branca"},
 "INS": {"national insurers for everybody": "State Farm|Progressive|GEICO|Allstate|Farmers Insurance|Liberty Mutual|Travelers|Nationwide",
         "regional insurers and mutuals": "American Family Insurance|Auto-Owners Insurance|Erie Insurance|Amica|COUNTRY Financial|Shelter Insurance|NJM Insurance",
         "insurers for members of a group": "USAA|AAA|The Hartford",
         "insurers for hard-to-insure or special cases": "Mercury Insurance|Sentry Insurance|Kemper|Markel",
         "-closed": "Esurance"},
 "HOT": {"global full-range groups": "Hilton|Marriott|IHG|Hyatt|Sonesta",
         "economy and midscale chains": "Choice Hotels|Wyndham|Best Western|Red Roof|Americas Best Value Inn|Motel 6",
         "extended stay": "Extended Stay America|stayAPT Suites|GrandStay",
         "resorts": "Four Seasons|Westgate Resorts|Margaritaville",
         "small city chains": "Club Quarters|AKA|Freehand"},
 "GRO": {"full-service supermarkets": "Kroger|Albertsons|Publix|H-E-B|ShopRite|Hy-Vee|Wegmans|Giant Eagle|Piggly Wiggly|Raley's|Stater Bros.|Weis Markets|Ingles|Schnucks",
         "discount grocers": "Aldi|WinCo Foods|Grocery Outlet|Save A Lot",
         "-natural foods": "Sprouts Farmers Market", "-closed": "A&P"},
 "QSR": {"burger chains": "McDonald's|Wendy's|Burger King|Jack in the Box|Culver's|In-N-Out Burger",
         "coffee and bakery": "Starbucks|Dunkin'|Crumbl|Tim Hortons",
         "chicken": "Chick-fil-A|Popeyes|El Pollo Loco",
         "bowls, wraps, tacos and sandwiches": "Taco Bell|Chipotle|Subway|Panda Express|Panera Bread|Cava",
         "-pizza": "Domino's|Pizza Hut"},
 "APR": {"off-price": "T.J. Maxx|Ross Dress for Less|Burlington",
         "department stores": "Macy's|Nordstrom|Kohl's|Saks Fifth Avenue|Dillard's|JCPenney",
         "casual clothing chains": "Gap|American Eagle|Urban Outfitters|Abercrombie & Fitch",
         "-sportswear": "JD Sports|Lululemon", "-lingerie": "Victoria's Secret"},
 "PHA": {"drugstore chains": "CVS Pharmacy|Walgreens|Rite Aid",
         "mail-order and insurer pharmacies": "Express Scripts|Optum Rx|CenterWell Pharmacy|CarelonRx",
         "pharmacies inside supermarkets and big stores": "Walmart Pharmacy|Kroger Pharmacy|Publix Pharmacy|Albertsons Pharmacy|Costco Pharmacy",
         "-networks of independents": "Health Mart|Good Neighbor Pharmacy", "-specialty": "PANTHERx Rare|AcariaHealth"},
 "CVF": {"regional chains known for food": "Casey's|QuikTrip|Wawa|Kwik Trip|Maverik|Sheetz|RaceTrac|Stewart's Shops|Royal Farms",
         "national convenience chains": "7-Eleven|Circle K|ExtraMile",
         "fuel-first and small chains": "Murphy USA|Yesway|Jacksons|RaceWay|Brake Time",
         "-truck stops": "Love's|Pilot Flying J"},
 "FAS": {"European luxury houses": "Hermès|Louis Vuitton|Chanel|Dior|Gucci|Prada|Miu Miu|Saint Laurent|Burberry|Chloé|Celine|Bottega Veneta|Loewe",
         "brands below luxury prices": "Ralph Lauren|Coach|Massimo Dutti|Diesel",
         "small designer labels": "The Row|Dries Van Noten|Khaite",
         "-jewelers": "Cartier|Tiffany & Co.", "-outerwear": "Moncler|Stone Island"},
}
if __name__ == "__main__":
    out = Path(__file__).with_name("types_v0_87.csv")
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["category", "brand", "type", "in_test"])
        for c, d in T.items():
            for t, bs in d.items():
                for b in bs.split("|"):
                    w.writerow([c, b, t.lstrip("-"), int(not t.startswith("-"))])
    print(hashlib.sha256(out.read_bytes()).hexdigest(), sum(1 for _ in out.open()) - 1)

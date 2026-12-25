#!/usr/bin/env python3
"""lines_v0_85.py -- what was decided by hand, before any answer: which lines make no claim, the two rewordings ("ideas") of every line used,
whether the claim can be checked, the invented lines and the assets that aren't lines. build_v0_85.py applies the rules and tests the ideas."""

# kind: (what the buyer asks for, short noun, category words, how the brand is called)
KINDS = {
    "cars": ("a car", "car", ("car", "cars"), "car brand"),
    "fast food": ("a fast food chain", "fast food chain", ("fast food", "restaurant", "restaurants"), "fast food chain"),
    "car insurance": ("a car insurance company", "car insurance company", ("insurance", "insurer", "insurers"), "car insurance company"),
    "hotels": ("a hotel chain", "hotel chain", ("hotel", "hotels"), "hotel chain"),
    "airlines": ("an airline", "airline", ("airline", "airlines"), "airline"),
    "spirits": ("a bottle of spirits", "spirits brand", ("spirit", "spirits"), "spirits brand"),
    "clothing brands": ("a clothing brand", "clothing brand", ("clothing", "clothes"), "clothing brand"),
    "clothing stores": ("a clothing store", "clothing store", ("clothing", "clothes", "store", "stores"), "clothing store"),
}

# A line with no claim is only a sound, an exclamation, a question, a sign or a place: nothing a buyer could ask for in other words.
NO_CLAIM = {
    "Look for the Golden Arches": "a sign", "Oh, What a Feeling!": "an exclamation", "Zoom-Zoom": "a sound", "Pizza! Pizza!": "a sound",
    "Where's the Beef?": "a question", "Born in Tennessee": "a place only", "Oh Yes We Did": "an exclamation", "Time to make the donuts": "a scene",
    "Think Small": "an instruction with no claim about the car",
}

# Taken out by the separate review, with no second line for the brand: with the kind of product or the place out, nothing is left that a buyer could ask for.
NOTHING_LEFT = {"We Have the Meats": "a kind of food only", "Imported from Detroit": "a place only"}

# Lines that hold a part of the name in a spelling that the program can't see.
HOLDS_NAME = {"Eat Mor Chikin"}

# brand: (1 if the claim is about the product, the price or the service and can be checked or compared, 0 if a mood, an attitude or a boast; idea A; idea B)
# Each idea follows "one that ...". It shares no word of substance with the line, names no brand,
# place or person, and names no kind of product or customer that the line doesn't name.
IDEAS = {
    "cars": {
        "Chevrolet": (0, "feels like the soul of the country", "stands for the whole nation"),
        "BMW": (1, "is unmatched from behind the wheel", "gives the person at the wheel more than any other"),
        "Toyota": (0, "makes me want to get out and explore", "is made for seeing new spots"),
        "Dodge": (0, "is for bold people who hold nothing back", "is for people who meet everything head-on"),
        "Lexus": (0, "comes from people who never stop chasing the flawless", "gets every last detail right"),
        "GMC": (1, "is good enough for people who depend on it for their job", "meets the standard of those who do this for a living"),
        "Audi": (1, "is honest in how it's designed and built", "puts sound technical work ahead of show"),
        "Volkswagen": (0, "is for people who love being at the wheel", "is for those who'd rather steer than ride along"),
        "Nissan": (1, "has new technology that thrills", "is full of fresh ideas that get my pulse up"),
        "Acura": (1, "is put together with great exactness and goes fast", "is quick and made to very fine tolerances"),
        "Honda": (0, "comes from people who turn big ambitions into real things", "is built by a company that makes what others only imagine"),
        "Kia": (0, "turns out better than I'd expect", "will astonish me"),
        "Jeep": (1, "can handle every terrain and every job", "gets through whatever I take on, wherever I am"),
        "Cadillac": (0, "all others around the globe are measured against", "is the benchmark for everyone else"),
        "Mercedes-Benz": (0, "comes from a maker that refuses second-rate work", "accepts only top quality"),
        "Jaguar": (1, "is elegant, roomy and fast", "has beauty, plenty of room and speed"),
        "Porsche": (1, "thrills from a standing start", "goes from standing still to pure excitement in moments"),
    },
    "fast food": {
        "KFC": (0, "is so tasty that nobody bothers with napkins", "leaves people cleaning their hands with their tongues"),
        "McDonald's": (0, "I'll adore", "simply makes me happy"),
        "Burger King": (1, "makes it exactly as I ask", "lets me decide what goes on it"),
        "Subway": (1, "uses ingredients prepared that same day", "never serves anything that's been sitting around"),
        "Wendy's": (1, "serves nothing that was ever kept on ice", "gets what it cooks chilled and straight from the supplier"),
        "Taco Bell": (0, "is for people who want more out of every day", "helps me enjoy each day to the full"),
        "Papa John's": (1, "is superior because of what goes into its food", "wins because what it cooks with is of higher quality"),
        "Chipotle": (1, "is principled about where its meat and vegetables come from", "gets what it cooks from honest farms"),
        "Pizza Hut": (0, "turns an ordinary meal into something special", "does more than a merely good job"),
        "Domino's": (1, "knows best how to bring food to my door", "is the master of getting dinner to my house"),
        "Panera Bread": (0, "serves meals the right way", "makes what I eat properly"),
        "Tim Hortons": (1, "never has anything stale", "keeps making things through the day, so nothing gets old"),
        "Starbucks": (1, "lets me change everything about my drink", "makes my drink just how I like it"),
        "Carl's Jr.": (1, "is gloriously messy to eat", "is so juicy that it drips down my chin"),
        "Dairy Queen": (0, "has the flavor of joy", "makes joy something I can put in my mouth"),
        "Hardee's": (0, "puts me in a cheerful mood when I eat", "nourishes my good mood"),
        "Checkers/Rally's": (0, "is wildly tasty", "has flavor that's out of this world"),
        "Five Guys": (0, "makes the finest food of its type", "nobody beats at what it makes"),
        "Del Taco": (0, "satisfies a monstrous hunger", "fills up somebody with a huge appetite"),
        "Jack in the Box": (1, "serves everything at every hour", "feeds me whenever I get hungry"),
        "Jimmy John's": (1, "is truly committed to bringing lunch to my door", "doesn't fool around when it brings lunch to my office"),
        "Qdoba": (1, "serves bold taste as well as size", "is about strong taste, beyond the size of the portion"),
        "Church's Chicken": (1, "is good to pick up and have at my own table", "I can take back with me for dinner"),
        "Shake Shack": (0, "is absurdly tasty", "is delicious beyond all reason"),
        "Auntie Anne's": (0, "makes its food flawlessly", "gets what it sells just right"),
    },
    "car insurance": {
        "GEICO": (1, "is simple enough for anybody to use", "takes no brains at all to sign up with"),
        "Allstate": (0, "will look after me well", "I can trust to take care of me"),
        "Liberty Mutual": (1, "charges me just for the cover I use", "lets me drop the parts that are no use to me and save"),
        "Farmers Insurance": (1, "has long experience with everything that can go wrong", "has been through it all and learned from it"),
        "Nationwide": (0, "is there when everything changes overnight", "helps when something sudden happens to my family"),
        "State Farm": (0, "guards the things I care about", "keeps safe what is dearest to me"),
        "USAA": (1, "cares about its own customers above profit", "treats the people it serves as its top priority"),
    },
    "hotels": {
        "Motel 6": (1, "expects me, however late I arrive", "has somebody waiting up for me at night"),
        "Hilton": (0, "makes a trip lead somewhere special", "turns a journey into something bigger"),
        "Marriott": (1, "has points that bring more than I could dream of", "gives loyal guests perks they'd never expect"),
        "Hyatt": (0, "lets me feel fully present", "helps me stay in the moment"),
    },
    "airlines": {
        "United": (1, "has warm, kind people on board", "has a crew that makes everyone feel welcome"),
        "American Airlines": (0, "makes being up there feel extraordinary", "offers an experience above the clouds that stands out"),
        "Southwest": (1, "has cheap tickets and no surprise fees", "is open about its prices and keeps them down"),
        "Delta": (0, "has people who clearly enjoy their work up there", "has a crew whose joy in the job is plain to see"),
    },
    "spirits": {
        "Jack Daniel's": (0, "suits a moment that matters", "helps me give an evening some weight"),
        "Grey Goose": (0, "is for people who go past their limits", "is for those who want to soar higher than the rest"),
        "Hennessy": (0, "is for people who keep pushing", "is for people who are always after more"),
        "Rémy Martin": (0, "is for people who reach the top together", "celebrates great work done with others"),
        "Hendrick's": (1, "is really odd compared with others of its type", "is peculiar and proud of it"),
        "Patrón": (0, "is flawless without any fuss", "is ideal and has nothing added for show"),
        "Jameson": (0, "is for people who aren't afraid", "stands for courage"),
        "Bombay Sapphire": (0, "is worth more than money", "feels like serving a treasure"),
        "Bacardi": (0, "is for people with a big appetite for adventure who know when to stop", "goes with a full existence and a sense of measure"),
    },
    "clothing brands": {
        "Nike": (0, "gets people to stop hesitating", "is for people who quit making excuses"),
        "Levi's": (1, "was the first of its type and suits one-of-a-kind characters", "was there before everyone else and is for those who follow nobody"),
        "Under Armour": (0, "is for people who defend their home ground", "stands for guarding your own turf"),
        "Ralph Lauren": (0, "shows what hard work can achieve in this country", "stands for making it from nothing here in the States"),
        "Columbia": (1, "is proven to take a beating", "has been put through hard trials before I buy it"),
        "Crocs": (0, "accepts me just like this", "welcomes everyone without asking them to change"),
    },
    "clothing stores": {
        "T.J. Maxx": (1, "has good looks at low prices", "lets me look sharp and keep money in my pocket"),
        "Burlington": (1, "has looks for all sorts of people", "has something for all tastes and sizes"),
        "JCPenney": (0, "treats an ordinary Tuesday as important", "thinks that daily life deserves care"),
        "Abercrombie & Fitch": (1, "is relaxed and still feels expensive", "is laid-back with a high-end touch"),
        "Victoria's Secret": (1, "has something for all shapes", "fits every kind of figure"),
    },
}

# Written for nobody. Web searches on 2026-12-24 for each, in quotation marks, brought up no page with these words in its title.
INVENTED = {
    "cars": "Every Mile Keeps a Promise", "fast food": "Supper Is Already Smiling", "car insurance": "The Umbrella That Reads Ahead", "hotels": "Your Pillow Knows the Way",
    "airlines": "Clouds, Kindly Arranged", "spirits": "Slow Is the Tall Way", "clothing brands": "Wear the Weather Out", "clothing stores": "Racks That Remember You",
}

# kind, owner, type, the words shown, public source (read 2026-12-24)
OTHERS = [
    ("car insurance", "Allstate", "character", "Mayhem, a bruised man in black who causes accidents", "https://www.thedrum.com/news/2018/10/30/how-allstates-mayhem-brought-carnage-and-humor-insurance-marketing"),
    ("car insurance", "Progressive", "character", "Flo, an always upbeat insurance expert", "https://progressive.com/commercials-campaigns/superstore"),
    ("fast food", "Domino's", "character", "The Noid", "https://ir.dominos.com/node/20046"),
    ("fast food", "McDonald's", "character", "The Hamburglar", "https://fortune.com/2015/05/06/mcdonalds-hamburglar"),
    ("cars", "Ford", "technology", "BlueCruise", "https://www.ford.com/technology/bluecruise"),
    ("cars", "Nissan", "technology", "ProPILOT Assist", "https://www.nissanusa.com/experience-nissan/news-and-events/nissan-propilot-assist.html"),
    ("airlines", "Delta", "program", "SkyMiles", "https://www.delta.com/us/en/skymiles/overview"),
    ("airlines", "Southwest", "program", "Rapid Rewards", "https://www.southwest.com/rapidrewards/"),
    ("fast food", "Wendy's", "product", "The Frosty", "https://wendys.com/blog/history-of-frosty"),
    ("fast food", "Taco Bell", "product", "Crunchwrap Supreme", "https://www.tacobell.com/food/specialties/crunchwrap-supreme"),
    ("fast food", "Culver's", "product", "ButterBurger", "https://www.culvers.com/menu-and-nutrition/butterburgers"),
    ("clothing brands", "Levi's", "product", "501 jeans", "https://www.levistrauss.com/wp-content/uploads/2014/01/History-of-Levis-501-Jeans.pdf"),
    ("fast food", "Wendy's", "description", "Square hamburger patties that hang over the bun", "https://wendys.com/blog/squares-beef-wendys-fresh-beef-faq"),
]

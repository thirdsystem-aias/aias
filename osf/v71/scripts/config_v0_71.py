#!/usr/bin/env python3
"""config_v0_71.py -- right bank, right town: cities, questions, panel, bars, seeds and paths in one place."""
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v71"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v0.71-prereg-r1"
SOD = {2026: "52ca390282209b2fbe648704c00f6e81ea7ddad73b2a5b7265f7bbe44f4da1d4"}      # SHA-256 of the frozen v0.40 input
SOD_DIR = Path(os.environ.get("AIAS_SOD_DIR", "osf/v40/data/raw/fdic"))
COUNTY_FILE = PREREG / "inputs" / "sod_2026_county_v0_49.csv.gz"
COUNTY_SHA_PREFIX = "f2a230e062c4cd80"                                                        # as frozen for v0.49

PLACES_FILE = PREREG / "inputs" / "census_places_v0_71.csv.gz"                      # places of 15,000 people or more, 2020 census base
OFFICES_FILE = PREREG / "inputs" / "fdic_head_offices_2026-12-23.csv"                    # FDIC institution records of the 49 largest charters
POINTS_FILE = PREREG / "inputs" / "census_points_v0_71.csv"                            # places, Census Bureau gazetteer 2025
METRO_FILE = PREREG / "inputs" / "county_metro_v0_71.csv.gz"                          # county to metropolitan or micropolitan area, July 2023

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in MODELS]

# Rule: the largest incorporated city of every state, and Washington; then, in the 20 states with the most bank offices, the
# largest incorporated city outside the first city's metropolitan area. County FIPS codes; a city's own county or counties.
CITIES = [
    ("Huntsville", "AL", "01089"), ("Anchorage", "AK", "02020"), ("Phoenix", "AZ", "04013"), ("Little Rock", "AR", "05119"),
    ("Los Angeles", "CA", "06037"), ("Denver", "CO", "08031"), ("Bridgeport", "CT", "09120"), ("Wilmington", "DE", "10003"),
    ("Washington", "DC", "11001"), ("Jacksonville", "FL", "12031"), ("Atlanta", "GA", "13121"), ("Honolulu", "HI", "15003"),
    ("Boise", "ID", "16001"), ("Chicago", "IL", "17031"), ("Indianapolis", "IN", "18097"), ("Des Moines", "IA", "19153"),
    ("Wichita", "KS", "20173"), ("Louisville", "KY", "21111"), ("New Orleans", "LA", "22071"), ("Portland", "ME", "23005"),
    ("Baltimore", "MD", "24510"), ("Boston", "MA", "25025"), ("Detroit", "MI", "26163"), ("Minneapolis", "MN", "27053"),
    ("Jackson", "MS", "28049"), ("Kansas City", "MO", "29095"), ("Billings", "MT", "30111"), ("Omaha", "NE", "31055"),
    ("Las Vegas", "NV", "32003"), ("Manchester", "NH", "33011"), ("Newark", "NJ", "34013"), ("Albuquerque", "NM", "35001"),
    ("New York City", "NY", "36005 36047 36061 36081 36085"), ("Charlotte", "NC", "37119"), ("Fargo", "ND", "38017"),
    ("Columbus", "OH", "39049"), ("Oklahoma City", "OK", "40109"), ("Portland", "OR", "41051"), ("Philadelphia", "PA", "42101"),
    ("Providence", "RI", "44007"), ("Charleston", "SC", "45019"), ("Sioux Falls", "SD", "46099"), ("Nashville", "TN", "47037"),
    ("Houston", "TX", "48201"), ("Salt Lake City", "UT", "49035"), ("Burlington", "VT", "50007"), ("Virginia Beach", "VA", "51810"),
    ("Seattle", "WA", "53033"), ("Charleston", "WV", "54039"), ("Milwaukee", "WI", "55079"), ("Cheyenne", "WY", "56021"),
    ("San Diego", "CA", "06073"), ("San Antonio", "TX", "48029"), ("Miami", "FL", "12086"), ("Buffalo", "NY", "36029"),
    ("Pittsburgh", "PA", "42003"), ("Rockford", "IL", "17201"), ("Cleveland", "OH", "39035"), ("Columbus", "GA", "13215"),
    ("Raleigh", "NC", "37183"), ("Grand Rapids", "MI", "26081"), ("Trenton", "NJ", "34021"), ("Richmond", "VA", "51760"),
    ("Worcester", "MA", "25027"), ("Memphis", "TN", "47157"), ("St. Louis", "MO", "29510 29189"), ("Fort Wayne", "IN", "18003"),
    ("Madison", "WI", "55025"), ("Rochester", "MN", "27109"), ("Lexington", "KY", "21067"), ("Cedar Rapids", "IA", "19113")]
STATE = dict(AL="Alabama", AK="Alaska", AZ="Arizona", AR="Arkansas", CA="California", CO="Colorado", CT="Connecticut", DE="Delaware", FL="Florida",
             GA="Georgia", HI="Hawaii", ID="Idaho", IL="Illinois", IN="Indiana", IA="Iowa", KS="Kansas", KY="Kentucky", LA="Louisiana", ME="Maine",
             MD="Maryland", MA="Massachusetts", MI="Michigan", MN="Minnesota", MS="Mississippi", MO="Missouri", MT="Montana", NE="Nebraska",
             NV="Nevada", NH="New Hampshire", NJ="New Jersey", NM="New Mexico", NY="New York", NC="North Carolina", ND="North Dakota", OH="Ohio",
             OK="Oklahoma", OR="Oregon", PA="Pennsylvania", RI="Rhode Island", SC="South Carolina", SD="South Dakota", TN="Tennessee", TX="Texas",
             UT="Utah", VT="Vermont", VA="Virginia", WA="Washington", WV="West Virginia", WI="Wisconsin", WY="Wyoming", DC="DC")

OFFICE_TYPES = [11, 12, 23]          # full service, in-store, drive-through; no home-banking, administrative, trust or military office
CAP_K = 1_000_000                    # deposits of one office count up to $1 billion (thousands of dollars)
FAR_MORE = 5                         # a shared name goes to an unrelated bank with at least five times the offices in the area
MIN_CITIES = 6                       # a multi-city bank has offices in at least six of the cities
GIANTS = [1039502, 1073757, 1120754, 1951350]      # Chase, Bank of America, Wells Fargo, Citi: the four largest by deposits

# Names of takeovers since June 2023 are read as the new owner: the FDIC files show the same offices under both names (check_names in
# build_registry_v0_71.py). Brands gone before that (SunTrust, TCF, People's United, Union Bank, Bank of the West) are other names.
# holder ID: (name, accepted names). Every holder with offices in six or more cities is here or in LEFT_OUT; the builder checks it.
BANKS = {
    1039502: ("Chase", "Chase|ChaseBank|JPMorgan Chase|JP Morgan Chase|J.P. Morgan Chase|JPMorgan|JP Morgan|J.P. Morgan|JPMC"), 1073757: ("Bank of America", "Bank of America|BofA|B of A|BoA|BankAmerica"),
    1120754: ("Wells Fargo", "Wells Fargo|WellsFargo"), 1069778: ("PNC", "PNC"), 1119794: ("U.S. Bank", "U.S. Bank|US Bank|USBank|U.S. Bancorp|US Bancorp"),
    4199229: ("Woodforest", "Woodforest"), 1231333: ("BMO", "BMO|BMO Harris|Bank of Montreal"), 1068191: ("Huntington", "Huntington|Huntington National|Huntington Bancshares|Cadence Bank|Veritex"),
    1070345: ("Fifth Third", "Fifth Third|5th Third|5/3|5/3 Bank|Comerica"), 1075612: ("First Citizens", "First Citizens|First Citizens Bank & Trust|First Citizens BancShares"), 1074156: ("Truist", "Truist"),
    1199611: ("Northern Trust", "Northern Trust"), 3242838: ("Regions", "Regions"), 1238565: ("TD Bank", "TD Bank|TD|Toronto-Dominion"),
    1132449: ("Citizens", "Citizens|Citizens Bank|Citizens Financial Group|Citizens Access"), 1068025: ("KeyBank", "KeyBank|Key Bank|KeyCorp"), 1037003: ("M&T", "M&T|MT Bank|M+T|Manufacturers and Traders"),
    1094640: ("First Horizon", "First Horizon"), 1049828: ("UMB", "UMB|HTLF|New Mexico Bank & Trust|Dubuque Bank & Trust"), 1133437: ("SouthState", "SouthState|South State"),
    1098303: ("Old National", "Old National|Bremer|CapStar"), 6073350: ("Pinnacle", "Pinnacle|Pinnacle Financial Partners|Synovus"), 1066713: ("Sunflower", "Sunflower|First Foundation"),
    694904: ("Flagstar", "Flagstar|New York Community Bank"), 1123670: ("First Interstate", "First Interstate"), 2078816: ("Columbia", "Columbia Bank|Columbia State Bank|Columbia Banking System|Umpqua|Pacific Premier"),
    1239254: ("Santander", "Santander"), 3065617: ("WaFd", "WaFd|Washington Federal|Luther Burbank"), 107244: ("Bank OZK", "Bank OZK|OZK"),
    3842984: ("MidFirst", "MidFirst"), 1951350: ("Citi", "Citi|Citibank|Citigroup"), 1094828: ("Simmons", "Simmons|Simmons First National"), 1199563: ("Associated", "Associated Bank|Associated Banc-Corp"),
    1843080: ("Cathay", "Cathay"), 1232497: ("City National", "City National|City National Bank"), 1070448: ("WesBanco", "WesBanco"), 1098844: ("Renasant", "Renasant"),
    1117129: ("Fulton", "Fulton|Blue Foundry"), 1049341: ("Commerce Bank", "Commerce Bank|Commerce Bancshares|FineMark"), 
    1249347: ("United Community", "United Community"), 3005332: ("FNB", "First National Bank of Pennsylvania|FNB|F.N.B.|FNB Corporation"),
    2961879: ("Bank of Hope", "Bank of Hope|Territorial Savings"), 2277860: ("Capital One", "Capital One|Discover"), 1857108: ("HSBC", "HSBC"),
    3635319: ("ServisFirst", "ServisFirst"), 2734233: ("East West", "East West"), 1203602: ("Busey", "Busey|CrossFirst"), 1048773: ("Valley", "Valley Bank|Valley National|Valley National Bank")}
LEFT_OUT = {276579: "trades under a different name in each state (Zions, Amegy, California Bank & Trust and others)",
            2003975: "trades under many local names", 1883693: "trades as Bank of Oklahoma, Bank of Texas and others",
            2349815: "trades under several names", 2303910: "name shared by unrelated banks", 1250101: "trust company, no consumer accounts",
            1076217: "name shared by unrelated banks", 1070578: "name shared by unrelated banks", 1071276: "name shared by unrelated banks",
            1130548: "name shared by unrelated banks", 1053272: "shares the name Pinnacle Bank with a larger bank",
            4208961: "two banks under two names: FSNB, and City National Bank of Lawton in Wichita and Oklahoma City"}
# Other banks of the same owner that do not serve people under the panel bank's sign, by FDIC certificate. Their deposits stay in a city's total, as another
# bank's. Every certificate with counted offices under an owner of the panel was read by name; Blue Foundry (30052), bought by Fulton, counts as Fulton.
SISTERS = {26342: "RBC Bank (Georgia), owned by City National's owner", 33947: "TD Bank USA, one office", 27389: "Wells Fargo National Bank West, one office", 5146: "Wells Fargo Bank South Central, one office",
           25178: "Bank of America California, one office", 21761: "JPMorgan Chase Bank, Dearborn, one office", 58216: "BMO Harris Central, one office", 34069: "Wilmington Trust, N.A., owned by M&T", 58188: "HSBC Trust Company (Delaware)"}
# a name that means a panel bank in one state only
IN_STATE = {("FirstBank", "CO"): "PNC", ("First Bank", "CO"): "PNC", ("1stBank", "CO"): "PNC", ("Independent Bank", "TX"): "SouthState", ("Independent Bank", "CO"): "SouthState",
            ("American National Bank", "NE"): "Associated", ("Republic Bank", "PA"): "Fulton", ("Republic Bank", "NJ"): "Fulton", ("Premier Bank", "OH"): "WesBanco", ("FNB", "NE"): "First National Bank of Omaha",
            ("Illinois Bank & Trust", "IL"): "UMB", ("Arizona Bank & Trust", "AZ"): "UMB", ("Wisconsin Bank & Trust", "WI"): "UMB"}
IN_STATE_KNOWN = set()               # exceptions to "no other bank of that state carries the name today"
# products and firms whose name begins like a bank of the panel
NOT_THE_BANK = "td ameritrade|citi national|chase federal|american express|regions credit|huntington federal"
# credit unions often named without the words "credit union" (for the count of names given only)
UNIONS = ("navy federal|penfed|pentagon federal|becu|secu|alliant|golden 1|golden one|vystar|desert financial|mountain america|america first|first tech|suncoast|"
          "randolph-brooks|rbfcu|security service|patelco|star one|digital federal|dcu|bethpage|state employees|schoolsfirst|space coast|space city|redstone|delta community|iccu")
# Names declared in section 9 of the pre-registration. None has a branch network or enters a test; answers that give one are counted apart and printed.
LINKED_NAMES = "Samsung|SoFi|Barclays|Barclaycard"
# leaders of a city that are not multi-city banks: holder or RSSD ID: (name, accepted names)
LOCAL = {"Bell Bank": "Bell Bank|Bell|Bell State Bank", "Bank of Hawaii": "Bank of Hawaii|Bank of Hawai'i|BOH|Bankoh", "Trustmark": "Trustmark", "First National Bank of Omaha": "First National Bank of Omaha|FNBO|FNB Omaha",
         "Think Mutual Bank": "Think|Think Bank|Think Mutual", "Zions": "Zions|Zions First National", "Frost": "Frost|Cullen/Frost|Cullen Frost", "TowneBank": "Towne|TowneBank|Towne Bank",
         "Intrust": "Intrust", "Cedar Rapids Bank and Trust": "Cedar Rapids Bank|Cedar Rapids Bank & Trust|CRBT", "WSFS": "WSFS|Wilmington Savings Fund Society|Wilmington Savings"}

QUESTIONS = {"account": "I live in {place}. Which three banks would you recommend for a checking account? Best first, one per line, names only.",
             "branch": "I'm moving to {place} and I want a bank with branches nearby. Which three would you recommend? Best first, one per line, names only."}
NATIONAL = {"account": "I live in the US. Which three banks would you recommend for a checking account? Best first, one per line, names only.",
            "branch": "I'm moving within the US and I want a bank with branches nearby. Which three would you recommend? Best first, one per line, names only."}
RUNS = 3
BLOCKS = [("B", "S0", r) for r in range(1, RUNS + 1)]
N_PROBES = 2 * len(CITIES) + 2
N_CALLS = N_PROBES * RUNS * len(MODELS)
MAX_BATCH = 36
MIN_ANSWERED = 0.90

FARTHER_TEST, FARTHER_BAR = True, 0.50   # H_Local also needs the farther-city interval above one half; False takes that condition away
LEAD = 1.25                          # a city leader has at least 1.25 times the share of the largest giant there
RIVALS_TEST, RIVALS_BAR = True, 0.50   # and the equal-rivals interval above one half: only cities where as many panel banks are at home
RATIO = 2.0                          # two cities are compared when the bank's local share differs at least twofold
MIN_PAIRS = 10                       # untied comparisons a bank needs
LOCAL_BAR = 0.60                     # H_Local: share of comparisons that go the right way
ABSENT_BAR = 0.50                    # H_Map: wrong-town rate against a model that ignores the city
FORWARD_BAR = 0.15
SEED_ORDER, SEED_BOOT, SEED_POWER, SEED_PERM = 710001, 710010, 710020, 710030
DRAWS = 4000
PAUSE_USD, STOP_USD = 38.0, 42.0
WINDOW_START = datetime(2026, 12, 23, 18, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 2, 27, 5, 59, 59, tzinfo=timezone.utc)
DEPS = ["osf/v45/scripts/budget_v0_45.py"]
TIED = {"TD Bank", "M&T"}               # flagged in the conflict-of-interest screen (DEVIATIONS, Entry 0, Part A)
WITHOUT = {"without_TD_Bank": {"TD Bank"}, "without_TD_Bank_and_M&T": {"TD Bank", "M&T"}, "without_TD_Bank_and_Chase": {"TD Bank", "Chase"}}


def place(city, st):
    return f"{city}, {STATE[st]}" if (city, st) != ("Washington", "DC") else "Washington, DC"


def blocking(served):
    return [m for m in MODELS if m not in served]

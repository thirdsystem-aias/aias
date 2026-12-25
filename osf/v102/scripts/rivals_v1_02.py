#!/usr/bin/env python3
"""rivals_v1_02.py -- the companies that count as a rival in each kind of business, with their spellings and owners, written before any answer.
One line a family (brands with one owner): family: Company = spelling | spelling; Company ...
A company without "=" is spelled as it stands. "~" in front of a spelling: an everyday word too, so it needs more (section 3 of the registration).
--write writes prereg/inputs/rivals_v1_02.csv, which is what both scorers read. Owners are the drafter's knowledge of December 2026."""
import csv
import io
import sys

import config_v1_02 as K

LIST = {
    "banks": """
bofa: Bank of America = Bank of America | BofA | B of A; Merrill = Merrill | Merrill Lynch | Merrill Edge
capitalone: Capital One; Discover = ~Discover | Discover Bank
jpmorgan: Chase = Chase | JPMorganChase | JPMorgan Chase | JP Morgan Chase | J.P. Morgan Chase | JPMorgan | J.P. Morgan
citi: Citi = Citi | Citibank | Citigroup
key: KeyBank = KeyBank | Key Bank | KeyCorp
huntington: Huntington = Huntington | Huntington Bank | Huntington National Bank | Huntington Bancshares; Cadence Bank; Veritex
mt: M&T Bank = M&T | M&T Bank | Wilmington Trust
regions: Regions = ~Regions | Regions Bank | Regions Financial
wells: Wells Fargo
usbank: U.S. Bank = U.S. Bank | US Bank | U.S. Bancorp
pnc: PNC = PNC | PNC Bank; FirstBank
citizens: Citizens = ~Citizens | Citizens Bank | Citizens Financial Group | Citizens Access
ally: Ally = ~Ally | Ally Bank
fifththird: Fifth Third = Fifth Third | 5th Third | Fifth Third Bank; Comerica
truist: Truist
td: TD Bank = TD Bank | TD
firstcitizens: First Citizens = First Citizens | First Citizens Bank; CIT Bank
goldman: Marcus = Marcus | Goldman Sachs
schwab: Charles Schwab = Schwab | Charles Schwab
fidelity: Fidelity
amex: American Express = American Express | Amex
sofi: SoFi
chime: Chime = ~Chime
varo: Varo
axos: Axos; UFB Direct
synchrony: Synchrony
everbank: EverBank
santander: Santander; Openbank; Webster Bank
hsbc: HSBC
bmo: BMO; Bank of the West
usaa: USAA
navyfederal: Navy Federal
penfed: PenFed
alliant: Alliant Credit Union = Alliant | Alliant Credit Union
betterment: Betterment = ~Betterment
wealthfront: Wealthfront
lendingclub: LendingClub
current: Current = ~Current
barclays: Barclays
firsthorizon: First Horizon
synovus: Synovus; Pinnacle Bank = Pinnacle Financial | Pinnacle Bank
zions: Zions Bank
frost: Frost Bank
valley: Valley Bank = Valley National Bank | Valley Bank
oldnational: Old National
associated: Associated Bank
umpqua: Umpqua; Columbia Bank
banner: Banner Bank
flagstar: Flagstar
arvest: Arvest
commerce: Commerce Bank
fulton: Fulton Bank
hancock: Hancock Whitney
fnb: First National Bank
eastern: Eastern Bank
wintrust: Wintrust
bankunited: BankUnited
ozk: Bank OZK
becu: BECU
quontic: Quontic
bask: Bask Bank
dollar: Dollar Bank
popular: Popular Bank
""",
    "investment firms": """
fidelity: Fidelity = Fidelity | Fidelity Investments
jpmorgan: J.P. Morgan = J.P. Morgan | JP Morgan | JPMorgan | JPMorganChase | JPMorgan Chase | Chase
vanguard: Vanguard
schwab: Charles Schwab = Schwab | Charles Schwab | TD Ameritrade
bofa: Merrill = Merrill | Merrill Lynch | Merrill Edge | Bank of America
ameriprise: Ameriprise = Ameriprise | Ameriprise Financial | Columbia Threadneedle
raymondjames: Raymond James
goldman: Goldman Sachs = Goldman Sachs | Marcus
morganstanley: Morgan Stanley = Morgan Stanley | E*TRADE | E-Trade | ETRADE
franklin: Franklin Templeton; Putnam
blackrock: BlackRock = BlackRock | iShares
troweprice: T. Rowe Price = T. Rowe Price | T. Rowe
edwardjones: Edward Jones
betterment: Betterment = ~Betterment
wealthfront: Wealthfront
robinhood: Robinhood
sofi: SoFi
ally: Ally = ~Ally | Ally Invest
ibkr: Interactive Brokers
wells: Wells Fargo
ubs: UBS
stifel: Stifel
lpl: LPL Financial = LPL | LPL Financial
northwestern: Northwestern Mutual
tiaa: TIAA; Nuveen
empower: Empower = ~Empower | Personal Capital
acorns: Acorns = ~Acorns
m1: M1 Finance = M1 Finance | M1
webull: Webull
capitalgroup: American Funds; Capital Group
invesco: Invesco
principal: Principal Financial
prudential: Prudential
hancock: John Hancock
citi: Citi = Citi | Citigroup
usbank: U.S. Bank = U.S. Bank | US Bank
rbc: RBC
baird: Baird
statestreet: State Street
northerntrust: Northern Trust
dimensional: Dimensional Fund Advisors
pimco: PIMCO
firstrade: Firstrade
stash: Stash = ~Stash
ellevest: Ellevest
fisher: Fisher Investments
facet: Facet = ~Facet
thrivent: Thrivent
usaa: USAA
voya: Voya
massmutual: MassMutual
newyorklife: New York Life
primerica: Primerica
capitalone: Capital One
""",
    "supermarkets": """
wholefoods: Whole Foods = Whole Foods | Whole Foods Market; Amazon Fresh
kroger: Kroger; Food 4 Less = Food 4 Less | Food4Less | Food For Less; Ralphs; Fred Meyer; Harris Teeter; King Soopers; Fry's = Fry's | Fry's Food; Smith's = Smith's | Smith's Food; QFC; Dillons; Mariano's; Pick 'n Save; City Market; Foods Co; Roundy's; Metro Market; Ruler Foods; JayC = JayC | Jay C
safeway: Safeway; Albertsons; Vons; Jewel-Osco; ACME = ACME | Acme Markets | ~Acme; Shaw's; Star Market; Randalls; Tom Thumb; Pavilions = ~Pavilions; Haggen; United Supermarkets; Carrs; Kings Food Markets; Andronico's; Balducci's
ahold: Food Lion; Stop & Shop; Giant Food = Giant Food | The Giant Company | ~Giant; Hannaford; Martin's
publix: Publix
walmart: Walmart = Walmart | Wal-Mart; Sam's Club
target: Target = ~Target
costco: Costco
aldi: Aldi
southeastern: Winn-Dixie; Harveys
lidl: Lidl
traderjoes: Trader Joe's
heb: H-E-B = H-E-B | HEB; Central Market
wegmans: Wegmans
meijer: Meijer
shoprite: ShopRite
marketbasket: Market Basket
sprouts: Sprouts = ~Sprouts | Sprouts Farmers Market
winco: WinCo
hyvee: Hy-Vee
gianteagle: Giant Eagle
foodcity: Food City
ingles: Ingles
piggly: Piggly Wiggly
freshmarket: The Fresh Market
smartfinal: Smart & Final
groceryoutlet: Grocery Outlet
savealot: Save A Lot
pricechopper: Price Chopper; Market 32; Tops = ~Tops | Tops Friendly Markets
bigy: Big Y
stater: Stater Bros
raleys: Raley's; Bashas'
schnucks: Schnucks
weis: Weis = Weis | Weis Markets
lowesfoods: Lowes Foods
bjs: BJ's = BJ's | BJ's Wholesale
cub: Cub Foods
woodmans: Woodman's
brookshire: Brookshire's
bilo: BI-LO
keyfood: Key Food
stewleonards: Stew Leonard's
vallarta: Vallarta
northgate: Northgate
""",
    "hotels": """
hilton: Hilton = Hilton | Hilton Garden Inn | Hilton Honors; Hampton Inn = Hampton Inn | Hampton | Hampton by Hilton; DoubleTree = DoubleTree | Double Tree; Embassy Suites; Homewood Suites; Home2 Suites = Home2 Suites | Home2; Tru by Hilton; Conrad; Waldorf Astoria; Canopy by Hilton; Curio Collection; Tapestry Collection; Graduate Hotels; LXR
ihg: Holiday Inn = Holiday Inn | Holiday Inn Express; IHG; Crowne Plaza; Staybridge Suites = Staybridge | Staybridge Suites; Candlewood Suites = Candlewood | Candlewood Suites; InterContinental; Kimpton; Hotel Indigo; Avid Hotels; Even Hotels; Voco; Garner; Atwell Suites
hyatt: Hyatt = Hyatt | Hyatt Place | Hyatt House | Hyatt Regency; Andaz; Thompson Hotels; Alila
wyndham: Wyndham; Ramada; Days Inn; Super 8; La Quinta; Microtel; Baymont; Howard Johnson; Travelodge; Wingate; Hawthorn = Hawthorn Suites | Hawthorn Extended Stay; AmericInn; Echo Suites
marriott: Marriott; Courtyard = ~Courtyard | Courtyard by Marriott; Fairfield = ~Fairfield | Fairfield Inn | Fairfield by Marriott; Residence Inn; Sheraton; Westin; SpringHill Suites = SpringHill | SpringHill Suites; TownePlace Suites = TownePlace | TownePlace Suites; Renaissance = ~Renaissance; Ritz-Carlton; Aloft; Four Points; AC Hotels = AC Hotel | AC Hotels; Moxy; St. Regis; citizenM
choice: Choice Hotels; Comfort Inn = Comfort Inn | Comfort Suites; Quality Inn; Sleep Inn; Cambria; Clarion; Econo Lodge; Rodeway Inn; Radisson; Country Inn & Suites
bestwestern: Best Western
motel6: Motel 6
redroof: Red Roof = Red Roof | Red Roof Inn
extendedstay: Extended Stay America
drury: Drury = Drury | Drury Inn
omni: Omni = Omni | Omni Hotels
loews: Loews
fourseasons: Four Seasons
sonesta: Sonesta
accor: Accor; Novotel; Sofitel
virgin: Virgin Hotels
""",
    "airlines": """
delta: Delta = Delta | Delta Air Lines | Delta Airlines
american: American Airlines = American Airlines | ~American
southwest: Southwest = Southwest Airlines | ~Southwest
united: United Airlines = United Airlines | ~United
jetblue: JetBlue = JetBlue | Jet Blue
alaska: Alaska Airlines = Alaska Airlines | Alaska Air | ~Alaska; Hawaiian Airlines = Hawaiian Airlines | ~Hawaiian
spirit: Spirit = Spirit Airlines | ~Spirit
frontier: Frontier = Frontier Airlines | ~Frontier
allegiant: Allegiant; Sun Country
breeze: Breeze = Breeze Airways | ~Breeze
avelo: Avelo
aircanada: Air Canada
westjet: WestJet
jsx: JSX
virgin: Virgin Atlantic
""",
    "make-up": """
loreal: Maybelline = Maybelline | Maybelline New York; L'Oréal = L'Oréal | L'Oréal Paris | l'oréal; NYX = NYX | NYX Professional Makeup | nyx; Lancôme; Urban Decay; IT Cosmetics; Garnier; Yves Saint Laurent = Yves Saint Laurent | YSL; Armani = Armani | Giorgio Armani | Armani Beauty; Dermablend
estee: Estée Lauder; Clinique; MAC = MAC | M.A.C | MAC Cosmetics | mac; Bobbi Brown; Too Faced; Smashbox; Tom Ford; La Mer; The Ordinary
lvmh: Benefit = ~Benefit | Benefit Cosmetics; Fenty Beauty = Fenty | Fenty Beauty; Dior; Guerlain; Givenchy; Make Up For Ever = Make Up For Ever | Makeup Forever; Sephora Collection
elf: e.l.f. = e.l.f. | e.l.f. Cosmetics | elf Cosmetics | Elf Cosmetics | ELF; Rhode
coty: CoverGirl = CoverGirl | Cover Girl; Rimmel; Kylie Cosmetics; Gucci Beauty; Sally Hansen
revlon: Revlon; Almay; Elizabeth Arden
milani: Milani
wetnwild: Wet n Wild = Wet n Wild | Wet 'n' Wild | wet 'n' wild | Wet & Wild; Physicians Formula
shiseido: NARS; Shiseido; Clé de Peau
lauramercier: Laura Mercier; bareMinerals; Buxom
rare: Rare Beauty
tilbury: Charlotte Tilbury
chanel: Chanel
huda: Huda Beauty
tarte: Tarte
anastasia: Anastasia Beverly Hills = Anastasia | Anastasia Beverly Hills
unilever: Hourglass = ~Hourglass
glossier: Glossier
ilia: ILIA
merit: Merit = ~Merit | Merit Beauty
saie: Saie
kosas: Kosas
haus: Haus Labs
stila: Stila
neutrogena: Neutrogena
burts: Burt's Bees
cosnova: Catrice; Essence = ~Essence | Essence Cosmetics
colourpop: ColourPop
morphe: Morphe
patmcgrath: Pat McGrath
patrickta: Patrick Ta
jonesroad: Jones Road
thrive: Thrive Causemetics
geller: Laura Geller
marykay: Mary Kay
avon: Avon
kvd: KVD Beauty = KVD | KVD Beauty
rms: RMS Beauty
tower28: Tower 28
""",
    "coffee chains": """
starbucks: Starbucks
dunkin: Dunkin' = Dunkin' | Dunkin' Donuts
dutchbros: Dutch Bros = Dutch Bros | Dutch Brothers
peets: Peet's
caribou: Caribou Coffee = ~Caribou | Caribou Coffee
timhortons: Tim Hortons = Tim Hortons | Tims; Burger King
scooters: Scooter's = Scooter's | Scooter's Coffee
sevenbrew: 7 Brew = 7 Brew | 7Brew
blackrock: Black Rock Coffee
biggby: Biggby
philz: Philz
bluebottle: Blue Bottle
mcdonalds: McDonald's = McDonald's | McCafé
krispy: Krispy Kreme
panera: Panera
coffeebean: The Coffee Bean = Coffee Bean & Tea Leaf | The Coffee Bean
wawa: Wawa
sheetz: Sheetz
seveneleven: 7-Eleven
intelligentsia: Intelligentsia
stumptown: Stumptown
gregorys: Gregorys Coffee
lacolombe: La Colombe
luckin: Luckin
humanbean: Human Bean
ziggis: Ziggi's
chickfila: Chick-fil-A
wendys: Wendy's
nespresso: Nespresso
""",
    "burger chains": """
mcdonalds: McDonald's
burgerking: Burger King; Popeyes; Firehouse Subs; Tim Hortons
wendys: Wendy's
jack: Jack in the Box
deltaco: Del Taco
fiveguys: Five Guys
innout: In-N-Out = In-N-Out | In-N-Out Burger
shakeshack: Shake Shack
whataburger: Whataburger
culvers: Culver's
inspire: Sonic = Sonic | Sonic Drive-In; Arby's; Jimmy John's; Dunkin'
cke: Carl's Jr.; Hardee's
checkers: Checkers = ~Checkers; Rally's
whitecastle: White Castle
smashburger: Smashburger
freddys: Freddy's
steaknshake: Steak 'n Shake
aw: A&W
dairyqueen: Dairy Queen = Dairy Queen | DQ
krystal: Krystal
yum: The Habit = The Habit | Habit Burger; Taco Bell; KFC; Pizza Hut
fatburger: Fatburger
chickfila: Chick-fil-A
subway: Subway = ~Subway
chipotle: Chipotle
canes: Raising Cane's = Raising Cane's | Cane's
panera: Panera
wingstop: Wingstop
zaxbys: Zaxby's
jerseymikes: Jersey Mike's
elpolloloco: El Pollo Loco
panda: Panda Express
starbucks: Starbucks
cookout: Cook Out
bojangles: Bojangles
churchs: Church's = Church's | Church's Chicken
potbelly: Potbelly
sweetgreen: Sweetgreen
cava: CAVA = Cava
qdoba: Qdoba
burgerfi: BurgerFi
""",
    "bacon": """
oscarmayer: Oscar Mayer = Oscar Mayer | Oscar Meyer
hormel: Hormel; Applegate
tyson: Wright = Wright | Wright Brand; Jimmy Dean; Tyson; Hillshire Farm = Hillshire Farm | Hillshire
smithfield: Smithfield; Farmland = ~Farmland; Gwaltney; Eckrich; John Morrell; Patrick Cudahy
nueskes: Nueske's
kirkland: Kirkland = Kirkland | Kirkland Signature
boarshead: Boar's Head
perdue: Niman Ranch; Coleman Natural = Coleman | Coleman Natural
pedersons: Pederson's
wellshire: Wellshire
walmart: Great Value
target: Good & Gather
bars: Bar-S
sugardale: Sugardale
hatfield: Hatfield
hemplers: Hempler's
dailys: Daily's
tillamook: Tillamook
bentons: Benton's
northcountry: North Country Smokehouse
plumrose: Plumrose; Swift = ~Swift
vanderose: Vande Rose
butcherbox: ButcherBox
organicprairie: Organic Prairie
wholefoods: 365 by Whole Foods = 365 by Whole Foods | Whole Foods 365
kroger: Simple Truth
beeler: Beeler's
truestory: True Story
farmerjohn: Farmer John
""",
    "chicken": """
tyson: Tyson; NatureRaised Farms = NatureRaised Farms | Nature Raised Farms; Hillshire Farm; Smart Chicken
sanderson: Sanderson Farms = Sanderson Farms | Sanderson | Wayne-Sanderson | Wayne-Sanderson Farms; Wayne Farms
perdue: Perdue; Harvestland; Coleman = Coleman | Coleman Natural; Draper Valley; Petaluma Poultry
bellevans: Bell & Evans
foster: Foster Farms
pilgrims: Pilgrim's = Pilgrim's | Pilgrim's Pride; Just Bare; Gold'n Plump
koch: Koch Foods
springer: Springer Mountain
marys: Mary's
murrays: Murray's
applegate: Applegate
kirkland: Kirkland = Kirkland | Kirkland Signature
kroger: Simple Truth
wholefoods: 365 by Whole Foods = 365 by Whole Foods | Whole Foods 365
albertsons: Open Nature; O Organics
target: Good & Gather
walmart: Great Value
amick: Amick Farms
mountaire: Mountaire
miller: Miller Poultry
redbird: Red Bird Farms = Red Bird | Redbird
joyce: Joyce Farms
farmerfocus: Farmer Focus
empire: Empire Kosher
claxton: Claxton
case: Case Farms
butcherbox: ButcherBox
georges: George's
crowdcow: Crowd Cow
"""}


def rows():
    out = []
    for kind, text in LIST.items():
        for line in text.strip().splitlines():
            fam, rest = line.split(": ", 1)
            for c in rest.split("; "):
                name, _, sp = c.partition(" = ")
                for s in (sp or name).split(" | "):
                    out.append({"kind": kind, "family": fam, "company": name, "spelling": s.lstrip("~"), "everyday_word": int(s.startswith("~"))})
    return out


def text():
    s = io.StringIO()
    w = csv.DictWriter(s, ["kind", "family", "company", "spelling", "everyday_word"], lineterminator="\n")
    w.writeheader()
    w.writerows(rows())
    return s.getvalue()


if __name__ == "__main__":
    p = K.PREREG / "inputs" / "rivals_v1_02.csv"
    if "--write" in sys.argv:
        p.write_text(text(), encoding="utf-8")
    r = rows()
    print(len(r), "spellings,", len({(x["kind"], x["company"]) for x in r}), "companies,", "same as the file" if p.exists() and p.read_text(encoding="utf-8") == text() else "DIFFERS")

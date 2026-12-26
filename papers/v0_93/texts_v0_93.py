#!/usr/bin/env python3
"""texts_v0_93.py -- the words of v0.93 (how much of what AI recommends is missing from our brand lists?), written on December 25, 2026, before any coverage was counted.
The study is a count without a verdict, so no sentence calls a category or a list good or bad. Figures come from the scorers' files: v93_counts.json, v93_brands.csv and
v93_anywhere.json. The figures are checked against the table of brands. Usage: see texts_kit.py. The paper's frame is v0_93_paper_template.md."""
import csv
import json
import re
import sys

sys.dont_write_bytecode = True
import texts_kit as T  # noqa: E402

NN, CODE = "93", "TS-BR-v0.93-r2"
PAPER, PAPER_SUB = "How Much of What AI Recommends Is Missing from Our Brand Lists?", "A Count in 11 US Categories, Without a Verdict"
KICKER, KICKER_2 = "BRIEF · THE BRANDS WE DON'T FOLLOW", "WHAT WE COUNTED AND WHAT IT MEANS"
SUBJECT = "Brief: what share of the brands that AI recommends is on our fixed lists (AIAS v0.93)."
STUDY = T.ROOT / "osf/v93"
CAT = {"v0.20": "skincare", "v0.21": "makeup", "v0.23": "premium spirits", "INS": "car insurance", "HOT": "hotel chains", "GRO": "grocery chains", "QSR": "fast food", "APR": "clothing and department stores", "PHA": "pharmacies", "CVF": "convenience and fuel", "FAS": "luxury fashion"}
SEEN = ("v0.20", "v0.21", "v0.23")
MAX_UNKNOWN = .02
SHOWN = 12                                   # missing brands printed by name for a category in the paper; the public file has all

# A reading of the locked file of names, on December 25, 2026 and before the count, found names that aren't missing brands of their own. The count follows the locked file.
# The texts leave these names out of every list of missing brands, and print how much they could move a category.
SECOND = {"v0.21": {"Anastasia": "Anastasia Beverly Hills", "Bobbi": "Bobbi Brown", "Charlotte": "Charlotte Tilbury", "Haus": "Haus Labs"}, "QSR": {"Panda": "Panda Express"},
          "PHA": {"Good Neighbor": "Good Neighbor Pharmacy", "Optum": "Optum Rx"}, "CVF": {"Murphy USA": "Murphy USA", "Pilot": "Pilot Flying J", "Quick Trip": "QuikTrip"}}      # other names of listed brands
SHORT = {"v0.21": {"IT": "IT Cosmetics", "Milk": "Milk Makeup", "Zao": "ZAO Makeup"}, "v0.23": {"Poli": "Jacopo Poli"}, "FAS": {"Mansur": "Mansur Gavriel"}}      # short names of other missing brands
NO_BRAND = {"v0.23": ("Cacha\u00e7a", "Sambuca"), "HOT": ("Lodge at",), "APR": ("Adaptive", "Tall Size"), "PHA": ("Farmacia", "Family Pharmacy")}


def odd(c, brand):
    """What a name of the file is, if it's no missing brand of its own."""
    return "listed, other name" if brand in SECOND.get(c, {}) else "short name" if brand in SHORT.get(c, {}) else "no brand" if brand in NO_BRAND.get(c, ()) else ""


def nice(m):
    """claude-fable-5-2 -> Claude Fable 5.2"""
    m = re.sub(r"(?<=\d)-(?=\d)", ".", m)
    m = re.sub(r"^gpt-", "GPT-", m)
    head, *rest = m.split("-", 2) if m.startswith("GPT-") else (None, *m.split("-"))
    return (f"{head}-" if head else "") + " ".join(T.cap(x) for x in " ".join(rest).replace("-", " ").split())


def pct(x, bars=()):
    return T.safe(100 * x, 0, bars) + "%"


def share(x):
    return "not asked" if x is None or x.get("cover") is None else pct(x["cover"])


def ci(x):
    """An end over 100% is printed as 100%, and one under zero as 0%."""
    return f"{T.safe(100 * max(0, x['low']))} to {T.safe(100 * min(1, x['high']))}"


LABEL = {"TA": "TravelCenters of America", "Cincinnati": "Cincinnati Insurance", "Drury": "Drury Hotels"}      # after the count: names that a reader may not know in their short form


def label(b):
    return LABEL.get(b, b)


def places(x):
    return "none" if x is None else T.rnd(x, 0 if float(x).is_integer() else 1)


class Result(T.Base):
    H = None

    def __init__(self, folder, released=False):
        super().__init__(folder, released)
        self.reg = (STUDY / "prereg/PRE_REGISTRATION_v0_93.md").read_text(encoding="utf-8")
        self.cannot = re.search(r"\*\*What no figure here can say\.\*\* (.+)", self.reg).group(1).strip()
        self.c = self.json("v93_counts.json")["categories"]
        self.any = self.json("v93_anywhere.json")
        with (self.dir / "v93_brands.csv").open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        self.brands = {c: sorted(({**r, "share": float(r["share"]), "listed": r["listed"] == "1", "place_open": int(r["place_open"])} for r in rows if r["category"] == c), key=lambda r: (r["place_open"], r["brand"])) for c in CAT}
        if set(self.c) != set(CAT):
            T.stop("the file doesn't hold the eleven categories")
        self.check()
        self.good = [c for c in CAT if self.c[c]["cover"] is not None and self.c[c]["enough_sorted"]]
        self.bad = [c for c in CAT if c not in self.good]
        self.order = sorted(self.good, key=lambda c: (-self.c[c]["cover"], CAT[c]))
        self.ending = "NO FIGURE" if not self.good else "ALL" if not self.bad else f"{len(self.bad)} WITHOUT A FIGURE"
        self.set("n_fig", self.good, len(self.good), "categories with a figure")
        self.set("n_bad", self.bad, len(self.bad), "categories without a figure")
        self.set("bad", self.bad, T.words(CAT[c] for c in self.bad), "categories without a figure")
        if self.good:
            self.values()

    def check(self):
        for c, v in self.c.items():
            if v["enough_sorted"] != (v["unknown_share"] <= MAX_UNKNOWN):
                T.stop(f"{CAT[c]}: the rule on unsorted names isn't kept")
            if v["cover"] is None:
                continue
            on, all_ = sum(r["share"] for r in self.brands[c] if r["listed"]), sum(r["share"] for r in self.brands[c])
            if abs(on / all_ - v["cover"]) > .01 or not v["low"] <= v["cover"] <= v["high"]:
                T.stop(f"{CAT[c]}: the table of brands doesn't give the coverage")
            if sum(not r["listed"] and r["place_open"] <= 5 for r in self.brands[c]) != v["unlisted_in_open_top_5"]:
                T.stop(f"{CAT[c]}: the table of brands doesn't give the places")

    def values(self):
        c, g = self.c, self.good
        hi, lo = self.order[0], self.order[-1]
        for k, x in (("hi", hi), ("lo", lo)):
            self.set(k, c[x]["cover"], pct(c[x]["cover"], (90,)), f"{x}.cover"), self.set(k + "_cat", x, CAT[x], "category"), self.set(k + "_ci", [c[x]["low"], c[x]["high"]], ci(c[x]), f"{x}.low, high")
        self.set("answers", None, f"{sum(c[x]['answers'] for x in CAT):,}", "answers, all categories")
        self.set("names", None, f"{sum(c[x]['names'] for x in CAT):,}", "names, all categories")
        self.kind = "one" if len(g) == 1 else "same" if self.val["lo"] == self.val["hi"] else "many"
        self.top5 = [x for x in g if c[x]["unlisted_in_open_top_5"]]
        self.set("top5", self.top5, len(self.top5), "categories with an unlisted brand in the open top five")
        self.top5_odd = [x for x in self.top5 if all(odd(x, r["brand"]) for r in self.brands[x] if not r["listed"] and r["place_open"] <= 5)]
        self.set("top5_odd", self.top5_odd, len(self.top5_odd), "categories whose only unlisted names in the open top five aren't brands of their own")
        up = []
        for x in g:
            on, all_ = sum(r["share"] for r in self.brands[x] if r["listed"]), sum(r["share"] for r in self.brands[x])
            s, j = (sum(r["share"] for r in self.brands[x] if not r["listed"] and odd(x, r["brand"]) == k) for k in ("listed, other name", "no brand"))
            up.append((on + s) / (all_ - j) - on / all_)
        self.set("odd_gap", max(up), T.safe(100 * max(up), 1), "v93_brands.csv: other names of listed brands counted as listed, names of no brand left out, largest change")
        self.lost = [(c[x]["places_lost_by_listed_top_10_median"], x) for x in g if c[x]["places_lost_by_listed_top_10_median"] is not None]
        for k, f in (("lost_hi", max), ("lost_lo", min)):
            v = f(self.lost, key=lambda q: q[0])[0] if self.lost else 0
            self.set(k, v, places(v), "places_lost_by_listed_top_10_median")
        self.owner = "HOT" in g                                 # the locked file marks owners for hotels only
        if any(abs((c[x]["with_the_owners_smaller_brands"]["cover"] or 0) - c[x]["cover"]) > 1e-9 for x in g if x != "HOT"):
            T.stop("an owner is marked outside hotels, and the texts say that none is")
        if self.owner:
            self.set("own_a", c["HOT"]["cover"], pct(c["HOT"]["cover"], (90,)), "HOT.cover"), self.set("own_b", None, share(c["HOT"]["with_the_owners_smaller_brands"]), "HOT.with_the_owners_smaller_brands")
        a = [abs(self.any[x]["cover"] - c[x]["cover"]) for x in g if self.any[x]["cover"] is not None]
        self.set("any_gap", max(a, default=0), T.safe(100 * max(a, default=0)), "v93_anywhere.json less cover, largest difference")
        w = max((x for x in g if self.any[x]["cover"] is not None), key=lambda x: abs(self.any[x]["cover"] - c[x]["cover"]))
        self.set("any_cat", w, CAT[w], "the category of the largest difference"), self.set("any_a", c[w]["cover"], pct(c[w]["cover"]), f"{w}.cover"), self.set("any_b", self.any[w]["cover"], pct(self.any[w]["cover"]), f"v93_anywhere.json, {w}.cover")
        self.ties = [x for x in g if sum(r["listed"] and int(r["place_on_list"]) <= 10 for r in self.brands[x]) > 10]
        self.set("ties", self.ties, T.words(CAT[x] for x in self.ties), "v93_brands.csv: more than ten listed brands in the first ten places")
        for x in g:                                            # after the count: how much five missing brands would add
            on, all_, five = sum(r["share"] for r in self.brands[x] if r["listed"]), sum(r["share"] for r in self.brands[x]), self.missing(x, 5)
            s = sum(r["share"] for r in five)
            out = max(all_ - on, 1e-9)
            self.set("gap_" + CAT[x].split()[0], s / out, pct(s / out), "v93_brands.csv: the five missing brands named most, share of all missing names")
            self.set("five_" + CAT[x].split()[0], (on + s) / all_, pct((on + s) / all_), "v93_brands.csv: coverage if the list held those five")
        none = [c[x]["answers_without_a_listed_brand"] for x in g]
        self.set("none_hi", max(none), pct(max(none)), "answers_without_a_listed_brand")
        self.high = [x for x in g if c[x]["cover"] > .9]
        p = T.HERE / "posthoc_owner_v0_93.json"                 # after the count: hotels written with their owner (log, Entry 5)
        self.H = None if self.madeup or not p.exists() else json.loads(p.read_text(encoding="utf-8"))["hotels"]
        if self.H:
            a, b = self.H["as counted"], self.H['chain before "by" its owner']
            if abs(a["cover"] - c["HOT"]["cover"]) > 1e-9:
                T.stop("the check on hotels doesn't start from the published figure")
            n = lambda x, k: next(r[2] for r in x["first_ten"] if r[0] == k)      # noqa: E731
            for k, x in (("ow_b", b["cover"]), ("ow_h1", n(a, "Hampton")), ("ow_h2", n(b, "Hampton")), ("ow_i1", n(a, "Hilton")), ("ow_i2", n(b, "Hilton"))):
                self.set(k, x, pct(x), "posthoc_owner_v0_93.json")
            self.set("ow_ci", [b["low"], b["high"]], ci(b), "posthoc_owner_v0_93.json"), self.set("ow_aci", [a["low"], a["high"]], ci(a), "posthoc_owner_v0_93.json")
            for k, x in (("ow_g1", a), ("ow_g2", b)):
                v = x["by_ai"].values()
                self.set(k, max(v) - min(v), T.safe(100 * (max(v) - min(v))), "posthoc_owner_v0_93.json, by_ai, highest less lowest")
        self.set("high", self.high, T.words(CAT[x] for x in self.high), "cover above 90%")
        self.zero = [x for x in g if not c[x]["unlisted_brands"]]

    def missing(self, c, n):
        return [r for r in self.brands[c] if not r["listed"] and not odd(c, r["brand"])][:n]

    def named(self, c, n):
        m = self.missing(c, n)
        return ", ".join(f"{label(r['brand'])} ({pct(r['share'])})" for r in m) if m else "no brand is missing"


# ---------------------------------------------------------------- shared words
MAIN = {"many": "In the {{n_fig}} categories with a figure, the share of recommendations that goes to brands on our lists runs from {{lo}} in {{lo_cat}} to {{hi}} in {{hi_cat}}.", "same": "In each of the {{n_fig}} categories with a figure, {{lo}} of the recommendations go to brands on our lists.", "one": "Only {{lo_cat}} has a figure: {{lo}} of the recommendations go to brands on our list."}
NOBAD = "For {{bad}} there is no figure, because more than 2% of the names could not be sorted."
SEEN_NOTE = "A star marks a list whose coverage had been seen on other answers before this count."
OWNERS = "Our file of names marks the owner for hotels only. {0}In the other categories a missing brand can belong to a company on our list, as Vons does to Albertsons and Old Navy to Gap."
OWNERS_HOT = "Counting a chain for the group on our list that owns it, such as Holiday Inn for IHG, takes hotels from {{own_a}} to {{own_b}}. "
ODD_5 = " ({{top5_odd}} of them only through a name that isn't a brand of its own)"
CARE = "Above 90% the lower end of a range may be too high, so {{high}} should be read with care."
INTERESTS = T.INTERESTS.format("this study", "The group has also invested in or works with makers of the AI models measured here. ", "Third System sells brand diagnostics. Low coverage is a flaw in what it sells, and also a reason to sell wider lists.")
OW_ABS = " In hotels the figure hangs on how an AI writes a name. If \"Hampton by Hilton\" counted for Hampton, which is missing from our list, it would be {{ow_b}} in place of {{own_a}}. This was worked out after the count."
OW_LIMIT_OLD = "One rule of the program lifts coverage a little: when a short entry holds a listed name and another one, it counts for the listed brand alone."
OW_LIMIT = "One rule of the program lifts coverage: when a short entry holds a listed name and another one, it counts for the listed brand alone. In hotels this matters, and section 3 gives the figure without it. In the other ten categories no entry opens with a brand outside our list and counts for one on it."
OW_PAPER = ("**Hotels written with their owner. This was worked out after the count.** \"Hampton by Hilton\" counts for Hilton, which is on our list, and \"Hampton Inn\" counts for Hampton, which is missing. So one chain is on the list or off it by how an AI writes it. The rule was registered with this example, and the count stands. "
            "If the first form counts for Hampton too, hotels have {{ow_b}} ({{ow_ci}}) in place of {{own_a}} ({{ow_aci}}). Hampton is then in {{ow_h2}} of the answers in place of {{ow_h1}}, and Hilton in {{ow_i2}} in place of {{ow_i1}}. The highest and the lowest AI are {{ow_g2}} points apart in place of {{ow_g1}}, so the AIs should not be compared in hotels by the table of coverage by AI.")
OW_ROWS = (("As counted", "as counted"), ("\"Hampton by Hilton\" as Hampton", 'chain before "by" its owner'), ("The same, however the owner is added", "chain with its owner, any form"), ("Hyatt Place and the like apart too", "every chain apart"))
OW_REPORT = "**Hotels hang on one rule.** \"Hampton by Hilton\" counts for Hilton, which is on our list, and \"Hampton Inn\" for Hampton, which isn't. If both count for Hampton, hotels fall from {{own_a}} to {{ow_b}} ({{ow_ci}}). We worked this out after the count. In the other ten categories it moves no printed figure."
OW_SITE = "One rule matters in hotels: \"Hampton by Hilton\" counts for Hilton, which is on our list, and \"Hampton Inn\" for Hampton, which isn't. If both count for Hampton, hotels fall from {{own_a}} to {{ow_b}} ({{ow_ci}}). We worked this out after the count (log, Entry 5)."
star = lambda c: T.cap(CAT[c]) + ("*" if c in SEEN else "")      # noqa: E731
md = lambda rows: "\n".join("| " + " | ".join(r) + " |" for r in rows)      # noqa: E731
AI_MORE = "Another session of the same model wrote this paper, the report and the site text before the count, and a program put in the figures and chose the sentences."


# ---------------------------------------------------------------- the paper
def odd5(res):
    return ODD_5 if res.top5_odd else ""


def main_line(res):
    return MAIN[res.kind] + (" " + NOBAD if res.bad else "")


def blocks(res):
    c, B = res.c, {"GROUP": T.group_text(res.reg, "10. One of a group"), "DECLARATIONS": T.declarations(res.reg, "11. Declarations", AI_MORE), "cannot": res.cannot, "owner_abstract": "", "owner_limit": OW_LIMIT_OLD}
    if not res.good:
        gone = "More than 2% of the names could not be sorted in any category, or there were no usable answers. By a rule fixed in advance there is no figure."
        return {**B, "abstract": gone, "RESULTS": gone, "discussion": "The study leaves its question open.", "APPENDIX": "No table is printed."}
    ids = list(res.order)
    models = sorted({m for x in ids for m in c[x]["by_ai"]})
    later = sorted({m for x in ids for m in c[x]["v1.44_by_ai"]})
    t1 = md([(star(x), pct(c[x]["cover"], (90,)), ci(c[x]), f"{c[x]['names']:,}", str(c[x]["questions"]), str(c[x]["unlisted_brands"])) for x in ids])
    t2 = md([(star(x), str(c[x]["unlisted_in_open_top_5"]), str(c[x]["unlisted_in_open_top_10"]), places(c[x]["places_lost_by_listed_top_10_median"]), pct(c[x]["answers_without_a_listed_brand"])) for x in ids])
    t3 = md([(star(x), share(c[x]), share(c[x]["with_the_owners_smaller_brands"]) if x == "HOT" else "not marked", share(res.any[x]), *(share(c[x]["by_study"].get(s)) for s in ("v0.75", "v1.28"))) for x in ids])
    t4 = md([(star(x), *(share(c[x]["by_ai"].get(m)) for m in models)) for x in ids])
    L = ["{{>main_line}} " + SEEN_NOTE + (" " + CARE if res.high else ""), "![The share of recommendations that goes to brands on our list, with 95% intervals over the questions. The order is by share and says nothing on the quality of a list.](figs/chart_01.pdf){width=100%}",
         "Table: Coverage, in percent of all brand recommendations, with a 95% interval over the questions. An end above 100% is printed as 100%.", "| Category | On our list | 95% interval | Names | Questions | Missing brands |\n|:-------------------------|---:|:-------|---:|---:|---:|\n" + t1, "## Places",
         ("In {{top5}} of the {{n_fig}} categories" + odd5(res) + " at least one of the five brands named most is not on our list. " if res.top5 else "In no category with a figure is one of the five brands named most missing from our list. ")
         + ("The first ten listed brands lose a median of {{lost_lo}} to {{lost_hi}} places, depending on the category, once every recommended brand counts." if res.val["lost_lo"] != res.val["lost_hi"] else "Once every recommended brand counts, the median number of places that the first ten listed brands lose is {{lost_hi}} in each category."),
         *(["In {{ties}} more than ten listed brands share the first ten places, and all of them count in the median."] if res.ties else []), "Table: Places. The last column is the share of answers that name no brand on our list.", "| Category | Missing in the top 5 | Missing in the top 10 | Places lost, median | No listed brand |\n|:-------------------------|---:|---:|---:|---:|\n" + t2, "## Other ways of counting",
         OWNERS.format(OWNERS_HOT if res.owner else "") + " Reading every known name anywhere in the text, descriptions included, changes {{any_cat}} most, from {{any_a}} to {{any_b}}. The others change less.",
         "**Names that are no missing brand.** A reading of the locked file of names before the count found ten that are other names of brands on our lists (Panda for Panda Express), five short names of other missing brands and seven that name no brand of the category (Sambuca). The count follows the locked file and takes the first and the last kind for missing brands. Read right, no category would rise by more than {{odd_gap}} points. The lists of missing brands leave all 22 out, and the tables of places mark them.",
         "Table: Coverage counted in other ways, and by study.", "| Category | Main | With owners | Anywhere in the text | v0.75 | v1.28 |\n|:-------------------------|---:|---:|---:|---:|---:|\n" + t3,
         "Table: Coverage by AI, in the main answers.", "| Category | " + " | ".join(map(nice, models)) + " |\n|:-------------------------|" + "---:|" * len(models) + "\n" + t4]
    if set(res.good) >= {"GRO", "HOT", "v0.23"}:
        L += ["**A few big names or many small ones? This was worked out after the count.** Both. The five missing brands named most hold {{gap_grocery}} of the missing names in grocery, {{gap_hotel}} in hotels and {{gap_premium}} in premium spirits. The rest is spread over dozens of brands. If our lists held those five, coverage would be {{five_grocery}} in grocery, {{five_hotel}} in hotels and {{five_premium}} in premium spirits. The five were picked by the same answers, so on new answers they would probably add less."]
    if res.H:
        L += [OW_PAPER, "Table: Hotels read in four ways, worked out after the count. Coverage in percent, with a 95% interval over the questions, and by AI.", "| How a name is read | On our list | 95% interval | " + " | ".join(map(nice, models)) + " |\n|:-----------------------------|---:|:-------|" + "---:|" * len(models) + "\n" + md([(t, pct(res.H[k]["cover"]), ci(res.H[k]), *(pct(res.H[k]["by_ai"][m]) for m in models)) for t, k in OW_ROWS])]
        B["owner_abstract"], B["owner_limit"] = OW_ABS, OW_LIMIT
    if later:
        x144 = [x for x in ids if c[x]["v1.44_by_ai"]]
        rows = [(nice(m), *(share(c[x]["v1.44_by_ai"].get(m)) for x in x144)) for m in later]
        L += ["The answers of v1.44 come from older and newer models. In skincare, makeup and spirits they use 30 of the same questions, and in hotels and car insurance older models answered 24. They stand beside the count and do not enter it. A cell says \"not asked\" where the study did not put its questions to that model in that category.", "Table: Coverage in the answers of v1.44, by AI.",
              "| AI | " + " | ".join(star(x) for x in x144) + " |\n|:-------------------------|" + "---:|" * len(x144) + "\n" + md(rows)]
    A = ["The first ten places in each category when every recommended brand counts. *Share* is the share of answers that recommend the brand, and brands with equal shares have the same place. The public file `v93_brands.csv` has every brand. A brand is missing from our list because we did not follow it. A name stands here because AI gave it, and the brand may have closed or changed its name since. Nothing here is a statement about a company or its products."]
    for x in ids:
        ten = [r for r in res.brands[x] if r["place_open"] <= 10][:15]
        A += [f"Table: {star(x)}.", "| Place | Brand | Share | Place on our list |\n|---:|:-----------------------------------|---:|---:|\n" + md([(str(r["place_open"]), label(r["brand"]), pct(r["share"]), r["place_on_list"] if r["listed"] else odd(x, r["brand"]) or "missing") for r in ten]), f"**Missing and named most:** {res.named(x, SHOWN)}." + (" If \"Hampton by Hilton\" counts for Hampton, Hampton is in {{ow_h2}} of the answers, about as many as Hyatt, and the two stand first (section 3)." if x == "HOT" and res.H else "")]
    B["main_line"] = main_line(res)
    B["RESULTS"], B["APPENDIX"] = "\n\n".join(L), "\n\n".join(A)
    B["abstract"] = main_line(res) + (" In {{top5}} of them" + odd5(res) + " at least one of the five brands named most is missing from our list." if res.top5 else " None of the five brands named most is missing from our list in any of them.")
    B["discussion"] = "A brand's Presence does not suffer from a missing rival, because it is the share of answers that name the brand itself. A place does suffer. \"Third of 24\" means third among the brands we thought of, and a missing brand can only push a place down, never up. A place of ours should therefore be read together with the coverage of its category."
    return B


# ---------------------------------------------------------------- the report
def report(res):
    seen = "\u2022 For skincare, makeup and spirits we'd already seen coverage on other answers. A star marks them."
    disc = {"conflicts_of_interest": INTERESTS, "held_out_brands": "Shops are left out in skincare, makeup, spirits and luxury fashion, and so are price comparison sites, delivery services and discount cards. The files of the registration hold every name.",
            "ai_use": "Anthropic's Claude (Claude Opus 5.6) wrote the rules, the program that reads the answers, the lists of names and this brief. Claude Fable 5.2, from the same maker, gave a third of the main answers. " + T.AUTHOR_LINE,
            "independence": "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts."}
    base = {"title": "How much of what AI recommends is on our brand lists?", "disc": disc, "chart": bool(res.good),
            "notes": ["2,970 public answers of v0.75 and v1.28, December 2026: three AIs, web search off, three runs a question. A recommendation is a brand name that opens an entry of the answer. The range treats the questions as a sample. These answers had been used before for other questions.",
                      "One of twelve studies that make no new AI calls. The register lists all twelve: https://osf.io/ec6wh, folder registers/free_studies_2026-12-25. The rules are at github.com/thirdsystem-aias/aias, tag v0.93-prereg-r1. We wrote this text before the count, and a program filled in the numbers." + (" What was added later is in the study's log, Entries 4 and 5." if res.H else "")]}
    if not res.good:
        gone = "Too many names couldn't be sorted, so by our own rule there's no figure."
        return {**base, "stand": "Our scores follow fixed lists of brands. We wanted to count how much of what AI recommends is on them.[1] " + gone + "[2]", "numbers": [("0", "Categories with a figure", "Of 11"), ("11", "Categories without a figure", "Our rule allows 2% unsorted"), ("2,970", "Answers read", "From two studies")],
                "sections": [("What we counted", [f"**No figure.** {gone}"]), ("What to do", ["\u2022 Read a place of ours as a place among the brands we follow."]), ("What it can't show", [f"\u2022 **What no figure here can say.** {res.cannot}"])], "splits": (1,), "table_title": "No table",
                "lead": "No category has a figure, so there's no table.", "tables": [(("Category", "Figure"), [(T.cap(CAT[c]), "no figure") for c in CAT], (.6, .4))]}
    found = [{"many": "**Our lists hold between {{lo}} ({{lo_cat}}) and {{hi}} ({{hi_cat}}) of what three AIs recommend, depending on the category.**", "same": "**Our lists hold {{lo}} of what three AIs recommend, in each category with a figure.**", "one": "**In {{lo_cat}} our list holds {{lo}} of what three AIs recommend.**"}[res.kind] + " It's a count. There's no bar in it and no verdict." + (" For {{bad}} there's no figure, because too many names couldn't be sorted." if res.bad else ""),
             "**A brand's own score stands.** Presence is the share of answers that name the brand. A missing rival doesn't change it.",
             "**Places are another matter.** \"Third of 24\" means third among the brands we thought of. " + ("In {{top5}} of the {{n_fig}} categories" + odd5(res) + " at least one of the five brands named most isn't on our list. " if res.top5 else "None of the five brands named most is missing from our lists in any category with a figure. ")
             + ("The first ten listed brands lose a median of {{lost_lo}} to {{lost_hi}} places, depending on the category, when every recommended brand counts." if res.val["lost_lo"] != res.val["lost_hi"] else "When every recommended brand counts, the median number of places that the first ten listed brands lose is {{lost_hi}}."),
             "**Owners.** " + OWNERS.format(OWNERS_HOT if res.owner else ""),
             *([OW_REPORT] if res.H else []),
             "**Another way to read.** Taking every known name anywhere in an answer changes {{any_cat}} most, from {{any_a}} to {{any_b}}. The others change less."]
    limits = [f"\u2022 **What no figure here can say.** {res.cannot}", "\u2022 Coverage depends on how many brands we follow, 16 to 24 a category, and on how wide the category is. Spirits runs from whiskey to vodka.", seen,
              *(["\u2022 " + CARE] if res.high else []), "\u2022 One AI session sorted the names. A second session of the same model agreed on 99% of 330. A brand that this model doesn't know can be missed twice.", "\u2022 A few names in our file are other names of listed brands, or no brand. We left them out of the table. Read right, they'd lift no category by more than {{odd_gap}} points.",
              "\u2022 A name is here because AI gave it. The brand may have closed or changed its name.", "\u2022 Three AIs, US English, no web search. The apps your buyers use may answer differently."]
    rows = [(star(x) + (" (see page 2)" if x == "HOT" and res.H else ""), pct(res.c[x]["cover"], (90,)), ci(res.c[x]), str(res.c[x]["unlisted_in_open_top_5"]), places(res.c[x]["places_lost_by_listed_top_10_median"]), res.named(x, 3)) for x in res.order] + [(star(x), "no figure", "", "", "", "") for x in res.bad]
    return {**base, "stand": "Our scores follow a fixed list of brands in each category. A brand that isn't on it is invisible to us, however often AI names it. We counted how much of what three AIs recommend is on our lists, and what's missing.[1] It's a count and gives no verdict.[2]",
            "numbers": [("{{lo}}", "Of recommendations are on our list, at the lowest", T.cap(CAT[res.order[-1]]) + ", {{lo_ci}}"), ("{{hi}}", "Of recommendations are on our list, at the highest", T.cap(CAT[res.order[0]]) + ", {{hi_ci}}"), ("{{top5}}", "Categories where a brand in the top five is missing", "Of {{n_fig}} with a figure")],
            "sections": [("What we counted", found), ("What to do", ["\u2022 **Read your place as \"among the brands we follow\", with the coverage of your category beside it.** The next page has both, and the brands our list left out.", "\u2022 Read your Presence as it stands."]), ("What we'll do", ["\u2022 Our reports will print coverage beside every place, and new lists will start from what AI names."]), ("What it can't show", limits)],
            "splits": (1, 2), "table_title": "Every category and who is missing", "lead": "**A description. No category and no list is called good or bad.** <i>On our list</i> is the share of all recommendations. <i>Top 5</i> is how many of the five brands named most aren't on our list. <i>Places lost</i> is the median for our first ten brands. After each missing brand stands the share of answers that recommend it.".replace("<i>", "").replace("</i>", ""),
            "tables": [(("Category", "On our list", "Range, %", "Top 5", "Places lost", "Missing and named most"), rows, (.19, .1, .1, .07, .09, .45))]}


# ---------------------------------------------------------------- the chart
def chart(res):
    rows = [{"name": star(x), "at": 100 * res.c[x]["cover"], "interval": [100 * max(0, res.c[x]["low"]), 100 * min(1, res.c[x]["high"])], "text": f"{pct(res.c[x]['cover'], (90,))} ({ci(res.c[x])})"} for x in res.order]
    return {"title": "How much of what AI recommends is on our lists", "sub": "Share of all brand recommendations that goes to listed brands, with 95% intervals", "note": "A count without a verdict. * Coverage seen before on other answers.", "question": "What share of AI recommendations goes to brands on our lists?",
            "rows": rows, "span": (0, 100), "lines": [], "ticks": [0, 20, 40, 60, 80, 100], "tick": lambda x: f"{x}%", "file": "v93_counts.json", "report_height": 2.95}


# ---------------------------------------------------------------- the site
def site(res):
    ind = ["Skincare", "Cosmetics", "Spirits", "Car insurance", "Hotels", "Grocery", "Fast food", "Clothing and department stores", "Pharmacies", "Convenience and fuel", "Fashion and luxury"]
    head = "Our scores follow a fixed list of brands in each category. A brand that isn't on it is invisible to us, however often AI names it. So we went back to 2,970 answers from three AI models and counted the brands they recommend. "
    end = "A brand's own score doesn't suffer from a missing rival. Its place does, because a place is only among the brands we follow, so read it with the coverage of its category beside it. This is a count and gives no verdict. A missing brand isn't better for being missing, and nothing here says that it sells more. It's one of twelve studies that use answers we already had."
    if not res.good:
        found, mid, value, by = "No figure: too many brand names in the AI answers couldn\u2019t be sorted, so we can\u2019t say how much of them our lists hold.", "Too many names couldn't be sorted, so by our own rule there's no figure. ", "No figure", ""
    else:
        found = "Of the brand recommendations of three AIs, {{lo}} to {{hi}} go to brands on our lists, depending on the category. It\u2019s a count, without a verdict." if res.kind == "many" else "In each category with a figure, {{lo}} of three AIs\u2019 brand recommendations go to our lists. It\u2019s a count, without a verdict." if res.kind == "same" else "In {{lo_cat}}, {{lo}} of three AIs\u2019 brand recommendations go to brands on our list. It\u2019s a count, without a verdict."
        mid = ("Between {{lo}} of the recommendations ({{lo_cat}}) and {{hi}} ({{hi_cat}}) go to brands on our lists. " if res.kind == "many" else "In each category with a figure, {{lo}} of the recommendations go to brands on our lists. " if res.kind == "same" else "In {{lo_cat}}, {{lo}} of the recommendations go to brands on our list. ") + ("In {{top5}} of the {{n_fig}} categories" + odd5(res) + " a brand among the five named most is missing from our list. " if res.top5 else "None of the five brands named most is missing from our lists in any category with a figure. ") + ("There's no figure for {{bad}}. " if res.bad else "")
        value, by = {"many": "{{lo}} to {{hi}}, by category", "same": "{{lo}} in each category", "one": "{{lo}} in {{lo_cat}}"}[res.kind], "By category, with 95% ranges: " + "; ".join(f"{star(x)} {pct(res.c[x]['cover'], (90,))} ({ci(res.c[x])})" for x in res.order) + ". " + SEEN_NOTE + (" " + CARE if res.high else "")
    return {"title": "How much of what AI recommends is on our brand lists?", "caption": "2,970 archived answers of two studies in 11 US categories, three AI models, web search off, December 2026.", "topic": "What share of AI's brand recommendations goes to the fixed lists behind our scores", "found": found, "ind": ind, "short": head + mid + end,
            "table_title": "One count", "columns": ["Count", "Result"], "intro": "The rules, the lists of names and the program that reads the answers were public before the count. The text was written before it too. The answers had been used before for other questions.",
            "rows": [{"id": "1", "name": "The share of recommendations that goes to brands on our lists.", "role": "Count", "value": value, "bar": "There's no bar and no verdict.", "verdict": "NO VERDICT", "ask": "How much of what AI recommends do our lists hold?", "note": ""}],
            "more": " ".join(x for x in (by, OWNERS.format(OWNERS_HOT if res.owner else "") if res.good else "", OW_SITE if res.H else "", "A few names in our file are other names of listed brands, or no brand. Read right, they'd lift no category by more than {{odd_gap}} points." if res.good else "", "What no figure here can say: " + res.cannot, f"This is one of twelve studies that make no new calls. The register lists them all: {T.REGISTER}.") if x)}


if __name__ == "__main__":
    T.run(sys.modules["__main__"])

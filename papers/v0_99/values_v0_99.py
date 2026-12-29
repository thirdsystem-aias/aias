#!/usr/bin/env python3
"""values_v0_99.py -- reads the files that the locked scorer of v0.99 wrote and turns them into the numbers and the ending of the texts. Nothing is scored here.
Written on December 25, 2026, before the lock and before any model was asked anything.
Files: v99_verdicts.json, events_v0_99.json (dates and cost; from --events of fill_v0_99.py)."""
import csv
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STUDY = ROOT / "osf/v99"
sys.dont_write_bytecode = True
sys.path.insert(0, str(STUDY / "scripts"))
import config_v0_99 as K  # noqa: E402
import score_v0_99 as S  # noqa: E402

REG = (STUDY / "prereg/PRE_REGISTRATION_v0_99.md").read_text(encoding="utf-8")
AI = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gpt-6.3-astra": "GPT-6.3 Astra", "gemini-4-carbon": "Gemini 4 Carbon"}
STOPS = ("few",)
KIND = {"KIND": "kind", "WRITER": "writer", "CAN'T TELL": "cant"}
NUMBER = {5: "five", 6: "six", 7: "seven", 8: "eight"}


def dec(x, n=0):
    q = Decimal(repr(round(x, 9))).quantize(Decimal(1).scaleb(-n), ROUND_HALF_UP)
    return str(q if q else abs(q)).replace("-", "\u2212")


def safe(x, bars=(), n=0, scale=1):
    """Rounded, with more decimals when the rounded figure would sit on a bar that the figure itself isn't on."""
    for k in range(n, n + 4):
        t = dec(scale * x, k)
        if not any(float(t.replace("\u2212", "-")) == round(scale * b, 9) and abs(x - b) > 1e-9 for b in bars):
            break
    return t


def rho(x):
    return safe(x, (K.ORDER, K.ORDER_LOW), 2)


def pts(x):
    return safe(x, (K.MOVE,), 0, 100)


def gap(x):
    return safe(x, (0,), 2)


def pct(x):
    return dec(100 * x)


def mixed():
    """The registration's made-up cases with categories that don't behave alike and models that share their habits."""
    return json.loads((STUDY / "design/mixed_categories_v0_99.json").read_text(encoding="utf-8"))["rows"]


def words(v, last="and"):
    v = list(v)
    return v[0] if len(v) == 1 else ", ".join(v[:-1]) + f" {last} " + v[-1]


def advice(ending):
    """The registered sentences for a brand manager and on what we do, word for word."""
    a = re.search(rf"\*What a brand manager can do with it\.\*\*.*?\*{ending}:\* (.+?)(?= \*[A-Z]|\n| \*\*)", REG, re.S)[1]
    w = re.search(r"\*\*What we do with it\.\*\* (.+)", REG)[1].strip()
    w = {m[1]: m[0].replace("*", '"') for m in re.finditer(r"\*(No|Yes)\* .+?\.(?= \*|$)", w)}
    a = a.strip()
    return [a[0].upper() + a[1:]] + ([w[ending]] if ending in w else [])


class Result:
    """key: yes | no | cant | few. shade: order | move | both (no). side: kind | writer | cant. near: one of v0.80's sets | none | moved."""

    def __init__(self, data):
        d = Path(data)
        read = lambda n: json.loads((d / n).read_text(encoding="utf-8")) if (d / n).exists() else None      # noqa: E731
        self.madeup = (d / "MADE_UP").exists()
        self.v, self.ev = read("v99_verdicts.json"), read("events_v0_99.json")
        if self.v is None:
            raise SystemExit("no v99_verdicts.json: not scored yet")
        size = read("made_up_size.json") if self.madeup else None      # a made-up study with six categories; the real size is in prereg/size_v0_99.json
        v, a = self.v, {}
        self.val, self.asked, self.cats, self.shade, self.side, self.near, self.odd = a, size or list(K.CATEGORIES), v["categories"], "", "", "", []
        for k in ("collected_on", "cost", "hours"):
            a[k] = (self.ev or {}).get(k, "[to be filled]")
        n = len(self.asked)
        low = lambda c: K.NAMES[c].lower()      # noqa: E731
        rows = list(csv.DictReader((K.PREREG / "searches_v0_99.csv").open(encoding="utf-8")))
        found = [r for r in csv.DictReader((K.PREREG / "searches_read_v0_99.csv").open(encoding="utf-8")) if r["category"] in self.asked]
        kinds = [r["kind"] for r in rows if r["category"] in self.asked and int(r["place"]) <= K.N_PEOPLE]
        assert len(kinds) == n * K.N_PEOPLE and len(found) > 1000
        a.update(models=words(AI[m] for m in K.MODELS), n_asked=NUMBER[n], n_asked_num=str(n), asked_names=words(low(c) for c in self.asked), n_people=f"{n * K.N_PEOPLE}", n_found=f"{len(found):,}", n_usable=str(sum(r["decision"] == "usable" for r in found)),
                 n_searches=str(sum(r["category"] in self.asked for r in rows)), n_questions=str(n * (K.N_PEOPLE + K.N_TWINS + 3 * K.N_EACH + K.N_BARE)),
                 n_need=str(n - K.MISSING_CATEGORIES[n]), n_used=str(len(self.cats)))
        self.kinds = {k: kinds.count(k) for k in sorted(set(kinds), key=lambda k: (-kinds.count(k), k))}
        a["n_calls"] = f"{int(a['n_questions']) * len(K.MODELS):,}"
        self.lost = [c for c in self.asked if c not in self.cats]
        w = {r["made_up_ai"]: r["yes"] for r in json.loads((STUDY / "design/made_up_ais_v0_99.json").read_text(encoding="utf-8"))["rows" if n == 8 else "rows_with_six_categories"]}
        a.update(yes_at_3=f"{w['a small gap (0.03), mostly by kind']:g}", yes_at_5=f"{max(w['a gap of 0.05, mostly by kind'], w['a gap of 0.05, by writer only']):g}")
        a["mixed_yes"] = f"{next(r['yes'] for r in mixed() if r['made_up_ai'].startswith('six categories alike, two with a gap')):g}"      # worked out with eight categories
        a["range_held"] = re.search(r"held for \d+ of \d+ brands \((\d+)%\) in eight other categories", REG)[1]
        a["lost_names"] = words(low(c) for c in self.lost) if self.lost else ""
        if v["fault"]:
            self.key, self.after = "few", None
            return
        a["used_names"] = words(low(c) for c in self.cats)
        self.key = {"YES": "yes", "NO": "no", "CAN'T TELL": "cant"}[v["label"]]
        self.shade, self.side = v["why"] if self.key == "no" else "", KIND[v["kind_or_writer"]]
        c, b = v["closest"], v["beside"]
        self.near = "moved" if not c["compared"] else "none" if c["label"] == "CAN'T TELL" else c["label"]
        for k, x, f in (("order", v["order"], rho), ("move", v["move"], pts), ("kw", v["kind_less_writer"], gap), ("gk", v["gap_by_kind"], gap), ("gw", v["gap_by_writer"], gap), ("lead", c["lead"], gap)):
            a.update({k: f(x[0]), k + "_lo": f(x[1]), k + "_hi": f(x[2])})
        m = b["margin_of_v0_75"]
        self.margin_says = m["held"] - m["held_when_shuffled"] > .10
        a.update(chance_order=dec(b["chance_alone"]["order"], 2), chance_move=pct(b["chance_alone"]["move"]), held=pct(m["held"]), held_shuffled=pct(m["held_when_shuffled"]), day=safe(c["move_between_the_days"], (K.SAME_DAY,), 0, 100),
                 near_gaps=words(f"{gap(c['gaps'][s])} for {n_}" for s, n_ in (("grid", "the grid"), ("claude", "Claude's"), ("openai", "OpenAI's"), ("google", "Google's"))),
                 outside_people=pct(b["names_outside_v0_80_s_24"]["people"]), outside_ours=pct(b["names_outside_v0_80_s_24"]["ours"]), twin_same=pct(b["same_names_search_and_sentence"]), n_brands=str(len(v["brands"])))
        two = lambda x: f"{dec(x['order'][0], 2)} ({rho(x['order'][1])} to {rho(x['order'][2])})", lambda x: f"{pts(x['move'][0])} ({pts(x['move'][1])} to {pts(x['move'][2])})", lambda x: {"YES": "Yes", "NO": "No", "CAN'T TELL": "Undetermined"}[x["label"]]      # noqa: E731
        self.others = [("As registered", v)] + [(f"Without {AI[k]}", x) for k, x in b["without_a_model"].items()] + [("Without the three brands most named in v0.80", b["without_the_three_most_named"]), ("With v0.80's 24 brands a category alone", b["with_v0_80_s_24_alone"])]
        self.other_rows = "\n".join(f"| {n_} | " + " | ".join(f(x) for f in two) + " |" for n_, x in self.others)
        what = [f"without {AI[k]}" for k in b["without_a_model"]] + ["without the three most named brands", "without the brands that only the Amazon searches brought in"]
        self.odd = [w for w, (_, x) in zip(what, self.others[1:]) if x["label"] != v["label"]]
        a["odd"] = words(self.odd, "or") if self.odd else ""
        a.update(n_listed=str(len(v["brands"])), n_added=str(sum(b["brands_added"].values())), added_share=pct(sum(b["brands_added"].values()) / len(v["brands"])))
        after = read("chance_after_the_score.json")      # worked out after the score (recount_v0_99.py), only for the real answers
        self.after = after
        if after:
            assert after["order at or under ours"] == 0 and after["move at or over ours"] == 0 and not after["labels"].get("YES") and b["chance_alone"]["order"] < K.ORDER
            a["deals"] = f"{after['deals']:,}"
        a["bare"] = "" if b["same_names_with_and_without_our_question"] is None else pct(b["same_names_with_and_without_our_question"])
        m = b["move_by_kind_and_by_repeat"]
        a.update(kind_move=pct(m["twins_against_ours"]), repeat_move=pct(m["ours_asked_again"]))
        one = b["one_category"]
        self.rows = sorted(([c_, one[c_]] for c_ in self.cats), key=lambda r: (-r[1]["order"], r[0]))
        a.update(top_cat=low(self.rows[0][0]), top_order=dec(self.rows[0][1]["order"], 2), low_cat=low(self.rows[-1][0]), low_order=dec(self.rows[-1][1]["order"], 2))
        mv = sorted(self.cats, key=lambda c_: (-one[c_]["move"], c_))
        a.update(far_cat=low(mv[0]), far_move=pts(one[mv[0]]["move"]), near_cat=low(mv[-1]), near_move=pts(one[mv[-1]]["move"]))
        # the label again, from the registered rule
        o, t = v["order"], v["move"]
        want = "yes" if round(o[0], 9) >= K.ORDER and o[1] > K.ORDER_LOW and round(t[0], 9) <= K.MOVE else "no" if o[2] < K.ORDER or t[1] > K.MOVE else "cant"
        assert want == self.key, (want, self.key)

    def registered(self):
        """The sentence that the registration prints for this ending, as the locked scorer holds it."""
        return S.sentence(self.v)

    def beside(self):
        return S.KIND[self.v["kind_or_writer"]], S.near_text(self.v["closest"])

    def fill(self, t):
        for k, x in self.val.items():
            t = t.replace("{{" + k + "}}", x)
        assert "{{" not in t, t[t.index("{{"):][:60]
        return re.sub(r"(?<![\d.])1 points\b", "1 point", t)


def events(data):
    """Dates, hours and cost of the calls, from the raw lines. No answer is read or printed."""
    from datetime import datetime
    import budget_v0_99 as BG
    d = Path(data)
    p = d / "v99_raw.jsonl"
    q = [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines()] if p.exists() else []
    t = lambda k, f: f(datetime.fromisoformat(x[k]) for x in q if x.get(k))      # noqa: E731
    day = lambda x: f"{x:%B} {x.day}, {x.year}"      # noqa: E731
    out = {"cost": f"{sum(BG.record_cost(x) for x in q):.2f}", "sources": "v99_raw.jsonl: started_utc, finished_utc and the tokens"}
    if q:
        a, b = t("started_utc", min), t("finished_utc", max)
        out.update(collected_on=day(a) if a.date() == b.date() else f"{day(a)} to {day(b)}", hours=f"{(b - a).total_seconds() / 3600:.1f}")
    (d / "events_v0_99.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    return out

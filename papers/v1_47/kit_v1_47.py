"""Shared tools of the v1.47 texts: rounding, the registration's own words, filling a template. Written on December 25, 2026, before any answer of the study's test
existed. Nothing here opens an answer."""
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODELS = {"claude-fable-5-2": "Claude Fable 5.2", "gpt-6-astra": "GPT-6 Astra", "gemini-4-carbon": "Gemini 4 Carbon"}
CATEGORIES = {"skincare": "Skincare", "makeup": "Makeup", "shampoo": "Shampoo", "toothpaste": "Toothpaste", "mattresses": "Mattresses", "cookware": "Cookware", "luggage": "Luggage", "running": "Running shoes",
              "jeans": "Jeans", "jackets": "Outdoor jackets", "coffee": "Packaged coffee", "dogfood": "Dog food", "hotels": "Hotel chains", "airlines": "Airlines", "insurance": "Car insurance", "chocolate": "Chocolate"}
cap = lambda s: s[0].upper() + s[1:]      # noqa: E731


def stop(why):
    raise SystemExit("REFUSED: " + why)


def safe(x, n=0, bars=()):
    """Rounded half up, with more decimals where rounding would hide which side of a bar the value is on."""
    x = round(float(x), 9)
    for k in range(n, n + 6):
        s = str(Decimal(repr(x)).quantize(Decimal(1).scaleb(-k), ROUND_HALF_UP))
        if all((float(s) > b) == (x > b) and (float(s) < b) == (x < b) for b in bars):
            break
    return (s.lstrip("-") if float(s) == 0 else s).replace("-", "\u2212")


pts = lambda x, bars=(), n=0: safe(100 * x, n, bars)      # noqa: E731


def words(xs):
    xs = list(xs)
    return "" if not xs else xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def day(iso):
    """2026-12-26T06:05:02+00:00 -> 26 December 2026"""
    y, m, d = iso[:10].split("-")
    return f"{int(d)} {'January February March April May June July August September October November December'.split()[int(m) - 1]} {y}"


def section(text, no):
    a = re.search(rf"^## {no}\. .*$", text, re.M)
    b = re.search(rf"^## {no + 1}\. ", text[a.end():], re.M)
    return text[a.end():a.end() + b.start()] if b else text[a.end():]


def rows(text):
    """Every row of the tables in a text, without the rules under the headings."""
    out = [[c.strip() for c in x.strip().strip("|").split("|")] for x in text.splitlines() if x.startswith("|")]
    return [r for r in out if not re.fullmatch(r"[-: ]+", "".join(r))]


def bold(text, label):
    """The paragraph that opens with a bold label, without the label."""
    return re.search(rf"\*\*{re.escape(label)}\*\* (.+?)(?=\n\n|$| \*\*[A-Z])", text, re.S).group(1).strip()


def locked_on(text):
    m = re.search(r"locked on (\d{4}-\d\d-\d\d) \(UTC\)", text)
    return day(m.group(1)) + " (UTC)" if m else "[to be filled: day of the lock]"


class Base:
    val, prov = {}, {}

    def set(self, k, value, printed, source):
        self.val[k] = str(printed)
        self.prov[k] = {"value": value, "printed": str(printed), "source": source}


def fill(text, res):
    used = set()

    def one(m):
        used.add(m.group(1))
        return res.val[m.group(1)]
    out = re.sub(r"\{\{(\w+)\}\}", one, text)
    out = re.sub(r"(?<!to )(?<![\d.,])(\u22121|1) points\b", r"\1 point", out)
    if "{{" in out:
        stop("a number is open: " + out[out.index("{{"):][:60])
    return out, used


def expand(text, blocks):
    """{{>name}} is a block of the texts. An empty block takes its paragraph with it."""
    for _ in range(2):
        text = re.sub(r"\{\{>(\w+)\}\}", lambda m: blocks[m.group(1)], text)
    text = re.sub(r"(?<=\S) {2,}(?=\S)", " ", text)
    return re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+\n", "\n", text))


curly = lambda s: re.sub(r'"([^"]*)"', "\u201c\\1\u201d", s).replace("'", "\u2019")      # noqa: E731
esc = lambda s: s.replace("{", "{{").replace("}", "}}")      # noqa: E731
EMPLOYER = "Samsung"

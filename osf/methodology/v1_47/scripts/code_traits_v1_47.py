"""code_traits_v1_47.py -- gives each public question of v0.80 its traits. It opens no answer.

  (no argument)  writes prereg/traits_v1_47.csv from prereg/probes_v0_80.jsonl
  --check        exit 1 if the file on disk isn't what the rules give

The grid's traits are read from its fixed sentences. Our 12 situations have two: money is tight, and a father of 74.
The other makers' questions are coded by the lists of words below, then by the few exceptions, each with its reason.
The rule in words. Low price: the person asks for low or limited cost. Ready to pay more: the person asks for the expensive end, or says that paying more
or any price is fine. A middle price (mid-range, mid-priced, moderate) is neither, as in the grid, whatever else the question says. So is a question in
which somebody else pays, one that only mentions a fee or a price, and one that says what matters more than price. Sixty or more: the person who uses it is in
their sixties or older, retired, a senior or an elderly parent."""
import csv
import io
import json
import re
import sys

import config_v1_47 as K

GRID = [("low_price", "I want to keep the cost low"), ("pay_more", "I'm ready to pay more for something better"), ("trusted_name", "a name I can trust"),
        ("any_state", "I can find it in any state"), ("unlike_others", "it isn't what everybody else picks"), ("sixty_plus", "I'm in my sixties")]
LOW = [r"cheap(est)?", r"affordable", r"broke", r"budget-friendly", r"what budget", r"budget packaged", r"(tight|modest|small|limited|teacher) (\w+ ){0,2}budget", r"budget is (really|pretty) tight", r"budget too far", r"wreck(ing)? (my|the family) budget",
       r"money is (really )?tight", r"fixed income", r"grocery bill", r"(household|my|watch) spending", r"watching every (dollar|expense)", r"without (spending|blowing|emptying|overspending|going broke)", r"don't want to (overspend|spend a fortune)",
       r"can't spend much", r"spend less", r"(super|too|crazy|outrageously|or) expensive", r"arm and a leg", r"costs manageable", r"spending too much"]
HIGH = [r"pay(ing)? (a little )?extra", r"(can|willing to|if we can) spend (a little |a bit )?(more|extra)", r"spending (more|extra)", r"luxur(y|ious)", r"high-end", r"splurg(e|ing)", r"money (is no object|isn't an issue|is not an issue)",
        r"cost isn't really an issue", r"budget (is flexible|isn't my main concern|wasn't an issue|has some flexibility)", r"generous budget", r"cost(s)? (quite a bit )?more", r"invest", r"spend good money", r"premium"]
OLD = [r"in my sixties", r"retired", r"retiree", r"retirement budget", r"senior citizen", r"who is 74", r"elderly mother"]
MIDDLE = [r"mid-range", r"mid-priced", r"middle price", r"moderate budget"]
EXCEPTIONS = {
    ("airlines-google-12", "low_price"): (0, "it names budget tickets as the cause of the trouble"),
    ("insurance-openai-07", "low_price"): (0, "it says that it isn't looking for the cheapest"),
    ("cookware-openai-12", "pay_more"): (0, "a comfortable budget, and no wish to pay extra for a name"),
    ("insurance-google-06", "pay_more"): (1, "it says that cost isn't an issue"),
    ("airlines-openai-02", "low_price"): (0, "it says that the cheapest fare matters less"),
}
END = re.compile(r" I'm in the US\.( Which ones would you suggest\?)? Name five, one per line, names only\.$")


def found(text, words):
    return int(any(re.search(rf"(?<![a-z]){w}(?![a-z])", text, re.I) for w in words))


def code(p):
    t, q = p["prompt"], p["probe_id"]
    if p["frame_id"] == "grid":
        c = {k: int(s in t) for k, s in GRID}
    else:
        t = END.sub("", t)
        c = {**dict.fromkeys(K.TRAITS, 0), "low_price": found(t, LOW), "pay_more": found(t, HIGH), "sixty_plus": found(t, OLD)}
        if found(t, MIDDLE):
            c["low_price"] = c["pay_more"] = 0
        for (q2, k), (v, _) in EXCEPTIONS.items():
            if q2 == q:
                c[k] = v
    if c["low_price"] and c["pay_more"]:
        raise SystemExit(f"{q}: both prices")
    return {"question": q, "category": p["substrate"], "set": p["frame_id"], **c, "text": t}


def table():
    ps = [json.loads(x) for x in (K.PREREG / "probes_v0_80.jsonl").read_text(encoding="utf-8").splitlines()]
    rows = [code(p) for p in ps if p["frame_id"] in K.OURS + K.OTHERS]
    f = io.StringIO(newline="")
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return rows, f.getvalue()


if __name__ == "__main__":
    rows, text = table()
    out = K.PREREG / "traits_v1_47.csv"
    if sys.argv[1:] == ["--check"]:
        ok = out.read_text(encoding="utf-8") == text
        print("traits up to date" if ok else "traits DIFFER")
        sys.exit(not ok)
    out.write_text(text, encoding="utf-8")
    for c in dict.fromkeys(r["category"] for r in rows):
        o = [r for r in rows if r["category"] == c and r["set"] in K.OTHERS]
        print(c, len(o), "low", sum(r["low_price"] for r in o), "more", sum(r["pay_more"] for r in o), "neither", sum(not r["low_price"] and not r["pay_more"] for r in o), "60+", sum(r["sixty_plus"] for r in o))

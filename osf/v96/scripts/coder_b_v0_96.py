"""coder_b_v0_96.py -- the second coding: a program written from CODING_RULE_v0_96.md alone.

First run: coding_b_first_run_v0_96.csv. Its comparison with the hand coding showed two faults of the program (a number
shared by several tests was read as each of them; parts headed "Predictions" were only read where a sentence repeats the
word). Both were mended once, and this is the second run. So the second run isn't blind to the first comparison.
It reads the public list of tests and the locked registrations (git blobs) and never opens coding_a. No model is used.
Writes prereg/coding_b_v0_96.csv.
"""
import csv, re, subprocess
from collections import defaultdict
from pathlib import Path
S = Path(__file__).resolve().parents[1]
LAB = [("CAN'T TELL", r"UNDETERMINED|UNINFORMATIVE|INCONCLUSIVE|CAN'T TELL"), ("NO", r"NOT SUPPORTED|NOT MET|FALSIFIED|NARROWED|falsified|fails?\b"),
       ("BETWEEN", r"MARGINAL|PARTIAL|between the bars|marginal"), ("YES", r"CONFIRMED|CONFIRM\b|\bconfirmed|\bconfirms|SUPPORTED|EMERGED|\bPASS\b")]
PRED = re.compile(r"\blean\b|predict|expect(?!ed-)|most likely|\bprobabl[ey]|is (a )?likely|likely result|modal outcome|designed outcome", re.I)

def git(b):
    return subprocess.run(["git", "cat-file", "blob", b], cwd=S, capture_output=True, check=True).stdout.decode("utf-8", "replace")

def in_scope(w):
    return not re.search(r"NOT.?RUN|INACTIVE|NOT TESTED|not.?testable|DESCRIPTIVE|Descriptive|EXPLORATORY|FORWARD|SATURATION|^NULL|TYPOLOGY|UNSTRUCTURED|^FULL|-sensitive|-robust", w)

def outcome(w):
    x = w.upper()
    if re.search(r"UNDETERMINED|UNINFORMATIVE|INCONCLUSIVE", x): return "CAN'T TELL"
    if re.search(r"FALSIFIED|NOT SUPPORTED|NOT MET|NARROWED", x): return "NO"
    if re.search(r"MARGINAL|PARTIAL|BETWEEN", x): return "BETWEEN"
    if re.search(r"CONFIRM|SUPPORTED|GENERALIZED|EMERGED|PASS|\bMET\b", x): return "YES"
    return "?"

def labels(s):
    """Labels in their order; text that is only a possibility is cut away first."""
    s = re.split(r"\brisk\b|plausible given|, but |; if |which would| if ", s)[0]
    hit = [(m.start(), l) for l, p in LAB for m in re.finditer(p, s)]
    out = []
    for i, l in sorted(hit):
        if l == "YES" and re.search(r"NOT $", s[max(0, i - 4):i]): continue
        if l not in out: out.append(l)
    return out[:2]

regs = defaultdict(str)
for r in csv.DictReader(open(S / "inputs/registrations_v0_96.csv")):
    regs[r["study"]] += "\n" + git(r["blob"])
corr = {(r["study"], r["test"]): r["corrected"] for r in csv.DictReader(open(S / "inputs/corrections_v0_96.csv"))}

def norm(x): return re.sub(r"[^a-z0-9]", "", x.lower())

def ids(study, test, text):
    """Every handle of the test in its registration: H_Full_Name, and the short number that stands in the same handle."""
    want = norm(re.sub(r"^(v\d\.\d+) ", "", test)); full, short = set(), set()
    for h in set(re.findall(r"\b(H\d{0,2}[a-z]?_[A-Za-z0-9_]+|HB\d+[a-z]?(?:_[A-Za-z0-9_]+)?|H\d{1,2})\b", text)):
        tail = norm(re.sub(r"^H\d{0,2}[a-z]?_", "", h))
        if tail == want or norm(h) == want or norm(h) == "h" + want:
            full.add(h)
            m = re.match(r"(H[B]?\d+[a-z]?)_", h)
            if m: short.add(m.group(1))
        m = re.match(r"(HB\d+[a-z]?)_", h)
        if m and norm(m.group(1)) == want: full |= {h, m.group(1)}
    if re.match(r"H\d+ ", test):  # "H33 W1" on the public list is H33_W1 in the text
        full.add(re.sub(r"^(v\d\.\d+) ", "", test).replace(" ", "_"))
    # a number that several tests share (H33_Retest, H33_W1) names none of them
    alone = {n for n in short if len({h.split("_", 1)[1] for h in re.findall(r"\b%s_[A-Za-z0-9_]+" % re.escape(n), text)} - {""}) == 1}
    return full | alone

def expected(study, test, text):
    hs = ids(study, test, text); got = []
    if not hs: return "NONE", ""
    # a) a structured entry: "H_X": {... "prediction": "LABEL"
    for h in hs:
        for m in re.finditer(r'"%s"\s*:\s*\{' % re.escape(h), text):
            part = text[m.end():m.end() + 1800]; nx = re.search(r'\n\s{0,8}"H_', part); part = part[:nx.start()] if nx else part
            p = re.search(r'"predict(?:ion|ed)"\s*:\s*"([^"]+)"', part)
            if p and labels(p.group(1)): return " or ".join(labels(p.group(1))), p.group(1)[:200]
        p = re.search(r'"%s"\s*:\s*"([A-Z][^"]*expected[^"]*)"' % re.escape(h), text)
        if p and labels(p.group(1)): return " or ".join(labels(p.group(1))), p.group(1)
    # b) sentences
    sents = [re.sub(r"\s+", " ", s) for s in re.split(r"(?<=[.;:])\s+(?=[A-Z`*H\"(])|\n\s*\n|\n(?=[-|*H#])", text)]
    # every sentence of a part headed "Predictions" speaks of predictions
    parts = re.findall(r"(?:^#+[^\n]*Predictions[^\n]*\n|^PREDICTIONS = |^\*\*Expectation[^\n]{0,60}\*\*)(.*?)(?=^#|^}|^\"\"\"\n|\n\n\*\*|\Z)", text, re.S | re.M)
    inside = " ".join(re.sub(r"\s+", " ", x) for x in parts)
    direction = ""
    for s in sents:
        there = s[:80] in inside
        if not (there or PRED.search(s)) or len(s) > 2500: continue
        for h in sorted(hs, key=len, reverse=True):
            for m in re.finditer(r"(?<![A-Za-z0-9_])%s(?![A-Za-z0-9])" % re.escape(h), s):
                rest = s[m.end():]; nx = re.search(r"\bH[B]?\d*[a-z]?(_[A-Z]|\d\b)", rest); rest = rest[:nx.start()] if nx else rest
                q = PRED.search(rest) or PRED.search(s[:m.start()][-60:])
                if not (q or there): continue
                l = labels(rest)
                if l: got.append((" or ".join(l), s[:200]))
                elif re.search(r"positive|negative|> 0|higher|lower", rest): direction = s[:200]
    if got: return got[0]
    return ("DIRECTION", direction) if direction else ("NONE", "")

def known(text):
    if re.search(r"expected\)|deterministic|no acquisition.{0,40}synthesis", text[:9000]): return "KNOWN"
    if re.search(r"re-?analysis|no (new )?(collection|acquisition)|NO ACQUISITION|frozen (inputs|data|per-model)|REUSE", text[:5000]): return "OLD DATA"
    return "NEW"

def kind(test):
    t = norm(test)
    if re.search(r"matching|bench$|^spread|falserecog|computable|defined$", t): return "SIZE"
    if re.search(r"presence|consisten|sep|retest|reliab|stab|valid|cv|agree|panel|replic|overlap|gen|carry|model|cpc|phi|rank|coverage|transfer|typical|six|search|independent|disc", t) and not re.search(r"phantom|identity|^il|provider|regime|muse", t): return "INSTRUMENT"
    return "THEORY"

rows = []
for r in csv.DictReader(open(S / "inputs/tests_v0_96.csv")):
    st = r["study"]
    if st.startswith("v1.14"): st = "v1.14" if r["test"].startswith("v1.14") else "v1.16"
    text = regs[st]
    if re.search(r"v1\.11's predictions .{0,20}stand", text): text += regs["v1.11"]
    ex, q = expected(st, r["test"], text); inn = in_scope(r["published"])
    w = corr.get((r["study"], r["test"]), r["published"])
    rows.append([r["id"], r["study"], r["test"], "in" if inn else "out", outcome(w) if inn else "", ex, known(text), kind(r["test"]), re.sub(r"\s+", " ", q)])
with open(S / "prereg/coding_b_v0_96.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow("id study test scope outcome expected known kind passage".split()); w.writerows(rows)
print(len(rows), "tests coded by the program")

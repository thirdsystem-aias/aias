#!/usr/bin/env python3
"""Sentiment Paper B (human labels, v1.11): lock helper. r1, 2026-11-11; r2, 2026-11-21 (pre-registration
amendment r2: three-page guide PDF, Part 2, live sign-up form), AIAS runner (branch v1.11-paperB).
r2 as locked, 2026-12-02 (prereg/AMENDMENT_r2_v1_11_paperB.md): the pre-registration file is r1 byte for byte
(--sync never writes it); student guide v4 and the Prolific guide; N = 18 (packet_design_N18_b.json); Prolific
consent text and the Prolific variant of Code.gs; --check adapted to all of these.

No network, no model call. Needs pdftotext (poppler) for the r2 guide PDF. Commands (paths relative to the repo):
  --guide-md        write guide/STUDENT_GUIDE_v1_11_paperB_r2.md from the locked guide PDF (pdftotext, per page);
                    the r1 file guide/STUDENT_GUIDE_v1_11_paperB.md (two HTML pages) is kept as the r1 record
  --diff-guide      compare guide page 2 (PDF) with judge_prompt_v1_11.md rules 1-7 and the valence scale
                    (writes guide/guide_vs_judge_v1_11_paperB_r2.json; exit 1 on any difference)
  --sync            write the r2 consent texts (statement/statement_r2_guide.md, statement_r2_prolific_guide.md)
                    into forms/Code.gs (STATEMENT, PROLIFIC_STATEMENT) and the live sign-up form record
                    (forms/signup_form_live_r2.json) into Code.gs (SIGNUP); the pre-registration is not written
  --check           every readiness check (below); exit 1 if any fails
  --lock-manifest   write prereg/LOCK_MANIFEST_v1_11_paperB_r2.sha256 (refuses if --check fails)
  --verify-lock     every file in the manifest has its recorded SHA-256
  --write-anchor --osf-note "..."   anchor/git_anchor_v1_11_paperB_r2.json (after tag and push)
"""
import argparse, ast, csv, datetime, hashlib, html, json, os, re, shutil, subprocess, sys, tempfile
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
PB = os.path.normpath(os.path.join(HERE, os.pardir))                       # .../v1_11/paperB
REPO = os.path.normpath(os.path.join(PB, os.pardir, os.pardir, os.pardir, os.pardir))
REL = lambda p: os.path.relpath(p, REPO)
TAG = "v1.11-paperB-prereg-r2"          # proposed; r1 = v1.11-paperB-prereg-r1 (commit cbfeeb4), not moved
R1_TAG = "v1.11-paperB-prereg-r1"
BRANCH = "v1.11-paperB"
# r2 as locked (2026-12-02, prereg/AMENDMENT_r2_v1_11_paperB.md): the pre-registration file stays r1
# (byte-identical to tag v1.11-paperB-prereg-r1); the amendment carries every r2 change.
AMENDMENT_STATUS = "**Status: r2, locked (Wed 2026-12-02).**"
N_LABELLERS = 18                         # 7 students (R01-R07) + 11 Prolific raters (R08-R18)
PACKET_DESIGN_SHA256 = "8fed001e759f3afe4b9ddbf5ac6fced7e267296dd96f878611bae45dd22fb27c"
# Student guide v4 (three pages; page 1 dates updated 2026-12-01): the locked student guide
GUIDE_R2_DRIVE_ID = "15In6pw41jxpsro1rfRse3BOIy-ar8KmN"
GUIDE_R2_BYTES = 278163
GUIDE_R2_SHA256 = "16a7b6965370bbcff7674a37b9ff98ba0de0d4a1486733ab483f421d14a7d058"
GUIDE_R2_READ = "2026-12-02 (Drive file downloaded by the coordinator; size and SHA-256 verified on the Mac)"
# Student guide v3 (2026-11-17; the guide the sign-up text pointed to on 2026-11-21): kept as a record
GUIDE_V3_BYTES = 200234
GUIDE_V3_SHA256 = "709d57ba9357f061328b1f250ec4eb8a5dfaffa69e410290bb9c03693d4eb23d"
# Guide for Prolific raters (three pages)
GUIDE_PROLIFIC_DRIVE_ID = "1wHBWokvbpFMQMVsYJIRH4AGBAK6YG5tb"
GUIDE_PROLIFIC_BYTES = 221897
GUIDE_PROLIFIC_SHA256 = "1ed88b53d2f790fa737358d28e04161c1c3735c1a6618e882e64778d1dbf1fcf"
# Prolific consent (amendment section E): each element must occur in the study description
PROLIFIC_CONSENT = ["We do not collect your name or email",
                    "replaced by a code before analysis",
                    "AI tools (Claude) help analyze the coded data",
                    "with no Prolific IDs, are published on OSF",
                    "summary results appear in a research paper and on thirdsystem.ai and may appear in Third System talks",
                    "You can stop at any time.",
                    "withdraw your answers until December 28, 2026 by sending us a message on Prolific",
                    "they will be deleted before analysis",
                    "By starting the study, you confirm that you've read this and agree to take part.",
                    GUIDE_PROLIFIC_DRIVE_ID]
# Part 2 secondary test: AI-rated identity load (v0.37, IL-Direct = R_cult_total - R_cat_total) per brand
IL_SOURCE = "osf/methodology/v1_7/data/v1_7_cpc.csv"
IL_SOURCE_SHA256 = "45009bceb164c545f8ba9cc010d8de0548120d087fa7637e6599d9b1d0ffbb8e"
IL_SAMPLE_PAIRS = 48                     # (substrate, brand) pairs of the 518 labelled units with IL-Direct
IL_SAMPLE_NAMES = 47                     # distinct brand names among them (Rare Beauty in v0.20 and v0.21)
GUIDE_URL = "https://claude.ai/artifact/4sCt6DcfA4RD6h4TdvUdZZ"
GUIDE_VERSION = "1794367225-74d8"
GUIDE_READ = "2026-11-11"
STATEMENT_URL = "https://claude.ai/artifact/QHkHLwkqZHAaHs7pTrFTH2"
P = {
    "prereg": os.path.join(PB, "prereg", "PRE_REGISTRATION_v1_11_paperB.md"),
    # r2 manifest (the r1 manifest, LOCK_MANIFEST_v1_11_paperB.sha256, stays as locked at r1)
    "manifest": os.path.join(PB, "prereg", "LOCK_MANIFEST_v1_11_paperB_r2.sha256"),
    "page1": os.path.join(PB, "guide", "source", "Main.dc.html"),
    "page2": os.path.join(PB, "guide", "source", "Rules.dc.html"),
    "guide_md": os.path.join(PB, "guide", "STUDENT_GUIDE_v1_11_paperB.md"),
    "diff": os.path.join(PB, "guide", "guide_vs_judge_v1_11_paperB.json"),
    "statement": os.path.join(PB, "statement", "statement_exercise_doc.md"),
    "code": os.path.join(PB, "forms", "Code.gs"),
    "judge": os.path.join(PB, os.pardir, "prereg", "judge_prompt_v1_11.md"),
    "sample": os.path.join(PB, "human_sample_v1_11_paperB_r1.csv"),
    "make_packets": os.path.join(PB, "packets", "make_packets_v1_11_paperB.py"),
    "coi": os.path.join(PB, "packets", "coi_screen_v1_11_paperB.py"),
    "design": os.path.join(PB, "packets", "packet_design_N18_b.json"),
    "amendment": os.path.join(PB, "prereg", "AMENDMENT_r2_v1_11_paperB.md"),
    "r1_manifest": os.path.join(PB, "prereg", "LOCK_MANIFEST_v1_11_paperB.sha256"),
    "pdf_v3": os.path.join(PB, "guide", "source", "STUDENT_GUIDE_v1_11_paperB_r2.pdf"),
    "pdf_prolific": os.path.join(PB, "guide", "source", "PROLIFIC_GUIDE_v1_11_paperB_r2.pdf"),
    "statement_r2_prolific": os.path.join(PB, "statement", "statement_r2_prolific_guide.md"),
    "prolific_text": os.path.join(PB, "prolific", "prolific_study_text_r2.md"),
    # r2 anchor (the r1 anchor, git_anchor_v1_11_paperB.json, is kept as written at the r1 lock)
    "anchor": os.path.join(PB, os.pardir, "anchor", "git_anchor_v1_11_paperB_r2.json"),
    # r2
    "pdf": os.path.join(PB, "guide", "source", "STUDENT_GUIDE_v4_v1_11_paperB_r2.pdf"),
    "guide_md_r2": os.path.join(PB, "guide", "STUDENT_GUIDE_v1_11_paperB_r2.md"),
    "diff_r2": os.path.join(PB, "guide", "guide_vs_judge_v1_11_paperB_r2.json"),
    "statement_r2": os.path.join(PB, "statement", "statement_r2_guide.md"),
    "statement_r2_source": os.path.join(PB, "statement", "statement_r2_source.json"),
    "signup": os.path.join(PB, "forms", "signup_form_live_r2.json"),
    "il": os.path.join(REPO, IL_SOURCE),
}
LOCKED = [P["amendment"], P["prereg"], P["guide_md"], P["page1"], P["page2"], P["diff"], P["statement"],
          P["pdf"], P["pdf_prolific"], P["pdf_v3"], P["guide_md_r2"], P["diff_r2"], P["statement_r2"],
          P["statement_r2_prolific"], P["statement_r2_source"], P["prolific_text"], P["signup"],
          os.path.join(PB, "statement", "statement_source.json"), P["code"],
          os.path.join(PB, "forms", "mock_test.js"), os.path.join(PB, "forms", "mock_driver.js"),
          os.path.join(PB, "forms", "mock_run.sh"), P["make_packets"], P["coi"], P["design"],
          os.path.abspath(__file__), os.path.join(HERE, "test_paperB_lock_v1_11.py"),
          os.path.join(PB, "LOCK_STEPS.md"),
          # pinned inputs (unchanged by this study)
          P["sample"], P["judge"], os.path.join(PB, os.pardir, "anchor", "DEVIATIONS.md"), P["il"],
          # the r1 lock record, unchanged
          os.path.join(PB, "prereg", "LOCK_MANIFEST_v1_11_paperB.sha256"),
          os.path.join(PB, os.pardir, "anchor", "git_anchor_v1_11_paperB.json")]
AI_USE = ("## Use of AI tools {-}\n\nDuring the preparation of this work the author used AI tools (Anthropic's "
          "Claude) to assist with study design, analysis and writing. The author reviewed and edited all content "
          "and takes full responsibility for it.")
MONTHS = "January February March April May June July August September October November December".split()


def sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


# ------------------------------------------------------------------ guide pages -> text lines
class _Text(HTMLParser):
    BLOCK = {"div", "p", "h1", "h2", "h3", "li"}
    SKIP = {"head", "helmet", "style", "script", "title"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lines, self.cur, self.skip = [], [], 0

    def flush(self):
        t = re.sub(r"\s+", " ", "".join(self.cur)).strip()
        if t:
            self.lines.append(t)
        self.cur = []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        elif tag in self.BLOCK or tag == "br":
            self.flush()

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip -= 1
        elif tag in self.BLOCK:
            self.flush()

    def handle_data(self, data):
        if not self.skip:
            self.cur.append(data)


def page_lines(path):
    t = _Text()
    t.feed(read(path))
    t.flush()
    return t.lines


def guide_markdown():
    out = ["# Student guide, Sentiment Paper B (two pages), as read for the pre-registration", "",
           f"Source: {GUIDE_URL} (Design canvas \"Student guide — Labeling AI answers about brands\"), version "
           f"`{GUIDE_VERSION}`, read {GUIDE_READ} with the Artifact tool's read action (no web fetch). The two "
           "artboards are saved byte for byte in `guide/source/`; this file is generated from them by "
           "`lock/paperB_lock_v1_11.py --guide-md` (text only: one line per block element, HTML entities decoded, "
           "spaces collapsed; layout, colours and bold dropped). The words are the guide's, unchanged.", "",
           "| Page | File | SHA-256 |", "|---|---|---|",
           f"| 1 | `guide/source/Main.dc.html` | `{sha256(P['page1'])}` |",
           f"| 2 | `guide/source/Rules.dc.html` | `{sha256(P['page2'])}` |", ""]
    for n, key in ((1, "page1"), (2, "page2")):
        out += [f"## Page {n}", "", "```text"] + page_lines(P[key]) + ["```", ""]
    return "\n".join(out)


# ------------------------------------------------------------------ guide page 2 vs judge prompt
def judge_block(judge_md=None):
    txt = read(judge_md or P["judge"])
    tmpl = txt.split("<!-- BEGIN USER_TEMPLATE -->", 1)[1].split("<!-- END USER_TEMPLATE -->", 1)[0]
    lines = [l for l in tmpl.splitlines()]
    i = lines.index("Rules:")
    j = max(k for k, l in enumerate(lines) if l.startswith("-2 = "))
    return [l for l in lines[i:j + 1] if l.strip()]


def guide_block(lines=None):
    lines = lines if lines is not None else page_lines(P["page2"])
    i = lines.index("Rules:")
    j = max(k for k, l in enumerate(lines) if l.startswith("-2 = "))
    return lines[i:j + 1]


def diff_guide(g=None, j=None):
    g = guide_block() if g is None else g
    j = judge_block() if j is None else j
    diffs = []
    for k in range(max(len(g), len(j))):
        a = j[k] if k < len(j) else None
        b = g[k] if k < len(g) else None
        if a != b:
            diffs.append({"line": k + 1, "judge_prompt": a, "guide_page_2": b})
    return {"compared": "judge_prompt_v1_11.md USER_TEMPLATE, from 'Rules:' to the '-2 = ' scale line, vs "
                        "guide page 2 (guide/source/Rules.dc.html), the same span; exact string comparison per line",
            "judge_lines": len(j), "guide_lines": len(g), "rules": sum(1 for l in j if re.match(r"\d\. ", l)),
            "scale_lines": sum(1 for l in j if re.match(r"-?\d = ", l)), "identical": not diffs,
            "differences": diffs}


# ------------------------------------------------------------------ forms (Code.gs) vs guide page 1
def js_array(code, name):
    m = re.search(r"const " + name + r" = \[(.*?)\];", code, re.S)
    return [ast.literal_eval(x) for x in re.findall(r"'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"", m.group(1))]


def guide_page1():
    h = read(P["page1"])
    heads = re.findall(r">(\d)</div><div style=\"font-size: 15px; font-weight: 700; color: #37237b\">([^<]+)</div>", h)
    strong = [html.unescape(s) for s in re.findall(r"<strong>([^<]+)</strong>", h)]
    return {"titles": [f"{n}. {html.unescape(t)}" for n, t in heads], "tone": strong[0:6],
            "both": strong[6:8], "source": strong[8:12], "sure": strong[12:14]}


def check_forms(code=None):
    code = code if code is not None else read(P["code"])
    g = guide_page1()
    got = {"titles": js_array(code, "Q_TITLES"), "tone": js_array(code, "TONE"), "both": js_array(code, "BOTH"),
           "source": js_array(code, "SOURCE"), "sure": js_array(code, "SURE")}
    return {k: {"guide": g[k], "forms": got[k], "same": g[k] == got[k]} for k in g}


# ------------------------------------------------------------------ statement
def statement_paragraphs(md=None):
    md = md if md is not None else read(P["statement"])
    return [re.sub(r"\s+", " ", p.replace("**", "")).strip() for p in md.split("\n\n") if p.strip()]


def code_statement(code=None):
    code = code if code is not None else read(P["code"])
    block = code.split("const STATEMENT = [", 1)[1].split("].join('\\n\\n');", 1)[0]
    return [ast.literal_eval(l.strip().rstrip(",")) for l in block.strip().splitlines()]


def js_literal(s):
    if "'" not in s:
        return "'" + s.replace("\\", "\\\\") + "'"
    return json.dumps(s, ensure_ascii=False)


def _date(m, d):
    return f"{m} {int(d)}"


def statement_vs_guide(md=None, page1=None):
    """Facts the statement shares with guide page 1 must agree (answers, time, due date, withdrawal date)."""
    st = " ".join(statement_paragraphs(md))
    g = " ".join(page_lines(P["page1"]) if page1 is None else page1)
    mon = {m[:3]: m for m in MONTHS}
    due = re.search(r"LABELS DUE (\w{3}) (\d+)", g)
    facts = {
        "answers": (re.search(r"about (\d+) short AI answers", st), re.search(r"about (\d+) short AI answers", g)),
        "time": (re.search(r"It takes (about [^,]+),", st), re.search(r"ABOUT (\d+ MINUTES)", g)),
        "due": (re.search(r"by (" + "|".join(MONTHS) + r") (\d+)", st), due),
        "withdraw_until": (re.search(r"withdraw your labels until (" + "|".join(MONTHS) + r") (\d+)", st),
                           re.search(r"withdraw your labels until (" + "|".join(MONTHS) + r") (\d+)", g)),
    }
    out = {}
    for k, (a, b) in facts.items():
        if k == "answers":
            sa, sb = a and a.group(1), b and b.group(1)
        elif k == "time":
            sa, sb = a and a.group(1), b and ("about " + b.group(1).lower())
        elif k == "due":
            sa, sb = a and _date(a.group(1), a.group(2)), b and _date(mon[b.group(1)], b.group(2))
        else:
            sa, sb = a and _date(a.group(1), a.group(2)), b and _date(b.group(1), b.group(2))
        out[k] = {"statement": sa, "guide": sb, "same": sa is not None and sa == sb}
    return out


# ------------------------------------------------------------------ r2: the three-page guide PDF
def pdftotext_bin():
    b = shutil.which("pdftotext") or "/opt/homebrew/bin/pdftotext"
    if not os.path.exists(b):
        sys.exit("pdftotext (poppler) not found: needed to read the r2 guide PDF")
    return b


def pdftotext_version():
    r = subprocess.run([pdftotext_bin(), "-v"], capture_output=True, text=True)
    return (r.stderr or r.stdout).splitlines()[0].strip()


def pdf_page_lines(n, pdf=None):
    """Text of page n of the guide PDF (pdftotext, reading order, UTF-8): non-empty lines, stripped."""
    out = subprocess.run([pdftotext_bin(), "-enc", "UTF-8", "-f", str(n), "-l", str(n), pdf or P["pdf"], "-"],
                         check=True, capture_output=True, text=True).stdout
    return [l.strip() for l in out.splitlines() if l.strip()]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def pdf_page_text(n, pdf=None):
    return norm(" ".join(pdf_page_lines(n, pdf)))


def guide_markdown_r2():
    out = ["# Student guide v4, Sentiment Paper B (three pages), as locked by pre-registration r2", "",
           f"Source: Google Drive file `{GUIDE_R2_DRIVE_ID}` (student guide v4), {GUIDE_R2_BYTES:,} bytes, read "
           f"{GUIDE_R2_READ}. Saved byte for byte as `guide/source/STUDENT_GUIDE_v4_v1_11_paperB_r2.pdf`; this "
           "file is generated from it by "
           f"`lock/paperB_lock_v1_11.py --guide-md` with `{pdftotext_version()}` (text only, in pdftotext's reading "
           "order, one line per extracted line, empty lines dropped; letter-spaced headings come out spaced; layout, "
           "colours and bold dropped). The words are the guide's, unchanged. The PDF is the locked guide. The v3 "
           "PDF of 2026-11-17 (`guide/source/STUDENT_GUIDE_v1_11_paperB_r2.pdf`) is kept as a record; v4 differs "
           "from it only in the page 1 dates. The guide for Prolific raters is "
           "`guide/source/PROLIFIC_GUIDE_v1_11_paperB_r2.pdf` (amendment r2, section E).", "",
           "| Page | File | SHA-256 |", "|---|---|---|",
           f"| 1-3 | `guide/source/STUDENT_GUIDE_v4_v1_11_paperB_r2.pdf` | `{sha256(P['pdf'])}` |", ""]
    for n in (1, 2, 3):
        out += [f"## Page {n}", "", "```text"] + pdf_page_lines(n) + ["```", ""]
    return "\n".join(out)


def guide_block_r2(lines=None):
    """Page 2 (PDF), from 'Rules:' to the end of the '-2 = ' scale line, wrapped lines joined with a space."""
    lines = lines if lines is not None else pdf_page_lines(2)
    i = lines.index("Rules:")
    start = re.compile(r"^(Rules:|Valence scale:|\d\. |-?\d = )")
    out = []
    for l in lines[i:]:
        if l.startswith("All examples are invented"):
            break
        if start.match(l) or not out:
            out.append(l)
        else:
            out[-1] = out[-1] + " " + l
    return out


def diff_guide_r2(g=None, j=None):
    d = diff_guide(guide_block_r2() if g is None else g, j)
    d["compared"] = ("judge_prompt_v1_11.md USER_TEMPLATE, from 'Rules:' to the '-2 = ' scale line, vs guide page 2 "
                     "of guide/source/STUDENT_GUIDE_v4_v1_11_paperB_r2.pdf (pdftotext; lines wrapped by the PDF joined "
                     "with one space before comparing); exact string comparison per line")
    return d


def check_forms_r2(code=None, pdf=None):
    """Code.gs question and option wording occurs on the r2 guide (Part 1: page 1; Part 2: page 3)."""
    code = code if code is not None else read(P["code"])
    p1, p3 = pdf_page_text(1, pdf), pdf_page_text(3, pdf)
    strip = lambda t: re.sub(r"^(\d|[ABC])\. ", "", t)
    res = {}
    for name in ("Q_TITLES", "TONE", "SOURCE", "SURE", "BOTH"):
        vals = [strip(v) for v in js_array(code, name)]
        res[name] = {"missing": [v for v in vals if v not in p1]}
    for name in ("P2_TITLES", "P2_KNOW"):
        vals = [strip(v) for v in js_array(code, name)]
        res[name] = {"missing": [v for v in vals if v not in p3]}
    scale = [v.replace(" · ", " ") for v in js_array(code, "P2_SCALE")]
    res["P2_SCALE"] = {"missing": [v for v in scale if v not in p3]}
    know = "Yes · Only the name · No" in p3 and js_array(code, "P2_KNOW") == ["Yes", "Only the name", "No"]
    res["P2_KNOW"]["order_as_guide"] = know
    return res


def statement_r2_sections(md=None):
    """[(heading, [lines])] of statement/statement_r2_guide.md."""
    md = md if md is not None else read(P["statement_r2"])
    secs = []
    for p in [p.strip() for p in md.split("\n\n") if p.strip()]:
        m = re.fullmatch(r"\*\*(.+)\*\*", p)
        if m:
            secs.append((m.group(1), []))
        else:
            secs[-1][1].append(norm(p))
    return secs


def statement_r2_paragraphs(md=None):
    out = []
    for h, ls in statement_r2_sections(md):
        out += [h] + ls
    return out


def statement_r2_in_guide(md=None, pdf=None):
    secs = statement_r2_sections(md)
    pages = {"How your labels will be used": 1, "Same terms as Part 1": 3}
    return {h: (h in pages and norm(" ".join([h] + ls)) in pdf_page_text(pages[h], pdf)) for h, ls in secs}


def statement_r2_prolific_paragraphs(md=None):
    return statement_r2_paragraphs(md if md is not None else read(P["statement_r2_prolific"]))


def statement_r2_prolific_in_guide(md=None):
    return statement_r2_in_guide(md if md is not None else read(P["statement_r2_prolific"]), P["pdf_prolific"])


def prolific_description(text=None):
    t = text if text is not None else read(P["prolific_text"])
    return t.split("<!-- BEGIN PROLIFIC_DESCRIPTION -->\n", 1)[1].split("\n<!-- END PROLIFIC_DESCRIPTION -->", 1)[0]


def prolific_consent_missing(text=None):
    d = norm(prolific_description(text))
    return [c for c in PROLIFIC_CONSENT if c not in d]


def signup():
    return json.loads(read(P["signup"]))


def signup_vs_guide(desc=None, page1=None):
    """Facts the live sign-up description (as read 2026-11-21) shares with guide v3 page 1 must agree. The
    live text was updated on 2026-11-30 to the v4 dates (amendment r2, section E); that update was not re-read."""
    d = norm(desc if desc is not None else signup()["description"])
    lines = page1 if page1 is not None else pdf_page_lines(1, P["pdf_v3"])
    g = norm(" ".join(lines))
    head = "".join(re.sub(r"(?<=\S) (?=\S)", "", l) for l in lines[:4])      # letter-spaced header line
    mon = {m[:3]: m for m in MONTHS}
    dates = re.findall(r"\b(Nov|Dec|Apr) (\d+)\b", g)
    facts = {
        "answers": (re.search(r"about (\d+) short AI answers", d), re.search(r"about (\d+) short AI answers", g)),
        "minutes": (re.search(r"About (\d+) minutes in all", d), re.search(r"ABOUT(\d+)MINUTES", head)),
        "due": (re.search(r"due (" + "|".join(MONTHS) + r") (\d+)", d), dates[2] if len(dates) == 4 else None),
        "withdraw_until": (re.search(r"withdraw your answers until (" + "|".join(MONTHS) + r") (\d+)", d),
                           re.search(r"withdraw your labels until (" + "|".join(MONTHS) + r") (\d+)", g)),
    }
    out = {}
    for k, (a, b) in facts.items():
        if k in ("answers", "minutes"):
            sa, sb = a and a.group(1), b and b.group(1)
        elif k == "due":
            sa, sb = a and _date(a.group(1), a.group(2)), b and _date(mon[b[0]], b[1])
        else:
            sa, sb = a and _date(a.group(1), a.group(2)), b and _date(b.group(1), b.group(2))
        out[k] = {"signup": sa, "guide": sb, "same": sa is not None and sa == sb}
    return out


def code_signup(code=None):
    code = code if code is not None else read(P["code"])
    return json.loads(code.split("const SIGNUP = ", 1)[1].split(";\n// END SIGNUP", 1)[0])


def il_overlap():
    """(substrate, brand) pairs of the 518 labelled units that have AI-rated identity load (IL-Direct)."""
    csv.field_size_limit(sys.maxsize)
    with open(P["il"], newline="", encoding="utf-8") as fh:
        il = {(r["substrate"], r["brand"]) for r in csv.DictReader(fh)}
    with open(P["sample"], newline="", encoding="utf-8") as fh:
        units = [r for r in csv.DictReader(fh) if r["unit_type"] != "recognition"]
    pairs = set()
    for r in units:
        m = re.search(r"v0\.\d+", r["unit_id"])
        if m and (m.group(0), r["brand_display"]) in il:
            pairs.add((m.group(0), r["brand_display"]))
    by = {}
    for s, b in pairs:
        by[s] = by.get(s, 0) + 1
    return {"pairs": len(pairs), "names": len({b for _, b in pairs}), "by_substrate": dict(sorted(by.items())),
            "il_rows": len(il)}


# ------------------------------------------------------------------ pre-registration blocks
def replace_between(text, begin, end, body):
    a, rest = text.split(begin, 1)
    _, b = rest.split(end, 1)
    return a + begin + "\n" + body + "\n" + end + b


def prereg_statement_body(md=None):
    md = md if md is not None else read(P["statement"])
    return "\n>\n".join("> " + p.strip() for p in md.strip().split("\n\n"))


def prereg_guide_body():
    """r2: the three pages of the PDF guide (guide/STUDENT_GUIDE_v1_11_paperB_r2.md)."""
    g = read(P["guide_md_r2"]).split("## Page 1", 1)[1]
    return "#### Page 1" + g.replace("## Page 2", "#### Page 2").replace("## Page 3", "#### Page 3").rstrip("\n")


def prereg_statement_r2_body(md=None):
    return prereg_statement_body(md if md is not None else read(P["statement_r2"]))


def prereg_signup_body():
    return "\n>\n".join("> " + p.strip() for p in signup()["description"].strip().split("\n\n"))


def code_signup_literal():
    return json.dumps(signup(), ensure_ascii=False, indent=1)


def _set_js_array(code, name, paragraphs):
    lines = ",\n".join("  " + js_literal(p) for p in paragraphs) + ","
    a, rest = code.split(f"const {name} = [\n", 1)
    _, b = rest.split("].join('\\n\\n');", 1)
    return a + f"const {name} = [\n" + lines + "\n].join('\\n\\n');" + b


def sync():
    """r2 as locked: writes Code.gs only (STATEMENT, PROLIFIC_STATEMENT, SIGNUP). The pre-registration file
    stays r1, byte for byte (the amendment carries r2), so it is never written."""
    code = read(P["code"])
    code = _set_js_array(code, "STATEMENT", statement_r2_paragraphs())
    code = _set_js_array(code, "PROLIFIC_STATEMENT", statement_r2_prolific_paragraphs())
    a, rest = code.split("const SIGNUP = ", 1)
    _, b = rest.split(";\n// END SIGNUP", 1)
    code = a + "const SIGNUP = " + code_signup_literal() + ";\n// END SIGNUP" + b
    open(P["code"], "w", encoding="utf-8").write(code)


def code_prolific_statement(code=None):
    code = code if code is not None else read(P["code"])
    block = code.split("const PROLIFIC_STATEMENT = [", 1)[1].split("].join('\\n\\n');", 1)[0]
    return [ast.literal_eval(l.strip().rstrip(",")) for l in block.strip().splitlines()]


def r1_manifest_sha(path):
    for line in open(P["r1_manifest"], encoding="utf-8"):
        h, rel = line.rstrip("\n").split("  ", 1)
        if rel == REL(path):
            return h
    return None


def prereg_equals_r1_tag():
    """Byte comparison with the file at tag v1.11-paperB-prereg-r1 (needs git and the tag)."""
    try:
        r = subprocess.run(["git", "-C", REPO, "show", f"{R1_TAG}:{REL(P['prereg'])}"], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False
    with open(P["prereg"], "rb") as fh:
        return fh.read() == r.stdout


def block(text, name):
    return text.split(f"<!-- BEGIN {name} -->\n", 1)[1].split(f"\n<!-- END {name} -->", 1)[0]


# ------------------------------------------------------------------ packets and the COI screen
def rebuild_packets(n=N_LABELLERS, variant="b"):
    d = tempfile.mkdtemp(prefix="paperB_packets_")
    subprocess.run([sys.executable, P["make_packets"], "--n", str(n), "--variant", variant, "--out", d],
                   check=True, capture_output=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    return d


def check_packets(outdir):
    des = json.loads(read(os.path.join(outdir, "packet_design.json")))
    rec = json.loads(read(P["design"]))
    csv.field_size_limit(sys.maxsize)
    def rows(p):
        with open(p, newline="", encoding="utf-8") as fh:
            return list(csv.DictReader(fh))
    key = rows(os.path.join(outdir, "key_PRIVATE", "item_key.csv"))
    items = rows(os.path.join(outdir, "packets", "packets_all.csv"))
    per = {}
    for r in items:
        per.setdefault(r["student_id"], []).append(r["item_id"])
    loads = sorted(len(v) for v in per.values())
    coders_ok = all(int(k["n_coders"]) == 2 and len(set(k["coders"].split(";"))) == 2 for k in key)
    sys.path.insert(0, os.path.dirname(P["coi"]))
    import coi_screen_v1_11_paperB as coi
    sample = rows(P["sample"])
    labelled = {k["unit_id"] for k in key}
    subj, ment = coi.screen([r for r in sample if r["unit_id"] in labelled])
    return {
        "byte_identical_to_recorded": des["outputs_sha256"] == rec["outputs_sha256"]
                                      and sha256(os.path.join(outdir, "packet_design.json")) == sha256(P["design"]),
        "design_sha256": sha256(os.path.join(outdir, "packet_design.json")),
        "n_students": des["n_students"],
        "units": des["units"], "labels": des["labels_total"], "seed": des["seed"], "variant": des["variant"],
        "sample_sha256": des["sample_sha256"],
        "loads": {"58": loads.count(58), "57": loads.count(57), "other": len(loads) - loads.count(58) - loads.count(57)},
        "every_unit_two_distinct_students": coders_ok and len(key) == des["units"],
        "no_student_sees_a_unit_twice": all(len(v) == len(set(v)) for v in per.values()),
        "recognition_units": sum(1 for k in key if k["unit_type"] == "recognition"),
        "coi_target_brand_hits": subj,
        "coi_text_mentions": [{"unit_id": m["unit_id"], "brand": m["brand"], "terms": sorted(m["hits"])} for m in ment],
    }


# ------------------------------------------------------------------ readiness
def checks(packets=True):
    res = []
    add = lambda name, ok, info="": res.append({"check": name, "ok": bool(ok), "info": info})
    # r1 records, kept unchanged
    add("r1 record: guide markdown matches the two saved r1 pages", read(P["guide_md"]) == guide_markdown() + "\n")
    add("r1 record: r1 diff file is current", json.loads(read(P["diff"])) == diff_guide())
    add("r1 record: invitation statement agrees with r1 guide page 1", all(v["same"] for v in statement_vs_guide().values()))
    # pre-registration file = r1; the amendment carries r2
    add("pre-registration file is r1, byte for byte (r1 manifest SHA-256 and tag v1.11-paperB-prereg-r1)",
        sha256(P["prereg"]) == r1_manifest_sha(P["prereg"]) and prereg_equals_r1_tag())
    am = read(P["amendment"])
    add("amendment r2: status locked (Wed 2026-12-02), no open placeholder",
        AMENDMENT_STATUS in am and "Not locked" not in am and not re.search(r"\[OPEN|placeholder|TBD|TODO", am))
    add("amendment r2: names N = 18 (R01-R07 students, R08-R18 Prolific), --n 18 --variant b, seed 111023",
        "**N = 18.**" in am and "codes R01 to R07" in am and "codes R08 to R18" in am
        and "`make_packets_v1_11_paperB.py --n 18 --variant b` (seed 111023)" in am)
    add("amendment r2: states both guide SHA-256 and sizes, equal to the saved PDFs",
        all(s in am for s in (GUIDE_R2_SHA256, "278,163 bytes", GUIDE_PROLIFIC_SHA256, "221,897 bytes",
                              GUIDE_R2_DRIVE_ID, GUIDE_PROLIFIC_DRIVE_ID, GUIDE_V3_SHA256)))
    # guides
    add("student guide v4: PDF is the locked file (278,163 bytes, SHA-256 16a7b696...)",
        os.path.getsize(P["pdf"]) == GUIDE_R2_BYTES and sha256(P["pdf"]) == GUIDE_R2_SHA256)
    add("Prolific guide: PDF is the locked file (221,897 bytes, SHA-256 1ed88b53...)",
        os.path.getsize(P["pdf_prolific"]) == GUIDE_PROLIFIC_BYTES and sha256(P["pdf_prolific"]) == GUIDE_PROLIFIC_SHA256)
    add("student guide v3 record: 200,234 bytes, SHA-256 709d57ba...",
        os.path.getsize(P["pdf_v3"]) == GUIDE_V3_BYTES and sha256(P["pdf_v3"]) == GUIDE_V3_SHA256)
    add("student guide v4: markdown matches the PDF", read(P["guide_md_r2"]) == guide_markdown_r2() + "\n")
    d = diff_guide_r2()
    add("student guide v4: page 2 = judge rules 1-7 and scale, word for word", d["identical"] and d["rules"] == 7
        and d["scale_lines"] == 5 and json.loads(read(P["diff_r2"])) == d, f"{len(d['differences'])} differences")
    dp = diff_guide_r2(guide_block_r2(pdf_page_lines(2, P["pdf_prolific"])))
    add("Prolific guide: page 2 = judge rules 1-7 and scale, word for word", dp["identical"] and dp["rules"] == 7
        and dp["scale_lines"] == 5, f"{len(dp['differences'])} differences")
    g4p1 = pdf_page_text(1)
    add("student guide v4 page 1: about 55 answers, about 50 minutes, sign up Dec 1, form Dec 3, due Dec 14, "
        "withdraw until December 28",
        all(s in g4p1 for s in ("about 55 short AI answers", "Dec 1", "Dec 3", "Dec 14",
                                "withdraw your labels until December 28"))
        and "ABOUT50MINUTES" in re.sub(r"\s", "", g4p1))
    pp1 = pdf_page_text(1, P["pdf_prolific"])
    add("Prolific guide page 1: about 57 answers, 50 min, $10, withdraw until Dec 28; no SVA, April 21 or classmates",
        all(s in pp1 for s in ("about 57 short AI answers", "50 min", "$10", "Dec 28",
                               "Starting the study means you've read this and agree to take part."))
        and not re.search(r"SVA|Apr 21|April 21|classmates|Class of", " ".join(pdf_page_text(n, P["pdf_prolific"])
                                                                         for n in (1, 2, 3))))
    # forms
    f = check_forms()
    add("forms: Part 1 questions and options = r1 guide page 1 (unchanged)", all(v["same"] for v in f.values()),
        [k for k, v in f.items() if not v["same"]])
    f2 = check_forms_r2()
    add("forms: Part 1 and Part 2 wording occurs on student guide v4 pages 1 and 3",
        all(not v["missing"] for v in f2.values()) and f2["P2_KNOW"]["order_as_guide"],
        {k: v for k, v in f2.items() if v["missing"]})
    f3 = check_forms_r2(pdf=P["pdf_prolific"])
    add("forms: Part 1 and Part 2 wording occurs on Prolific guide pages 1 and 3",
        all(not v["missing"] for v in f3.values()) and f3["P2_KNOW"]["order_as_guide"],
        {k: v for k, v in f3.items() if v["missing"]})
    add("forms: STATEMENT = student consent text (guide v4 page 1 and page 3), word for word",
        code_statement() == statement_r2_paragraphs() and all(statement_r2_in_guide().values()),
        statement_r2_in_guide())
    add("forms: PROLIFIC_STATEMENT = Prolific consent text (Prolific guide page 1 and page 3), word for word",
        code_prolific_statement() == statement_r2_prolific_paragraphs()
        and all(statement_r2_prolific_in_guide().values()) and len(statement_r2_prolific_paragraphs()) == 7,
        statement_r2_prolific_in_guide())
    code = read(P["code"])
    add("forms: Prolific variant (R08 on), due December 14, Prolific ID page, completion code, no April 21 line",
        "PROLIFIC_FIRST: 'R08'," in code and "DUE_TEXT: 'Monday, December 14'," in code
        and "PROLIFIC_ID_TITLE" in code and "Your Prolific completion code is: " in code
        and "don\\'t compare answers with anyone. '" in code)
    add("forms: SIGNUP = the live sign-up form record", code_signup() == signup())
    sv = signup_vs_guide()
    add("live sign-up form record (read 2026-11-21) agrees with student guide v3 page 1",
        all(v["same"] for v in sv.values()), {k: v for k, v in sv.items() if not v["same"]})
    add("Prolific study text: every element of the amendment's consent text (section E) is present",
        not prolific_consent_missing(), prolific_consent_missing())
    il = il_overlap()
    add("Part 2: AI-rated identity load source pinned; 48 sample (substrate, brand) pairs, 47 names",
        sha256(P["il"]) == IL_SOURCE_SHA256 and il["pairs"] == IL_SAMPLE_PAIRS and il["names"] == IL_SAMPLE_NAMES, il)
    pr = read(P["prereg"])
    coi_sec = pr.split("### Conflict of interest {-}", 1)[1].split("\n### ", 1)[0] if "### Conflict of interest {-}" in pr else ""
    add("Samsung named only in the COI section", "Samsung" in coi_sec and "Samsung" not in pr.replace(coi_sec, ""))
    eth = pr.find("### Ethics {-}")
    add("AI-use statement verbatim, after Ethics", eth >= 0 and pr.find(AI_USE) > eth)
    add("no open placeholder in the pre-registration", not re.search(r"\[OPEN|placeholder|TBD|TODO", pr))
    if packets:
        d2 = rebuild_packets()
        pk = check_packets(d2)
        add("packets: N = 18, variant b, rebuilt byte-identical (SHA-256 8fed001e...), 518 units, "
            "10 x 58 + 8 x 57, two labellers per unit, no recognition",
            pk["byte_identical_to_recorded"] and pk["design_sha256"] == PACKET_DESIGN_SHA256
            and pk["n_students"] == N_LABELLERS and pk["variant"] == "b" and pk["units"] == 518
            and pk["labels"] == 1036 and pk["loads"] == {"58": 10, "57": 8, "other": 0}
            and pk["every_unit_two_distinct_students"] and pk["no_student_sees_a_unit_twice"]
            and pk["recognition_units"] == 0 and pk["seed"] == 111023,
            {k: pk[k] for k in ("design_sha256", "n_students", "units", "labels", "loads", "seed")})
        shutil.rmtree(d2, ignore_errors=True)
        add("packets: no Samsung-group target brand (Denon included)", pk["coi_target_brand_hits"] == [],
            pk["coi_text_mentions"])
    return res


# ------------------------------------------------------------------ manifest and anchor
def write_manifest():
    with open(P["manifest"], "w", encoding="utf-8") as fh:
        for p in LOCKED:
            fh.write(f"{sha256(p)}  {REL(p)}\n")


def verify_manifest(manifest=None, root=REPO):
    bad = []
    for line in open(manifest or P["manifest"], encoding="utf-8"):
        h, rel = line.rstrip("\n").split("  ", 1)
        p = os.path.join(root, rel)
        if not os.path.exists(p) or sha256(p) != h:
            bad.append(rel)
    return bad


def git(*a):
    return subprocess.run(["git", "-C", REPO, *a], check=True, capture_output=True, text=True).stdout.strip()


def write_anchor(osf_note):
    if not osf_note.strip():
        sys.exit("--osf-note is required (the OSF deposit)")
    if verify_manifest():
        sys.exit("lock manifest does not verify")
    commit = git("rev-parse", f"{TAG}^{{commit}}")
    if git("rev-parse", "HEAD") != commit:
        sys.exit("HEAD is not the tagged commit")
    remote = git("ls-remote", "--tags", "origin", TAG)
    tag_obj = git("rev-parse", TAG)
    if tag_obj not in remote:
        sys.exit("tag not on origin")
    files = {}
    for line in open(P["manifest"], encoding="utf-8"):
        h, rel = line.rstrip("\n").split("  ", 1)
        files[rel] = {"sha256": h, "git_blob": git("rev-parse", f"{TAG}:{rel}")}
    files[REL(P["manifest"])] = {"sha256": sha256(P["manifest"]), "git_blob": git("rev-parse", f"{TAG}:{REL(P['manifest'])}")}
    a = {"tag": TAG, "tag_object": tag_obj, "commit": commit, "tree": git("rev-parse", f"{TAG}^{{tree}}"),
         "branch": BRANCH, "tagger_date": git("for-each-ref", f"refs/tags/{TAG}", "--format=%(taggerdate:iso-strict)"),
         "remote_tag_ref": remote.splitlines()[0],
         "recorded_utc": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat(),
         "repository": git("remote", "get-url", "origin"), "osf_deposit": osf_note,
         "lock_manifest_sha256": sha256(P["manifest"]), "locked_files": files}
    with open(P["anchor"], "w", encoding="utf-8") as fh:
        json.dump(a, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print("anchor written:", REL(P["anchor"]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for c in ("guide-md", "diff-guide", "sync", "check", "lock-manifest", "verify-lock", "write-anchor"):
        ap.add_argument("--" + c, action="store_true")
    ap.add_argument("--no-packets", action="store_true", help="--check without the packet rebuild")
    ap.add_argument("--osf-note", default="")
    a = ap.parse_args()
    if a.guide_md:
        open(P["guide_md_r2"], "w", encoding="utf-8").write(guide_markdown_r2() + "\n")
        print("written", REL(P["guide_md_r2"]))
    if a.diff_guide:
        d = diff_guide_r2()
        with open(P["diff_r2"], "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
        print(f"guide vs judge: {d['rules']} rules, {d['scale_lines']} scale lines, identical={d['identical']}, "
              f"{len(d['differences'])} differences")
        if not d["identical"]:
            sys.exit(1)
    if a.sync:
        sync()
        print("consent texts and sign-up record -> Code.gs (pre-registration not written)")
    if a.check or a.lock_manifest:
        res = checks(packets=not a.no_packets)
        for r in res:
            print(("PASS " if r["ok"] else "FAIL ") + r["check"] + (f"  {r['info']}" if r["info"] and not r["ok"] else ""))
        fails = sum(not r["ok"] for r in res)
        print(f"{len(res) - fails} of {len(res)} checks pass")
        if fails:
            sys.exit(1)
    if a.lock_manifest:
        write_manifest()
        print("written", REL(P["manifest"]), sha256(P["manifest"]))
    if a.verify_lock:
        bad = verify_manifest()
        print("lock manifest OK" if not bad else f"lock manifest FAILS: {bad}")
        if bad:
            sys.exit(1)
    if a.write_anchor:
        write_anchor(a.osf_note)


if __name__ == "__main__":
    main()

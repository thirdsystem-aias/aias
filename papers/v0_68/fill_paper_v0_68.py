#!/usr/bin/env python3
"""Fills v0_68_paper_template.md from the scored files of v0.68. The script picks the text for the registered outcome
(texts_v0_68.py) from the verdict file, so nobody chooses words after seeing numbers. Every number is logged with its source and
full value in the provenance file. The conflict-of-interest and financial texts are copied from the locked registration.

After the scorer has run on the real answers:
  1. fill_paper_v0_68.py --events DIR            writes events_v0_68.json (dates, hours, cost and served names only)
  2. declared_runs_v0_68.py --data DIR --out papers/v0_68/declared_runs_v0_68.json --released
  3. fill_paper_v0_68.py --data DIR --out papers/v0_68 --released
If the study never ran:  fill_paper_v0_68.py --not-run served --seat "Anthropic's older seat" --out papers/v0_68   (or --not-run window)
--released: DIR holds the real result and may be read. --final: drops the DRAFT line; refused while any [bracket] is open."""
import argparse
import csv
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import after_v0_68 as A  # noqa: E402
import texts_v0_68 as T  # noqa: E402
import values_v0_68 as V  # noqa: E402

PREREG = V.PREREG / "PRE_REGISTRATION_v0_68.md"
TAG = "v0.68-prereg-r1"
LEFT = r">{\raggedright\arraybackslash}"
SRC = "PRE_REGISTRATION_v0_68.md section 8, verbatim"
VERDICT = {"CONFIRMED": "Confirmed", "FALSIFIED": "Falsified", "UNDETERMINED": "Undetermined", "MARGINAL": "Marginal", "SMALL CHANGE": "Small change"}

# DEVIATIONS Entry 3 as text for the Declarations.
COI3 = """**Addition made before the lock (`DEVIATIONS.md`, Entry 3).** A check of every conflict-of-interest statement in the program, finished on December 23, 2026, found ties that the first paragraph leaves out or describes wrongly. They come from public pages read that day. The check was made by a session of Claude, from Anthropic, which is itself one of the companies concerned.

*Makers of the models.* Anthropic's announcement of its funding round of May 28, 2026 names Samsung as a strategic infrastructure partner. The Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Opus 4.5 and Claude Fable 5.2 are measured here, and Claude was used to prepare the study. Samsung SDS, an associate company, resells Claude and ChatGPT Enterprise and is a Google Cloud partner. Alphabet, the owner of Google, is one of the five largest customers of Samsung Electronics.

*Cars.* Harman International supplies sound systems to BMW, Cadillac, Ford, Polestar, Toyota and Volkswagen, and has supplied Mercedes-Benz. Samsung SDI has battery contracts with BMW (2021 to 2031), Hyundai (2023), Mercedes-Benz (April 2026) and Rivian (2021). It agreed in 2016 to supply Lucid (present state not found) and supplied the battery of one Bentley model. It shared a battery plant with General Motors, the owner of Chevrolet and Cadillac, until August 2026, and the two still develop a battery cell together. Samsung Electronics has a chip contract of $16.5 billion with Tesla (July 2025 to December 2033) and makes car processors for Hyundai. The source phase also names Porsche. No car brand in the registry belongs to the group.

*Skincare, makeup and spirits.* Hotel Shilla, a Samsung affiliate, held 30% of a company formed with L'Oréal from 2022 until January 2025. L'Oréal owns Lancôme, SkinCeuticals, La Roche-Posay, CeraVe, Maybelline, L'Oréal Paris and NYX, and makes Armani Beauty under license. Hotel Shilla's duty-free shops sell spirits.

*Services of this kind.* Cheil Worldwide, a Samsung affiliate, sells AI-visibility services.

*Correction.* The first paragraph calls Samsung SDI a subsidiary. Samsung Electronics held 19.4% of its ordinary shares on September 30, 2026, so it is an associate.

*What this changes in the study.* No question, brand, model, setting, bar or rule changed. Two further readings of the primary drop were declared before any answer existed and are in Section 3.6: one without every brand named in these declarations, and one without each vendor in turn. The list is not exhaustive, since supplier and agency relationships are not always public."""


def locked(*labels):
    """A paragraph of the registration's Declarations, word for word."""
    pre = PREREG.read_text(encoding="utf-8")
    for label in labels:
        m = re.search(rf"^\*\*{re.escape(label)}\*\* (.+)$", pre, re.M)
        if m:
            return m.group(1).strip()
    raise SystemExit(f"not in section 8: {labels}")


def lock_facts():
    """Commit and date (UTC) of the lock tag. Before the tag exists, open brackets."""
    r = subprocess.run(["git", "log", "-1", "--format=%h %cI", TAG + "^{commit}"], cwd=V.ROOT, capture_output=True, text=True)
    if r.returncode:
        return "[to be filled]", "[to be filled]"
    h, d = r.stdout.split()
    t = datetime.fromisoformat(d).astimezone(__import__("datetime").timezone.utc)
    return h, f"{t.day} {t:%B %Y} (UTC)"


def tex(s):
    for a, b in (("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("†", r"\textdagger{}"), ("‡", r"\textdaggerdbl{}"), ("§", r"\S{}")):
        s = s.replace(a, b)
    return s


def one(x, r):
    return "–" if x is None else f"{V.rnd(x, 0)} ({V.rnd(r[0], 0)} to {V.rnd(r[1], 0)})"


def appendix(res):
    """One long table, a heading row per category, brands in the order of the lists."""
    head = r"Brand & Score, older models & Score, newest models & Named, older & Named, newest \\ \midrule"
    L = [r"\begingroup\footnotesize\setstretch{1.0}\setlength{\parskip}{0pt}\setlength{\tabcolsep}{3.5pt}\renewcommand{\arraystretch}{1.18}",
         r"\begin{longtable}{@{}" + "".join(f"{LEFT}p{{{w}\\linewidth}}" for w in (.30, .20, .20, .12, .12)) + "@{}}",
         r"\toprule " + head + r" \endfirsthead", r"\toprule " + head + r" \endhead", r"\bottomrule \endfoot"]
    for i, c in enumerate(dict.fromkeys(q["category"] for q in res.brand_rows)):
        L.append((r"\addlinespace[6pt] " if i else "") + rf"\multicolumn{{5}}{{@{{}}l}}{{\textbf{{{c[0].upper() + c[1:]}}}}} \\* \addlinespace[2pt]")
        for q in [q for q in res.brand_rows if q["category"] == c]:
            if q["brand"] == "MAC Cosmetics" and not res.madeup:
                o, n = res.mac["older"], res.mac["newest"]
                extra = ("MAC, corrected (post hoc)", one(o["score"], (o["lowest"], o["highest"])), one(n["score"], (n["lowest"], n["highest"])), V.percent(o["inclusion"]), V.percent(n["inclusion"]))
            else:
                extra = None
            L.append(" & ".join(tex(x) for x in (q["brand"].replace("’", "'") + q["marks"], one(q["old"], q["old_range"]), one(q["new"], q["new_range"]), V.percent(q["inc_old"]), V.percent(q["inc_new"]))) + r" \\")
            if extra:
                L.append(" & ".join(tex(x) for x in extra) + r" \\")
    return "\n".join(L + [r"\end{longtable}", r"\endgroup"])


def main_table(res):
    L = ["| Test | Brands | Repeat | Across | Drop | Verdict |", "|:----------------------------|---:|---:|:-----------------------|:-----------------------|:----------------|"]
    v = res.val
    for name, t, p, on_drop in (("H1: score", "H_Model_Change", "s", True), ("H2: score's order carries over", "H_Carry", "s", False), ("H3: kappa", "H_Model_Change_Item", "k", True),
                                ("H4: ratio", "H_Model_Change_Ratio", "r", True), ("H5: inclusion carries over", "H_Inclusion_Carry", "i", False)):
        a = f"{v['across_' + p]} ({v['across_lo_' + p]} to {v['across_hi_' + p]})"
        d = f"{v['drop_' + p]} ({v['drop_lo_' + p]} to {v['drop_hi_' + p]})"
        L.append(f"| {name} | {v['n_' + p]} | {v['again_' + p]} | {a} | {d if on_drop or p == 'i' else 'see H1'} | {VERDICT[res.h[t]]} |")
    return "\n".join(L)


def common(res):
    L = ["| Measure | Drop | With inclusion |", "|:------------------------------|:-----------------------------|:-----------------------------|"]
    for n, k in (("Score", "score"), ("Ratio", "ratio"), ("Kappa", "kappa"), ("AC1", "ac1")):
        L.append(f"| {n} | {res.val['cs_' + k]} ({res.val['cs_' + k + '_ci']}) | {res.val['wi_' + k]} |")
    return "\n".join(L)


def repeats(res):
    L = ["| Part of the data | Brands | Repeat | Across | Drop |", "|:---------------------------------------------------|---:|---:|---:|:-----------------------------|"]
    for r in res.runs:
        L.append(f"| {r['name']} | {r['n']} | {V.safe(r['again'], 2, (V.MIN_AGAIN,))} | {V.safe(r['across'])} | {V.safe(r['drop'])} ({V.safe(r['lo'], 2, (0,))} to {V.safe(r['hi'], 2, (0, V.SMALL))}) |")
    return "\n".join(L)


def paper(res, final=False, date="[date]"):
    commit, day = lock_facts()
    res.set("paper_date", date, date, "set at the build")
    res.set("status", final, f"Working paper, {date}" if final else f"DRAFT, {date}. Text not yet approved by the author.", "set at the build")
    res.set("lock_commit", commit, commit, "tag " + TAG)
    res.set("lock_date", day, day, "tag " + TAG)
    coi = locked("Conflict of interest.")
    for k, x, s in (("COI", coi, SRC), ("COI2", locked("The model vendors, and what the text above leaves out.", "The model vendors."), SRC), ("COI3", COI3, "DEVIATIONS.md Entry 3"),
                    ("FIN", locked("Financial interests."), SRC), ("NOEARLY", locked("Use before publication."), SRC)):
        res.set(k, "text", x, s)
    if not res.madeup:
        A.values(res)
    B = {**T.blocks(res), "TABLE": appendix(res), "MAIN": main_table(res), "COMMON": common(res), "REPEATS": repeats(res)}
    text = V.expand((HERE / "v0_68_paper_template.md").read_text(encoding="utf-8"), B)
    if not res.madeup:                                              # the changes made after the result, each with its reason
        text = A.change(text, A.PAPER)
    n = V.interval_audit(text.split("# Declarations")[0], "paper")
    text, used = V.fill(text, res)
    text = re.sub(r"(?<!\\)\$(?=\d)", r"\\$", text)
    text = re.sub(r"  +", " ", text.replace("\\texttt{ ", "\\texttt{").replace(" })", "})"))
    body = text.split("# Declarations")[0]
    assert "Samsung" not in body and "Samsung" not in text.split("# References")[1], "the employer is named only in the Declarations"
    assert re.sub(r"  +", " ", coi).replace("$", r"\$") in text, "section 8 word for word"
    if final and re.search(r"\[(to be|made-up|date|author|the author|awaiting|REF TO)", text, re.I):
        raise SystemExit("REFUSED: an open [bracket] is left")
    return text, used, n


def events(data):
    """Dates, hours, cost and served names of the calls. Reads no answer text."""
    rows = []
    for x in open(data / "v68_raw.jsonl", encoding="utf-8"):
        if x.strip():
            r = json.loads(x)
            rows.append({k: r.get(k) for k in ("started_utc", "finished_utc", "cost_usd", "served_model", "model_requested", "status", "call_id")})
    a, b = (datetime.fromisoformat(f(r[k] for r in rows if r.get(k))) for f, k in ((min, "started_utc"), (max, "finished_utc")))
    ok = lambda r: re.fullmatch(rf"(models/)?{re.escape(r['model_requested'])}(-\d{{8}}|-\d{{4}}-\d{{2}}-\d{{2}})?", str(r["served_model"] or ""))      # noqa: E731
    other = {r["call_id"] for r in rows if r["status"] == "ok" and not ok(r)} - {r["call_id"] for r in rows if r["status"] == "ok" and ok(r)}
    day = lambda t: f"{t.day} {t:%B %Y}"      # noqa: E731
    out = {"collected_on": day(a) + " (UTC)" if a.date() == b.date() else f"{day(a)} to {day(b)} (UTC)", "cost_usd": round(sum(r["cost_usd"] or 0 for r in rows), 4), "hours": round((b - a).total_seconds() / 3600, 3),
           "answered_by_another_model": len(other), "event_note": f"The first request left at {a:%H:%M} and the last answer came at {b:%H:%M} (UTC).",
           "author_read": "The author takes responsibility for the publication.", "sources": "osf/v68/data/v68_raw.jsonl: started_utc, finished_utc, cost_usd, served_model, model_requested, status"}
    (HERE / "events_v0_68.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(out)


def marked_table(res, path):
    """All rows of the scorer's table with the marks of Entry 3 added. No other column changes."""
    mac = {} if res.madeup else {"note": "MAC alone isn't counted by the registered coding. Corrected, post hoc: score {:.0f} older and {:.0f} newest, share of answers {:.0%} and {:.0%}".format(res.mac["older"]["score"], res.mac["newest"]["score"], res.mac["older"]["inclusion"], res.mac["newest"]["inclusion"])}
    rows = [{**q, "supply_or_past_tie": int("‡" in V.tie_marks(q["category"], q["brand"])), "note": mac.get("note", "") if q["brand"] == "MAC Cosmetics" else ""} for q in res.table]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path), a.add_argument("--out", type=Path), a.add_argument("--events", type=Path), a.add_argument("--date", default="December 2026")
    a.add_argument("--not-run", dest="not_run", choices=("served", "window")), a.add_argument("--seat", default="[seat]")
    a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true")
    a = a.parse_args()
    if a.events:
        return events(a.events)
    a.out.mkdir(parents=True, exist_ok=True)
    if a.not_run:
        (a.out / "NOT_RUN.md").write_text(T.NOT_RUN.format(why=T.NOT_RUN_WHY[a.not_run].format(seat=a.seat)) + "\n", encoding="utf-8")
        return print("no paper is filled; the text for a study that did not run is in NOT_RUN.md")
    res = V.Result(a.data, a.released)
    if res.short:
        why = V.fill(T.SHORT_WHY[T.short_why(res)], res)[0]
        (a.out / "SHORT.md").write_text(T.SHORT.format(why=why) + "\n", encoding="utf-8")
        return print("The study gives no result by its own rule: no paper is filled. The text for this case is in SHORT.md")
    text, used, n = paper(res, a.final, a.date)
    (a.out / "v0_68_paper_draft.md").write_text(text, encoding="utf-8")
    (a.out / "v0_68_paper_draft_provenance.json").write_text(json.dumps({"synthetic": res.madeup, "outcome": res.h, "reason": res.why, "files": res.sha, "values": {k: res.prov[k] for k in sorted(used)}},
                                                                        indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    marked_table(res, a.out / "brands_v0_68_marked.csv")
    print(list(res.h.values()), res.why, "| filled", len(used), "keys;", n, "drops checked")


if __name__ == "__main__":
    main()

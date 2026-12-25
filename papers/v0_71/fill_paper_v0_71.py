#!/usr/bin/env python3
"""Fills v0_71_paper_template.md from the scored files of v0.71. The script picks the text for the registered outcome (texts_v0_71.py) from the verdict
file. Every number is logged with its source and full value in the provenance file. The conflict and financial texts are copied from the locked registration.

After the scorer has run on the real answers:
  1. fill_paper_v0_71.py --events osf/v71/data          writes events_v0_71.json (dates, cost and lock commit; no answer text is read)
  2. fill_paper_v0_71.py --data osf/v71/data --out papers/v0_71 --released
--final drops the DRAFT line; refused while any [bracket] is open. V71_STUDY points to the study folder if it isn't osf/v71."""
import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import texts_v0_71 as T  # noqa: E402
import values_v0_71 as V  # noqa: E402

PRE = (V.PREREG / "PRE_REGISTRATION_v0_71.md").read_text(encoding="utf-8")
SRC = "PRE_REGISTRATION_v0_71.md section 9, verbatim"
LEFT = r">{\raggedright\arraybackslash}"


def locked(start):
    """A paragraph of the registration's Declarations, word for word, without its bold label."""
    m = re.search(rf"^(?:\*\*{re.escape(start)}\*\* (.+)|({re.escape(start)}.+))$", PRE, re.M)
    if not m:
        raise SystemExit(f"the registration has no paragraph that starts with: {start}")
    return (m.group(1) or m.group(2)).strip()


def tex(s):
    for a, b in (("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("\u2020", r"\textdagger{}")):
        s = s.replace(a, b)
    return s


def by_city(res):
    """City by city: panel banks named in town, banks named with no office in the area, the leading bank."""
    out = []
    for c in res.cities:
        rows = sorted((r for r in res.table if r["city"] == c["place"] and int(r["answers_naming"]) > 0), key=lambda r: (-int(r["answers_naming"]), r["bank"]))
        n = max([int(r["answers"]) for r in res.table if r["city"] == c["place"]] or [0])
        pc = lambda x: V.percent(float(x), 0)      # noqa: E731
        near = [f"{r['bank']}{res.mark(r['bank'])} {r['answers_naming']} ({pc(r['adjusted_share'])} / {pc(r['plain_share'])})" for r in rows if r["office_in_metro"] == "1"]
        far = [f"{r['bank']}{res.mark(r['bank'])} {r['answers_naming']}" for r in rows if r["office_in_metro"] != "1"]
        ld = res.led.get(c["place"])
        out.append((c["place"], n, near, far, f"{ld[0]} {ld[1]}" if ld else ""))
    return out


def appendix(res):
    L = [r"\begingroup\footnotesize\setstretch{1.0}\setlength{\parskip}{0pt}\setlength{\tabcolsep}{3.5pt}\renewcommand{\arraystretch}{1.15}",
         r"\begin{longtable}{@{}" + "".join(f"{LEFT}p{{{w}\\linewidth}}" for w in (.17, .46, .18, .15)) + "@{}}"]
    head = r"City (answers) & Banks named: answers (adjusted / plain share) & Named, no office in the area & Leading bank: answers \\ \midrule"
    L += [r"\toprule " + head + r" \endfirsthead", r"\toprule " + head + r" \endhead", r"\bottomrule \endfoot"]
    for place, n, near, far, ld in by_city(res):
        L.append(" & ".join(tex(x) for x in (f"{place} ({n})", "; ".join(near) or "none of the panel", "; ".join(far) or "none", ld or "a giant, or no clear leader")) + r" \\")
    return "\n".join(L + [r"\end{longtable}", r"\endgroup"])


def four(res):
    L = ["| Condition | Bar | Banks | Figure | 95% interval |", "|:------------------------------------------------|--:|--:|--:|:-----------------|"]
    for n, k, b in (("All cities", "loc", "60%"), ("Outside the bank's heartland", "out", "60%"), ("The larger share is in the farther city", "far", "50%"), ("Equal numbers of home banks, outside the heartland", "riv", "50%")):
        x = res.val
        L.append(f"| {n} | {b} | {x[k + '_n']} | {x[k]} | " + ("too few banks |" if x[k] == "not computable" else f"{x[k + '_lo']} to {x[k + '_hi']} |"))
    return "\n".join(L)


def repeats(res):
    d, v = res.v["descriptives"], res.v
    p = lambda r, s=0: "not computable" if not r or r["value"] is None else f"{V.percent(r['value'], 0)} ({V.percent(r['low'], 0)} to {V.percent(r['high'], 0)})"      # noqa: E731
    q = lambda r: "not computable" if not r or r["value"] is None else f"{V.safe(r['value'], 100, 0)} ({V.safe(r['low'], 100, 0)} to {V.safe(r['high'], 100, 0)})"      # noqa: E731
    m = lambda r: "not computable" if not r or r["value"] is None else f"{V.safe(r['value'])} ({V.safe(r['low'])} to {V.safe(r['high'])})"      # noqa: E731
    L = ["| Part of the data | H1, main figure | H2, points | H3, ratio |", "|:--------------------------------------------|:---------------------|:---------------------|:---------------------|",
         f"| Registered analysis | {p(v['H_Local'])} | {q(v['H_Hometown'])} | {m(v['H_Map'])} |"]
    for k, n in (("without_TD_Bank", "Without TD Bank"), ("without_TD_Bank_and_M&T", "Without TD Bank and M&T"), ("without_TD_Bank_and_Chase", "Without TD Bank and Chase")):
        L.append(f"| {n} | {p(d['local_' + k])} | {q(d['hometown_' + k])} | {m(d['map_' + k])} |")
    for k, lab in V.MODELS:
        L.append(f"| {lab} only | {p(d['local_by_model_' + k])} | {q(d['hometown_by_model_' + k])} | {m(d['map_by_model_' + k])} |")
    for k, lab in (("account", "Question about a checking account"), ("branch", "Question about branches nearby")):
        L.append(f"| {lab} | {p(d['local_by_question_' + k])} | {q(d['hometown_by_question_' + k])} | {m(d['map_by_question_' + k])} |")
    for k, lab in (("share_uncapped", "Plain deposits, nothing adjusted"), ("share_offices", "Share of offices instead of deposits"), ("share_metro", "Deposits of the whole metropolitan area"), ("share_no_online", "Without online banks in the totals"), ("if_banks_drawn_too", "Interval that draws banks as well")):
        L.append(f"| {lab} | {p(d['local_' + k])} |  |  |")
    return "\n".join(L)


def paper(res, final=False, date=""):
    res.set("paper_date", date, date, "set at the build")
    res.set("status", final, f"Working paper, {date}" if final else f"DRAFT, {date}. Text not yet approved by the author.", "set at the build")
    for k in ("lock_commit", "lock_date", "osf_state"):
        res.set(k, res.ev[k], res.ev[k], "events_v0_71.json")
    for k, s in (("COI", "Conflict of interest."), ("COI2", "Two banks of the panel are flagged."), ("COI3", "Ties with the makers of the models."), ("NOEARLY", "No early use."), ("FIN", "Financial interests.")):
        res.set(k, "text", locked(s), SRC)
    raw = (HERE / "v0_71_paper_template.md").read_text(encoding="utf-8")
    text = V.expand(raw, {**T.blocks(res), "FOUR": four(res), "REPEATS": repeats(res), "TABLE": appendix(res)})
    if not res.madeup:                                                          # the changes made after the result, each with its reason
        import after_v0_71 as A
        A.values(res)
        text = A.change(text, A.PAPER)
    text, used = V.fill(text, res, "paper")
    text = re.sub(r"(?<!\\)\$(?=\d)", r"\\$", text)
    body = text.split("# Declarations")[0]
    assert "Samsung" not in body and "Samsung" not in text.split("# References")[1], "the employer is named only in the Declarations"
    if final and re.search(r"\[[^\]]*(?:to be|made-up|author|awaiting|copied)[^\]]*\]", text, re.I):
        raise SystemExit("REFUSED: an open [bracket] is left")
    return text, used


def events(data):
    """Dates and cost of the calls, and the lock commit. Reads no answer text."""
    rows = [json.loads(x) for x in open(data / "v71_raw.jsonl", encoding="utf-8") if x.strip()]
    a, b = (datetime.fromisoformat(f(r[k] for r in rows if r.get(k))) for f, k in ((min, "started_utc"), (max, "finished_utc")))
    day = lambda t: f"{t.day} {t:%B %Y}"      # noqa: E731
    git = lambda *x: subprocess.run(["git", *x], cwd=V.ROOT, capture_output=True, text=True, check=True).stdout.strip()      # noqa: E731
    out = {"collected_on": day(a) + " (UTC)" if a.date() == b.date() else f"{day(a)} to {day(b)} (UTC)", "cost_usd": round(sum(r.get("cost_usd") or 0 for r in rows), 4),
           "event_note": f"The first call left at {a:%H:%M} and the last answer came at {b:%H:%M} (UTC).", "author_read": "The author takes responsibility for the publication.",
           "lock_commit": git("rev-parse", "--short=8", "v0.71-prereg-r1^{commit}"), "lock_date": day(datetime.fromisoformat(git("log", "-1", "--format=%cI", "v0.71-prereg-r1^{commit}")).astimezone(a.tzinfo)),
           "osf_state": "[To be completed when the answers and the result are on OSF.]"}
    (HERE / "events_v0_71.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(out)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path), a.add_argument("--out", type=Path), a.add_argument("--events", type=Path), a.add_argument("--date", default=f"{datetime.now():%B %Y}")
    a.add_argument("--released", action="store_true"), a.add_argument("--final", action="store_true")
    a = a.parse_args()
    if a.events:
        return events(a.events)
    res = V.Result(a.data, a.released)
    a.out.mkdir(parents=True, exist_ok=True)
    if res.short:
        (a.out / "SHORT_PANEL.md").write_text(T.SHORT.format(a=res.val["answered_words"]) + "\n", encoding="utf-8")
        sys.exit("The study gives no result by its own rule: no paper is filled. The text for this case is in SHORT_PANEL.md")
    text, used = paper(res, a.final, a.date)
    (a.out / "v0_71_paper_draft.md").write_text(text, encoding="utf-8")
    (a.out / "v0_71_paper_draft_provenance.json").write_text(json.dumps({"synthetic": res.madeup, "outcome": res.h, "reason": res.kind, "conditions_not_met": res.why, "files": res.sha, "values": {k: res.prov[k] for k in sorted(used)}}, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    if not res.madeup:
        import after_v0_71 as A
        (a.out / "DEPARTURES_v0_71.md").write_text(A.departures(res), encoding="utf-8")
    print(res.h, res.kind, res.why, "| filled", len(used), "keys; unused:", sorted(set(res.val) - used))


if __name__ == "__main__":
    main()

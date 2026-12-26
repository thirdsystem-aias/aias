"""score_v1_09.py: the one scoring run of v1.09. It gives figures and fixed sentences. It tests no hypothesis and gives no verdict.

python3 score_v1_09.py                 the real run: refuses without the lock and the anchor, and refuses a second time
python3 score_v1_09.py --files DIR OUT  a run on made-up files (tests): DIR holds one file for each key of prereg/inputs_v1_09.json, named KEY.txt
"""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import config_v1_09 as K
import core_v1_09 as C
import read_v1_09 as R

C1 = ("These figures describe these answers. They don't show that AI prefers large brands or holds them back. In our made-up tests an AI that follows size loosely "
      "gave the largest brand less than a draw by share, a wrong size figure did the same, and an AI that repeats its favorite names gave it more.")
C3 = ("No buyer and no purchase is in these data. So we don't call any of this double jeopardy, and brand size comes from outside figures that measure different things.")
C5 = ("All of these answers had been seen before this plan was written. Nothing here is a prediction, and no hypothesis was tested.")


def pinned():
    """Every input as the public branch holds it at the pinned commit, checked against its SHA-256."""
    files = {}
    for key, p in sorted(json.loads(K.INPUTS.read_text())["files"].items()):
        r = subprocess.run(["git", "show", f"{p['commit']}:{p['path']}"], cwd=K.ROOT, capture_output=True)
        if r.returncode or hashlib.sha256(r.stdout).hexdigest() != p["sha256"]:
            sys.exit(f"REFUSED: {key} is not the pinned file ({p['path']} at {p['commit'][:8]})")
        files[key] = r.stdout.decode("utf-8")
    return files


def from_folder(d):
    return {p.stem: p.read_text(encoding="utf-8") for p in sorted(Path(d).glob("*.txt"))}


def rnd(x, n=4):
    if isinstance(x, bool) or x is None or isinstance(x, (int, str)):
        return x
    if isinstance(x, float):
        return round(x, n)
    if isinstance(x, dict):
        return {k: rnd(v, n) for k, v in x.items() if not k.startswith("_")}
    if isinstance(x, (list, tuple)):
        return [rnd(v, n) for v in x]
    return rnd(float(x), n)


def pct(x):
    return f"{100 * x:.0f}%"


def pts(x):
    x = round(x, 1)
    return f"{x if x else 0.0:+.1f}"


def context(files):
    """Two published figures of earlier studies that stand beside every figure of this one. They are read from those studies' own result files."""
    out = {"v0.93": None, "v0.95": None}
    if files.get("v93_counts"):
        cover = sorted(float(c["cover"]) for c in json.loads(files["v93_counts"])["categories"].values())
        out["v0.93"] = {"categories": len(cover), "lowest_cover": cover[0], "highest_cover": cover[-1]}
    if files.get("v95_result"):
        r = json.loads(files["v95_result"])["result"]["sets_in_studies"]
        out["v0.95"] = {k: float(r[k]) for k in ("average", "low", "high", "next_low", "next_high")}
        out["v0.95"].update(sets=r["sets"], studies=r["studies"])
    return out


def run(files, full=True):
    groups = R.groups(files)
    by_id = {g["id"]: g for g in groups}
    figs = {}
    for g in groups:
        # a city enters block B only if its listed banks hold most of its deposits. The deposits decide that, and no answer does
        if g["block"] == "B" and g["list_part"] < K.CITY_LIST_PART:
            figs[g["id"]] = {"brands": len(g["brands"]), "answers": len(g["answers"]), "used": False, "why": f"the listed banks hold under {K.CITY_LIST_PART:.0%} of the city's deposits"}
        else:
            figs[g["id"]] = C.figures(g, full)
    out = {"study": "v1.09", "verdict": "none: a description, with no hypothesis and no test", "blocks": {}, "left_out": {}, "context": context(files), "sentences": []}
    for b in "ABC":
        used = {i: f for i, f in figs.items() if by_id[i]["block"] == b and f.get("used")}
        blk = C.block(used, full) if used else {"groups": 0, "average": None, "why": "no group"}
        if b == "B" and used:
            strict = {i: f for i, f in used.items() if by_id[i]["largest_surely_listed"]}
            blk["cities_where_the_largest_bank_is_surely_listed"] = C.block(strict, full) if strict else {"groups": 0}
        if b == "C" and used:
            blk["by_study"] = {s: C.block({i: f for i, f in used.items() if by_id[i]["study"] == s}, full) for s in sorted({by_id[i]["study"] for i in used})}
            for s, v in blk["by_study"].items():
                v["three_gap_points_by_group"] = sorted(used[i]["three_best_sellers"]["gap_points"] for i in used if by_id[i]["study"] == s)
        blk["by_group"] = {}
        for i, f in sorted(used.items()):
            g = by_id[i]
            row = {k: v for k, v in f.items() if not k.startswith("_")}
            row.update(label=g["label"], study=g["study"], names_outside_the_list=g["outside"], rows_not_counted=g.get("rows_not_counted") or None)
            if g["may_name"]:
                row["rows"] = f["_rows"]
            else:
                row.pop("best_seller")          # one brand's figure is printed only where the brand may be named
                for w in row["without"].values():
                    w.pop("best_gap_points", None)
            if b == "B":
                row["list_part_of_deposits"] = g["list_part"]
                row["largest_bank_surely_listed"] = g["largest_surely_listed"]
            blk["by_group"][i] = row
        out["blocks"][b] = blk
        out["left_out"].update({i: f.get("why") for i, f in sorted(figs.items()) if by_id[i]["block"] == b and not f.get("used")})
    # the airlines of November again, under the two readings that v0.40 published
    for reading in ("full", "short"):
        g = [x for x in R.v40(files, reading) if x["id"] == "airlines_nov"][0]
        f = C.figures(g, False)
        out["blocks"]["A"].setdefault("airlines_nov_other_readings", {})[reading] = {k: f.get(k) for k in ("used", "mentions", "names_an_answer", "exponent", "best_seller", "three_best_sellers")}
    out["sentences"] = sentences(out, figs, by_id)
    return rnd(out), figs, by_id


def span(v):
    return f"{pts(min(v))} to {pts(max(v))}"


def sentences(out, figs, by_id):
    s = []
    for i in ("airlines_nov", "banks_nov", "airlines_dec"):
        f = figs.get(i)
        if not f or not f.get("used"):
            s.append(f"{K.LABELS[i]}: too few brands were named to give figures.")
            continue
        g, w = by_id[i], f["without"]
        if g["may_name"]:
            lead = min(sorted(g["brands"]), key=lambda b: -g["brands"][b])
            b = f["best_seller"]
            gaps = [b["gap_points"]] + [x for k in ("each_question", "each_model") if k in w for x in w[k]["best_gap_points"]]
            s.append(f"{g['label']}: {lead} is the largest of the {f['brands']} brands on our list, with {pct(b['sales_part'])} of their {K.MEASURE[i]}. "
                     f"{pct(b['named_in'])} of {f['answers']} answers named it. An AI that draws its names by share, with as many listed names in each answer as the real answer had, "
                     f"would name it in {pct(b['by_share'])}. The difference is {pts(b['gap_points'])} points ({span(gaps)} with any one question or any one model left out).")
        t = f["three_best_sellers"]
        gaps = [t["gap_points"]] + [x for k in w for x in w[k]["three_gap_points"]]
        s.append(f"{g['label']}: the three largest brands on the list hold {pct(t['sales_part'])} of its {K.MEASURE[i]}. They got {pct(t['part_of_mentions'])} of the mentions of listed brands. "
                 f"A draw by share would give them {pct(t['by_share'])}. The difference is {pts(t['gap_points'])} points ({span(gaps)} with any one brand, question or model left out).")
        c = f["concentration"]
        s.append(f"{g['label']}: the three most-named brands, whichever they are, got {pct(c['answers']['three'])} of the mentions of listed brands. In a draw by share the three largest get {pct(c['by_share']['three'])}.")
        if f["exponent"] is not None:
            ex = [f["exponent"]] + [x for k in w if w[k]["exponent"] for x in w[k]["exponent"]]
            s.append(f"{g['label']}: on a scale where 1 is a draw by share and 0 is no regard to size, these answers stand at {f['exponent']:.2f} "
                     f"({min(ex):.2f} to {max(ex):.2f} with any one brand, question or model left out)." + (" That is the edge of the scale we look at." if f["exponent_at_a_bound"] else ""))
        d = f["runs_as_buyers"]
        if "skipped" not in d and None not in (d["reach_explained_by_the_curve"], d["repeat_explained_by_the_curve"], d["reach_with_repeat"], d["reach_with_repeat_on_the_curve"]):
            s.append(f"{g['label']}: we took each of the {d['runs']} runs of a model as if it were a buyer. The correlation between how many runs name a brand and in how many of its answers such a run names it is "
                     f"{d['reach_with_repeat']:.2f}. One naming rate for each brand, with nothing else, gives {d['reach_with_repeat_on_the_curve']:.2f} by arithmetic. "
                     f"It accounts for {pct(d['reach_explained_by_the_curve'])} of the differences between brands in how many runs name them and for {pct(d['repeat_explained_by_the_curve'])} "
                     f"of the differences in how often a run repeats them.")
    for b, what, thing, extra in (("B", "cities", "bank", "A bank's fame in the whole country isn't in a city's deposits, so these lines can't say why."),
                                  ("C", "groups with rough size figures", "brand", "These size figures are rough: one state, a whole company, or a list without the market's largest seller. A rough figure alone puts the largest brand under a draw by share, so these lines say nothing about AI.")):
        blk = out["blocks"][b]
        if not blk.get("average"):
            s.append(f"Block {b}: {blk['groups']} {what}, too few for an average.")
            continue
        d, t, e, n = blk["best_seller_gap_points"], blk["three_best_sellers_gap_points"], blk["exponent"], blk["groups"]
        s.append(f"Over {n} {what}, the largest {thing} on the list was named in {pct(blk['best_seller_named_in'])} of answers on average. A draw by share would give {pct(blk['best_seller_by_share'])}. "
                 f"The difference is {pts(d['average'])} points on average. It runs from {pts(d['lowest'])} to {pts(d['highest'])} (middle half {pts(d['quarter'])} to {pts(d['three_quarters'])}) and is below zero in {d['below_zero']} of {n}.")
        s.append(f"Over the same {n} {what}, the three largest got {pct(blk['three_part_of_mentions'])} of the mentions of listed {thing}s on average, and a draw by share would give {pct(blk['three_by_share'])}. "
                 f"The difference is {pts(t['average'])} points on average, from {pts(t['lowest'])} to {pts(t['highest'])} (middle half {pts(t['quarter'])} to {pts(t['three_quarters'])}), below zero in {t['below_zero']} of {n}.")
        if e["together"] is not None:
            rng = f" ({e['without_each_group'][0]:.2f} to {e['without_each_group'][1]:.2f} with any one of them left out)" if e["without_each_group"] else ""
            s.append(f"Over the same {n} {what} taken together, the answers stand at {e['together']:.2f} on the same scale{rng}. 1 is a draw by share.")
        s.append(extra)
    s.append(C1)
    c = out["context"]
    if c["v0.93"]:
        s.append(f"Every share here is a share within our list of brands. In the {c['v0.93']['categories']} categories where we counted, our lists held between {pct(c['v0.93']['lowest_cover'])} and "
                 f"{pct(c['v0.93']['highest_cover'])} of what AI recommends (v0.93), and a share inside a list moves with what the list leaves out.")
    s.append(C3)
    if c["v0.95"]:
        v = c["v0.95"]
        s.append(f"In {v['studies']} earlier studies of ours taken together, naming went with size at {v['average']:.2f} on average ({v['low']:.2f} to {v['high']:.2f}), and a new category could land anywhere "
                 f"from {v['next_low']:.2f} to {v['next_high']:.2f} (v0.95). Nothing here narrows that range.")
    s.append(C5)
    return s


COLUMNS = ["block", "group", "study", "brands", "brands_named", "answers", "names_an_answer", "names_outside_the_list_part", "exponent", "three_sales_part", "three_part_of_mentions",
           "three_by_share", "three_gap_points", "top_sales", "top_by_share", "top_answers", "index_sales", "index_by_share", "index_answers", "halves_rank", "halves_moved_points",
           "models_rank", "models_moved_points", "runs", "reach_explained_by_the_curve", "repeat_explained_by_the_curve"]


def write(out, folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "v109_results.json").write_text(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    with open(folder / "table_v1_09.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(COLUMNS)
        for b in "ABC":
            for i, r in sorted(out["blocks"][b]["by_group"].items()):
                t, c, st, d = r["three_best_sellers"], r["concentration"], r["steadiness"], r["runs_as_buyers"]
                h, m, o = st["halves_of_the_questions"] or {}, st["pairs_of_models"] or {}, r["names_outside_the_list"]
                wr.writerow([b, r["label"], r["study"], r["brands"], r["brands_named"], r["answers"], r["names_an_answer"],
                             round(o["outside_the_list"] / o["names"], 4) if o and o["names"] else "", r["exponent"], t["sales_part"], t["part_of_mentions"], t["by_share"], t["gap_points"],
                             c["sales"]["top"], c["by_share"]["top"], c["answers"]["top"], c["sales"]["index"], c["by_share"]["index"], c["answers"]["index"],
                             h.get("rank"), h.get("moved_points"), m.get("rank"), m.get("moved_points"), d.get("runs", ""), d.get("reach_explained_by_the_curve", ""), d.get("repeat_explained_by_the_curve", "")])
    (folder / "sentences_v1_09.md").write_text("# v1.09: the registered sentences, filled in\n\n" + "\n\n".join(out["sentences"]) + "\n", encoding="utf-8")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "--files":
        out, figs, by_id = run(from_folder(a[1]))
        write(out, a[2])
        print("made-up run written to", a[2])
    elif not a:
        import lock_v1_09 as L
        commit = L.guard()
        if (K.DATA / "v109_results.json").exists():
            sys.exit("REFUSED: a result is on file; this study is scored once")
        out, figs, by_id = run(pinned())
        out["scored_at_commit"] = commit
        write(out, K.DATA)
        print("\n".join(out["sentences"]))
    else:
        sys.exit(__doc__)

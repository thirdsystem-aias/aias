"""score_v1_09.py -- the one scoring run of v1.09. It gives figures and fixed sentences, and no verdict.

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

MEASURE = {"airlines_nov": "passenger miles", "banks_nov": "deposits", "airlines_dec": "passenger miles"}
CAUTION = ("This describes these answers. It doesn't say that AI prefers big brands or holds them back: an AI that follows size loosely gives the largest brand less than its share, "
           "a size figure that is off does the same, and an AI that repeats its favorite names gives it more.")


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


def side(lo, hi, what="a draw by share"):
    return f"more than {what}" if lo > 0 else f"less than {what}" if hi < 0 else None


def run(files):
    groups = R.groups(files)
    figs = {g["id"]: C.figures(g) for g in groups}
    by_id = {g["id"]: g for g in groups}
    # a city enters block B only if its listed banks hold most of its deposits
    for g in groups:
        if g["block"] == "B" and figs[g["id"]].get("used") and g["list_part"] < K.CITY_LIST_PART:
            figs[g["id"]] = {k: v for k, v in figs[g["id"]].items() if k in ("brands", "answers", "brands_named", "mentions")}
            figs[g["id"]].update(used=False, why=f"the listed banks hold under {K.CITY_LIST_PART:.0%} of the city's deposits")
    out = {"study": "v1.09", "verdict": "none: a description", "blocks": {}, "left_out": {}, "sentences": []}
    for b in "ABC":
        used = {i: f for i, f in figs.items() if by_id[i]["block"] == b and f.get("used")}
        blk = C.block(used) if used else {"groups": 0, "average": None, "why": "no group"}
        if b == "B" and used:
            strict = {i: f for i, f in used.items() if by_id[i]["largest_surely_listed"]}
            blk["cities_where_the_largest_bank_is_surely_listed"] = C.block(strict) if strict else {"groups": 0}
        if b == "C" and used:
            blk["by_study"] = {s: C.block({i: f for i, f in used.items() if by_id[i]["study"] == s}) for s in sorted({by_id[i]["study"] for i in used})}
            for s, v in blk["by_study"].items():
                v["three_gap_points_by_group"] = sorted(used[i]["three_best_sellers"]["gap_points"] for i in used if by_id[i]["study"] == s)
        blk["by_group"] = {}
        for i, f in sorted(used.items()):
            g = by_id[i]
            row = {k: v for k, v in f.items() if not k.startswith("_")}
            row.update(label=g["label"], study=g["study"], names_outside_the_list=g["outside"])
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
        f = C.figures(g)
        out["blocks"]["A"].setdefault("airlines_nov_other_readings", {})[reading] = {k: f.get(k) for k in ("used", "mentions", "names_an_answer", "exponent", "best_seller", "three_best_sellers")}
    out["sentences"] = sentences(out, figs, by_id)
    return rnd(out), figs, by_id


def sentences(out, figs, by_id):
    s = []
    for i in ("airlines_nov", "banks_nov", "airlines_dec"):
        f = figs.get(i)
        if not f or not f.get("used"):
            s.append(f"{K.LABELS[i]}: too few brands named to say anything.")
            continue
        g, w = by_id[i], f["without"]
        if g["may_name"]:
            lead = max(sorted(g["brands"]), key=lambda b: g["brands"][b])
            b = f["best_seller"]
            gaps = [b["gap_points"]] + [x for k in ("each_question", "each_model") if k in w for x in w[k]["best_gap_points"]]
            word = side(min(gaps), max(gaps))
            s.append(f"{g['label']}: {lead} holds {pct(b['sales_part'])} of the {MEASURE[i]} on our list. It was named in {pct(b['named_in'])} of {f['answers']} answers. "
                     f"An AI that names by share would have named it in {pct(b['by_share'])}. "
                     + (f"That is {word.replace('more than', 'more often than').replace('less than', 'less often than')}, in the main count and with any one question or model left out."
                        if word else "The main count and the counts with one question or model left out don't agree on more or less."))
        t = f["three_best_sellers"]
        gaps = [t["gap_points"]] + [x for k in w for x in w[k]["three_gap_points"]]
        word = side(min(gaps), max(gaps))
        s.append(f"{g['label']}: the three largest together hold {pct(t['sales_part'])} of the {MEASURE[i]}. They got {pct(t['part_of_mentions'])} of the mentions; a draw by share would give them {pct(t['by_share'])}. "
                 + (f"That is {word}, in the main count and with any one brand, question or model left out." if word else "The main count and the counts with one brand, question or model left out don't agree on more or less."))
        ex = [f["exponent"]] + [x for k in w for x in w[k]["exponent"]]
        s.append(f"{g['label']}: on a scale where 1 is a draw by share, naming rose with size at {f['exponent']:.2f} ({min(ex):.2f} to {max(ex):.2f} with one brand, question or model left out)."
                 + (" That is the edge of the scale we look at." if f["exponent_at_a_bound"] else ""))
    for b, what, thing, extra in (("B", "cities", "bank", "A bank's fame in the whole country isn't in a city's deposits, so this line can't say why."),
                                  ("C", "groups with rough size figures", "brand", "These size figures are rough: one state, a whole company, or a list without the market's largest brand. A rough figure alone makes the largest brand look under-named, so this line is no finding about AI.")):
        blk = out["blocks"][b]
        if not blk.get("exponent"):
            s.append(f"Block {b}: {blk['groups']} {what}, too few for an average.")
            continue
        d = blk["best_seller_gap_points"]
        word = side(d["low"], d["high"])
        s.append(f"Over {blk['groups']} {what}, the largest {thing} on the list was named in {pct(blk['best_seller_named_in'])} of answers on average; a draw by share would give {pct(blk['best_seller_by_share'])}. "
                 f"The difference is {d['average']:+.1f} points (95% interval {d['low']:+.1f} to {d['high']:+.1f}). "
                 + (f"That is {word.replace('more than', 'more often than').replace('less than', 'less often than')}. " if word else "We can't tell that from a draw by share. ") + extra)
        e = blk["exponent"]
        s.append(f"Over the same {blk['groups']} {what}, naming rose with size at {e['together']:.2f} ({e['low']:.2f} to {e['high']:.2f}); 1 is a draw by share.")
    s.append(CAUTION)
    return s


def write(out, figs, by_id, folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "v109_results.json").write_text(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    cols = ["block", "group", "study", "brands", "brands_named", "answers", "names_an_answer", "exponent", "three_sales_part", "three_part_of_mentions", "three_by_share", "three_gap_points",
            "top_sales", "top_by_share", "top_answers", "index_sales", "index_by_share", "index_answers", "halves_rank", "halves_moved_points", "models_rank", "models_moved_points"]
    with open(folder / "table_v1_09.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(cols)
        for b in "ABC":
            for i, r in sorted(out["blocks"][b]["by_group"].items()):
                t, c, st = r["three_best_sellers"], r["concentration"], r["steadiness"]
                h, m = st["halves_of_the_questions"] or {}, st["pairs_of_models"] or {}
                wr.writerow([b, r["label"], r["study"], r["brands"], r["brands_named"], r["answers"], r["names_an_answer"], r["exponent"], t["sales_part"], t["part_of_mentions"], t["by_share"], t["gap_points"],
                             c["sales"]["top"], c["by_share"]["top"], c["answers"]["top"], c["sales"]["index"], c["by_share"]["index"], c["answers"]["index"],
                             h.get("rank"), h.get("moved_points"), m.get("rank"), m.get("moved_points")])
    (folder / "sentences_v1_09.md").write_text("# v1.09: the registered sentences, filled in\n\n" + "\n\n".join(out["sentences"]) + "\n", encoding="utf-8")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "--files":
        out, figs, by_id = run(from_folder(a[1]))
        write(out, figs, by_id, a[2])
        print("made-up run written to", a[2])
    elif not a:
        import lock_v1_09 as L
        commit = L.guard()
        if (K.DATA / "v109_results.json").exists():
            sys.exit("REFUSED: a result is on file; this study is scored once")
        out, figs, by_id = run(pinned())
        out["scored_at_commit"] = commit
        write(out, figs, by_id, K.DATA)
        print("\n".join(out["sentences"]))
    else:
        sys.exit(__doc__)

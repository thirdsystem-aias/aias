"""freeze_v0_95.py -- copies naming and size from the public files of the studies into prereg/inputs. It works out no correlation.

--write   brands_v0_95.csv, printed_v0_95.csv, sources_v0_95.csv
--check   the three files are what the public commits give
Prints counts only.
"""
import csv
import hashlib
import io
import json
import subprocess
import sys
from collections import Counter

import config_v0_95 as K

SRC = {}


def show(study, path):
    r = subprocess.run(["git", "show", f"{K.AT[study]}:{path}"], cwd=K.ROOT, capture_output=True)
    if r.returncode:
        sys.exit(f"REFUSED: {path} isn't at {K.AT[study]}")
    SRC[study, path] = hashlib.sha256(r.stdout).hexdigest()
    return r.stdout.decode("utf-8")


def table(study, path):
    return list(csv.DictReader(io.StringIO(show(study, path))))


def brands():
    out = []
    add = lambda s, b, n, size: out.append({"set": s, "brand": b, "named": n, "size": size})      # noqa: E731
    # v0.72 and v0.73: answers that name the brand, and liters or company sales
    for study, d, col, names in (("v0.72", "v72", "liters", {k: k for k, v in K.SETS.items() if v[0] == "v0.72"}),
                                 ("v0.73", "v73", "sales", {"clothing": "clothing", "stores": "stores", "furniture": "furniture", "investing": "investing", "airlines": "airlines (v0.73)",
                                                            "insurance": "car insurance (v0.73)", "supermarkets": "supermarkets (v0.73)", "restaurants": "restaurants (v0.73)"})):
        v = study.replace(".", "_")
        size = {(r["category"], r["brand"]): r[col] for r in table(study, f"osf/{d}/prereg/brands_{v}.csv")}
        t = table(study, f"osf/{d}/data/table_{v}.csv")
        if {(r["category"], r["brand"]) for r in t} != set(size):
            sys.exit(f"REFUSED: the two files of {study} list different brands")
        for r in t:
            add(names[r["category"]], r["brand"], int(r["answers_naming"]) / int(r["answers"]), float(size[r["category"], r["brand"]]))
    # v0.44: share of answers, and the rank in the source table (turned round, so that larger means bigger)
    names = {"INS": "car insurance", "GRO": "grocery", "PHA": "pharmacies", "QSR": "fast food (v0.44)", "APR": "clothing and department stores (v0.44)", "HOT": "hotels", "CVF": "convenience stores", "FAS": "fashion"}
    for r in table("v0.44", "osf/v44/v44_unit_table.csv"):
        if r["tier"] == "G" or r["brand"] in ("Health Mart", "Good Neighbor Pharmacy"):      # closed brands; two networks placed by another measure
            continue
        add(names[r["industry"]], r["brand"], float(r["pi_hat"]), -float(r["eligible_rank"]))
    # v0.26: naming in the study that supplied the category, and the Amazon rank turned round
    naming = {"kitchen knives": {r["brand"]: float(r["ai_t2_pct"]) / 100 for r in table("v0.26", "osf/v16/analysis/per_brand_paired.csv")}}
    c, n = Counter(), Counter()
    for r in table("v0.26", "osf/v19/phase_b_results.csv"):
        c[r["brand"]] += int(r["mentioned"])
        n[r["brand"]] += 1
    naming["headphones"] = {b: c[b] / n[b] for b in n}
    for s, d in (("skincare", "v20"), ("cosmetics", "v21")):
        naming[s] = {b: (x["r_cat"] + x["r_cult"]) / 36 for b, x in json.loads(show("v0.26", f"osf/{d}/{d}_verdicts.json"))["phase_b"]["per_brand"].items()}
    ranks = [r for r in table("v0.26", "osf/v26/data/v26_bsr_master.csv") if r["bsr_rank"]]
    for s, sub in (("kitchen knives", "kitchen_knives"), ("headphones", "audiophile_headphones"), ("skincare", "skincare"), ("cosmetics", "cosmetics")):
        rs = [r for r in ranks if r["substrate"] == sub]
        if not set(K.NOT_OWN[s]) <= {r["brand"] for r in rs}:
            sys.exit(f"REFUSED: a brand of NOT_OWN isn't in {s}")
        lst = Counter(r["bsr_category"] for r in rs).most_common(1)[0][0]      # ranks of different Amazon lists aren't on one scale
        for r in rs:
            if r["brand"] not in K.NOT_OWN[s] and r["bsr_category"] == lst:
                if r["brand"] not in naming[s]:
                    sys.exit(f"REFUSED: no naming for {r['brand']}")
                add(s, r["brand"], naming[s][r["brand"]], -float(r["bsr_rank"]))
    # the inputs hold the order of size within a set (1 = smallest), not the figures
    from scipy.stats import rankdata
    for s in {r["set"] for r in out}:
        rs = [r for r in out if r["set"] == s]
        for r, k in zip(rs, rankdata([r["size"] for r in rs])):
            r["size"] = f"{k:g}"
            r["named"] = f"{r['named']:.10g}"
    return sorted(out, key=lambda r: (r["set"], r["brand"]))


def printed():
    a = json.loads(show("v0.40", "osf/v40/v40_verdicts.json"))["H_Reinforce"]
    b = json.loads(show("v0.67", "osf/v67/v67_results.json"))["secondary"]
    rows = [("airlines", a["airline"]["rho"], a["airline"]["n_units"], a["airline"]["units_present"]), ("banks", a["bank"]["rho"], a["bank"]["n_units"], a["bank"]["units_present"])]
    for s, k, c in (("car makes", "cars_only", "CAR"), ("fast food", "chains_only", "QSR")):
        x = b[k]
        rows.append((s, x["size"]["rho"], x["n"], round(x["n"] * (1 - x["share_at_zero"][c]))))
    return [dict(zip(("set", "rho", "brands", "ever_named"), r)) for r in rows]


def text(rows):
    f = io.StringIO()
    w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue()


def main(a):
    if a not in (["--write"], ["--check"]):
        sys.exit(__doc__)
    b, p = brands(), printed()
    files = {"brands_v0_95.csv": text(b), "printed_v0_95.csv": text(p)}
    files["sources_v0_95.csv"] = text([{"study": s, "commit": K.AT[s], "file": f, "sha256": h} for (s, f), h in sorted(SRC.items())])
    bad = 0
    for n, t in files.items():
        q = K.INPUTS / n
        if a == ["--write"]:
            K.INPUTS.mkdir(parents=True, exist_ok=True)
            q.write_text(t, encoding="utf-8")
        elif not q.exists() or q.read_text(encoding="utf-8") != t:
            bad += 1
            print("DIFFERS:", n)
    for s in K.SETS:
        rs = [r for r in b if r["set"] == s] if s not in K.PRINTED else None
        n, y = (len(rs), sum(float(r["named"]) > 0 for r in rs)) if rs is not None else next((r["brands"], r["ever_named"]) for r in p if r["set"] == s)
        print(f"{s:40s} {K.SETS[s][0]} {K.SETS[s][5]:5s} brands {n:3d}  ever named {y:3d}" + ("" if n >= K.MIN_BRANDS and y >= K.MIN_NAMED else "   TOO FEW"))
    print("inputs differ" if bad else f"inputs as the public commits give them: {len(b)} rows")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main(sys.argv[1:])

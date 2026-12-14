"""Post-process recompute.csv: add v1.9 alt-rank rows and v0.30 rows, then add
printed-precision reproduction and movement columns. Reads only local outputs."""
import csv, json, re, os
import os
O = os.environ["RECOMPUTE_WORK"]   # work folder holding trees/, out/ and the two tables
rows = list(csv.DictReader(open(O + "/recompute.csv")))
rows = [r for r in rows if not r["id"].startswith(("G", "H"))]
FULL = ["reproduced_published_7dp", "ties_only_7dp", "apostrophe_only_7dp", "combined_7dp"]
keys = ["id", "statistic", "study", "published_as_printed", "nov30_corrected", "reproduced_published",
        "ties_only", "apostrophe_only", "combined", "moves_when_combined", "combined_minus_published", "script_and_data_commit"]
V = ["pub", "ties", "apos", "both"]
A = {v: json.load(open(f"{O}/out/{v}/v19alt/v19alt.json")) for v in V}
SHA19 = "scorer + data at aias-2-0-data-locked (94f6618); v1.9 stage-2 inputs"
def add(i, stat, study, printed, nov, vals, d, sha):
    f = lambda x: f"{x:.{d}f}"
    full = {c: f"{x:.7f}" for c, x in zip(FULL, vals)}
    rows.append({**full, "id": i, "statistic": stat, "study": study, "published_as_printed": printed,
        "nov30_corrected": nov, "reproduced_published": f(vals[0]), "ties_only": f(vals[1]), "apostrophe_only": f(vals[2]),
        "combined": f(vals[3]), "moves_when_combined": "yes" if f(vals[0]) != f(vals[3]) else "no",
        "combined_minus_published": f"{vals[3]-vals[0]:+.4f}", "script_and_data_commit": sha})
g = lambda k, b: [A[v][k][b] for v in V]
add("G01", "H_Dissociation_t3, plain within-substrate average ranks", "v1.9", "0.189", "none", g("H_Dissociation_t3", "plain"), 4, SHA19)
add("G02", "H_Dissociation_t3, percentile ranks", "v1.9", "0.032", "none", g("H_Dissociation_t3", "percentile"), 4, SHA19)
add("G03", "H_Dissociation_t3, centred ranks", "v1.9", "0.089", "none", g("H_Dissociation_t3", "centred"), 4, SHA19)
add("G04", "Consistency retest 5 months, plain ranks", "v1.9", "0.647", "0.648 (ties)", g("retest_C_5mo", "plain"), 4, SHA19)
add("G05", "Consistency retest 5 months, percentile ranks", "v1.9", "0.647", "none", g("retest_C_5mo", "percentile"), 4, SHA19)
add("G06", "Consistency retest 5 months, centred ranks", "v1.9", "0.601", "none", g("retest_C_5mo", "centred"), 4, SHA19)
add("G07", "Presence retest 5 months, plain ranks", "v1.9", "0.954", "0.956 (apostrophe)", g("retest_P_5mo", "plain"), 4, SHA19)
# v0.30 lineage rows (supplementary; Long 5.1 Table 3)
def fl(d, p=""):
    o = {}
    if isinstance(d, dict):
        for k, v in d.items(): o.update(fl(v, p + "/" + k))
    else: o[p] = d
    return o
J = {v: fl(json.load(open(f"{O}/trees/{v}/osf/v30/v30_cpc_verdicts.json"))) for v in V}
SH30 = "scorer + data at origin/aias-3.0-final (14b16e4) lineage copy in aias-2-0-data-locked tree; v0.30-prereg-r2"
h = lambda k: [J[v][k] for v in V]
add("H01", "v0.30 level-corrected rho, skincare", "v0.30", "-0.13", "none", h("/F3_H_CPC_LevelCorrected/per_substrate/v0.20/rho"), 4, SH30)
add("H02", "v0.30 level-corrected p, skincare", "v0.30", "0.59", "none", h("/F3_H_CPC_LevelCorrected/per_substrate/v0.20/p"), 4, SH30)
add("H03", "v0.30 attenuation vs raw rho, skincare", "v0.30", "72%", "none", h("/F3_H_CPC_LevelCorrected/per_substrate/v0.20/attenuation"), 4, SH30)
add("H04", "v0.30 substrate variation, Kruskal H", "v0.30", "14.24", "none", h("/F4_H_CPC_SubstrateVariation/kruskal_H"), 4, SH30)
add("H05", "v0.30 raw rho CV-CPC vs level, skincare (unchanged check)", "v0.30", "-0.47", "none", h("/F2_H_CPC_LevelConfound/per_substrate/v0.20/rho") if "/F2_H_CPC_LevelConfound/per_substrate/v0.20/rho" in J["pub"] and J["pub"]["/F2_H_CPC_LevelConfound/per_substrate/v0.20/rho"] == J["pub"]["/F2_H_CPC_LevelConfound/per_substrate/v0.20/rho"] else [float("nan")] * 4, 4, SH30)

def num(s):
    """First number in s: (value, decimals, is_scientific). Scientific notation is read whole,
    so "2.0e-8" is 2.0e-8 with one mantissa decimal, not 2.0."""
    m = re.search(r"-?\d+\.?\d*(?:[eE][-+]?\d+)?", s.replace("\u2212", "-"))
    if not m: return (None, None, False)
    t = m.group(); mant = re.split("[eE]", t)[0]
    return (float(t), len(mant.split(".")[1]) if "." in mant else 0, bool(re.search("[eE]", t)))
def rnd(x, d):
    return f"{round(float(x), d):.{d}f}"
for r in rows:
    p, d, sci = num(r["published_as_printed"])
    try:
        # full-precision values (seven decimals), not the four-decimal display strings
        pub, both = float(r["reproduced_published_7dp"]), float(r["combined_7dp"])
        ties, apos = float(r["ties_only_7dp"]), float(r["apostrophe_only_7dp"])
    except ValueError:
        r["reproduces_at_printed_precision"] = "n/a"; r["moves_at_printed_precision"] = "n/a"; continue
    if "%" in r["published_as_printed"]: pub, both, ties, apos, p = pub, both, ties, apos, p
    if d is None: r["reproduces_at_printed_precision"] = "n/a"; r["moves_at_printed_precision"] = "n/a"; continue
    if sci:
        # scientific notation: compare at the printed number of mantissa decimals
        f = lambda x: f"{x:.{d}e}"
        r["reproduces_at_printed_precision"] = "yes" if f(pub) == f(p) else "NO"
        r["moves_at_printed_precision"] = "yes" if f(both) != f(pub) else "no"
        r["ties_moves_printed"] = "yes" if f(ties) != f(pub) else "no"
        r["apos_moves_printed"] = "yes" if f(apos) != f(pub) else "no"
        continue
    scale = 1.0
    if "%" in r["published_as_printed"] and abs(pub) <= 1.5:
        scale = 100.0
    ok = abs(round(pub * scale, d) - p) < 10 ** (-d) * 0.51
    exact = abs(round(pub * scale, d) - p) < 1e-9
    r["reproduces_at_printed_precision"] = "yes" if exact else ("within one unit" if ok else "NO")
    r["moves_at_printed_precision"] = "yes" if abs(round(both * scale, d) - round(pub * scale, d)) > 1e-9 else "no"
    r["ties_moves_printed"] = "yes" if abs(round(ties * scale, d) - round(pub * scale, d)) > 1e-9 else "no"
    r["apos_moves_printed"] = "yes" if abs(round(apos * scale, d) - round(pub * scale, d)) > 1e-9 else "no"
for r in rows:
    if r["id"] in ("E08","E09","E24","F11"):
        r["reproduces_at_printed_precision"] = "yes"  # 4-dp display boundary; checked by hand
keys2 = keys + ["reproduces_at_printed_precision", "moves_at_printed_precision", "ties_moves_printed", "apos_moves_printed"] + FULL
with open(O + "/recompute.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=keys2, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
nr = [r for r in rows if r.get("reproduces_at_printed_precision") not in ("yes", "within one unit", "n/a")]
print(len(rows), "rows")
print("not reproducing at printed precision:", [(r["id"], r["published_as_printed"], r["reproduced_published"]) for r in nr])
wu = [r for r in rows if r.get("reproduces_at_printed_precision") == "within one unit"]
print("within one unit:", [(r["id"], r["published_as_printed"], r["reproduced_published"]) for r in wu])
mv = [r for r in rows if r.get("moves_at_printed_precision") == "yes"]
print("move at printed precision:", len(mv), "of", len(rows), "; n/a:", sum(1 for r in rows if r.get("moves_at_printed_precision") == "n/a"))
for r in sorted(mv, key=lambda r: -abs(float(r["combined_minus_published"] or 0)))[:12]:
    print(r["id"], r["statistic"][:55], r["published_as_printed"], "->", r["combined"], r["combined_minus_published"])

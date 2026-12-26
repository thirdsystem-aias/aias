"""make_files_v1_09.py -- a folder of made-up input files for the tests of v1.09.

python3 make_files_v1_09.py OUT [seed] [power]

The lists of brands, the size figures and the questions are the real public ones. Every answer is made up here: a made-up AI
draws names one after another with chances in proportion to size ** power (1 is a draw by share). No real answer is read:
the program refuses to open a file that holds AI answers or their coding.
It also writes OUT/_truth.json: how often each brand of the two named groups was drawn, counted here and not by the kit.
"""
import csv
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config_v1_09 as K       # noqa: E402
import inputs_v1_09 as I       # noqa: E402

MODELS = ("made-up-model-a", "made-up-model-b", "made-up-model-c")
TRAPS = {"United": "Flights within the United States are covered.", "American": "Most North American carriers fly there.", "Alaska": "Several of them fly to Alaska in summer.",
         "Southwest": "Fares are lower in the Southwest region."}


def public(key):
    """A public input that holds no answer, as pinned."""
    if key in I.ANSWERS:
        sys.exit(f"REFUSED: {key} holds answers")
    p = json.loads(K.INPUTS.read_text())["files"][key]
    r = subprocess.run(["git", "show", f"{p['commit']}:{p['path']}"], cwd=K.ROOT, capture_output=True)
    if r.returncode or hashlib.sha256(r.stdout).hexdigest() != p["sha256"]:
        sys.exit(f"REFUSED: {key} is not the pinned file")
    return r.stdout.decode("utf-8")


def table(text):
    return list(csv.DictReader(io.StringIO(text)))


def out_csv(cols, rows):
    b = io.StringIO()
    w = csv.writer(b, lineterminator="\n")
    w.writerow(cols)
    w.writerows(rows)
    return b.getvalue()


def draw(R, names, sizes, k, power):
    """k names, one after another, with chances in proportion to size ** power."""
    w = np.array([sizes[n] for n in names], float)
    keys = power * np.log(w / w.sum()) + R.gumbel(size=len(names))
    return [names[i] for i in np.argsort(-keys)[:max(0, min(k, len(names)))]]


def frames(text):
    out = []
    for line in text.splitlines():
        if line.strip():
            f = json.loads(line).get("frame_id")
            if f is not None and f not in out:
                out.append(f)
    return out


def v40(R, power, files):
    air = [r for r in table(files["v40_airlines"]) if r["in_registry"] == "True"]
    codes = {r["code"] for r in air}
    own = {r["code"]: r for r in air}
    unit = {r["code"]: (r["holder"] if r["holder"] in codes else r["code"]) for r in air}
    usize = {u: float(own[u]["holder_share_pct"]) for u in sorted(set(unit.values()))}
    banks = [r for r in table(files["v40_banks"]) if r["in_registry"] == "True"]
    bsize = {r["HOLDER"]: float(r["share_pct"]) for r in banks}
    bown = {r["HOLDER"]: r for r in banks}
    td = [r["HOLDER"] for r in banks if "TD Bank" in r["aliases"].split("|")][0]
    short_of = {a: r["code"] for r in air for a in r["aliases"].split("|") if a in K.SHORT_AIRLINE}
    probes = [p for p in json.loads(files["v40_probes"])["probes"] if p["kind"] == "recommendation"]
    answers, mentions, raw = [], [], []
    truth = {"airlines_nov": {"main": {}, "full": {}, "short": {}}, "banks_nov": {"main": {}}, "bare_td_rows": 0}

    def count(gid, reading, label):
        truth[gid][reading][label] = truth[gid][reading].get(label, 0) + 1
    cells = [(s, "S0", "recommendation") for s in K.V40_SLOTS] + [("M5X", "S0", "recommendation"), ("C1", "S1", "recommendation"), ("C2", "S0", "status")]
    for slot, cond, kind in cells:
        real = slot in K.V40_SLOTS and cond == "S0" and kind == "recommendation"
        for run in (1, 2, 3):
            for p in probes:
                cid = f"{slot}.{cond}.{kind[:3]}.{run}.{p['probe_id']}"
                text, rows = "Here are some names.\n", []

                def put(entity, alias, kind_of, ambiguous, lead="- ", tail="\n"):
                    nonlocal text
                    text += lead
                    rows.append([cid, slot, cond, run, p["probe_id"], entity, kind_of, alias, len(text), ambiguous, "False", "False"])
                    text += alias + tail
                if p["category"] == "airline":
                    picked = draw(R, sorted(usize), usize, int(R.integers(2, 7)), power)
                    by_full, anyhow = set(), set(picked)
                    for u in picked:
                        al = own[u]["aliases"].split("|")
                        shorts = [a for a in al if a in K.SHORT_AIRLINE]
                        use_short = bool(shorts) and R.random() < 0.5
                        put(u, shorts[0] if use_short else [a for a in al if a not in K.SHORT_AIRLINE][0], "current", "True" if use_short else "False")
                        if not use_short:
                            by_full.add(u)
                    if R.random() < 0.35:                      # a sentence where a short name has another sense
                        word = sorted(TRAPS)[int(R.integers(0, len(TRAPS)))]
                        if word in short_of:
                            before, after = TRAPS[word].split(word, 1)
                            put(unit[short_of[word]], word, "current", "True", lead=before, tail=after + "\n")
                            anyhow.add(unit[short_of[word]])
                    if real:
                        for u in picked:
                            count("airlines_nov", "main", own[u]["name"])
                        for u in by_full:
                            count("airlines_nov", "full", own[u]["name"])
                        for u in anyhow:
                            count("airlines_nov", "short", own[u]["name"])
                else:
                    picked = set(draw(R, sorted(bsize), bsize, int(R.integers(3, 9)), power))
                    for u in sorted(picked):
                        al = [a for a in bown[u]["aliases"].split("|") if a not in K.V40_NEVER]
                        put(u, al[int(R.integers(0, len(al)))], "current", "False")
                    if R.random() < 0.25:                      # Discover counts for Capital One
                        put(K.V40_DISCOVER, "Discover", "control", "True")
                        picked.add(K.V40_CAPITAL_ONE)
                    if R.random() < 0.25:                      # "TD" alone never counts
                        put(td, "TD", "current", "False")
                        truth["bare_td_rows"] += int(real)
                    if R.random() < 0.15:
                        put("GHOST_MADE_UP", "Made-up Savings", "ghost", "False")
                    if real:
                        for u in picked:
                            count("banks_nov", "main", bown[u]["brand"])
                answers.append([cid, "made-up", slot, cond, run, kind, "", p["category"], p["probe_id"], "", len(rows)])
                mentions += rows
                raw.append(json.dumps({"call_id": cid, "text": text}))
    return {"v40_answers": out_csv(["call_id", "arm", "slot", "condition", "run", "kind", "tier", "category", "probe_id", "brand_id", "n_mentions"], answers),
            "v40_mentions": out_csv(["call_id", "slot", "condition", "run", "probe_id", "entity", "kind", "alias", "start", "ambiguous", "gone_flag", "successor_near"], mentions),
            "v40_raw": "\n".join(raw) + "\n"}, truth


def v44(R, power, files):
    rows = []
    qs = [f for f in frames(files["v44_probes"]) if f.startswith("q")]
    for kind in sorted(K.V44_KINDS) + ["HOT"]:
        reg = table(files["v44_" + kind]) if kind in K.V44_KINDS else [{"unit_id": f"HOT{i:02d}", "metric_value": str(i + 1), "tier": "L"} for i in range(9)]
        size = {}
        for r in reg:
            try:
                size[r["unit_id"]] = float(r["metric_value"]) if r["tier"] != "G" else 0.01
            except ValueError:
                size[r["unit_id"]] = 0.01
        for mo in MODELS:
            for run in (1, 2, 3):
                for q in qs:
                    cid = f"{kind}.{mo}.{run}.{q}"
                    picked = set(draw(R, sorted(size), size, int(R.integers(2, 8)), power))
                    rows += [[cid, kind, b, mo, "S0", run, f"{kind}-{q}", q, int(b in picked)] for b in sorted(size)]
    return {"v44_phase_b": out_csv(["call_id", "substrate", "brand", "model", "condition", "run", "probe_id", "frame_id", "mentioned"], rows)}


def lists(R, power, files, key, col, ten):
    brands = table(files[key + "_brands"])
    qs = frames(files[key + "_probes"])
    rows = []
    for cat in sorted({r["category"] for r in brands}):
        size = {r["brand"]: float(r[col]) for r in brands if r["category"] == cat and float(r[col]) > 0}
        for mo in MODELS:
            for run in range(1, 6):
                for q in qs:
                    k = 10 if cat in ten else 5
                    inside = int(R.binomial(k, 0.7))
                    codes = draw(R, sorted(size), size, inside, power) + ["OTHER"] * (k - inside)
                    codes = [codes[i] for i in R.permutation(len(codes))] if R.random() > 0.03 else []
                    rows.append([f"{key}.{cat}.{mo}.{run}.{q}", cat, q, mo, run, 0, "|".join(codes), ""])
    return {key + "_coded": out_csv(["call_id", "category", "question", "model", "run", "cut_off", "codes", "lines"], rows)}


def v71(R, power, files):
    qs = frames(files["v71_probes"])
    present = {}
    for r in table(files["v71_pairs"]):
        if float(r["share"]) > 0:
            present.setdefault(r["city"], {})[r["bank"]] = float(r["share"])
    rows = []
    for c in sorted(r["city"] for r in table(files["v71_cities"])) + [""]:
        size = present.get(c) or {"Made-up National": 1.0, "Made-up Trust": 0.5, "Made-up Savings": 0.2}
        for mo in MODELS:
            for run in (1, 2, 3):
                for q in qs:
                    inside = int(R.binomial(3, 0.75))
                    codes = draw(R, sorted(size), size, inside, power) + [("OTHER", "UNION", "Made-up Local Bank")[int(R.integers(0, 3))] for _ in range(3 - inside)]
                    rows.append([f"v71.{c or 'US'}.{mo}.{run}.{q}", mo, q, c, run, 0, "|".join(codes[i] for i in R.permutation(len(codes))), ""])
    return {"v71_coded": out_csv(["call_id", "model", "question", "city", "run", "cut_off", "codes", "lines"], rows)}


def make(folder, seed=1, power=1.0):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    R = np.random.default_rng([1090002, int(seed)])
    files = {k: public(k) for k in sorted(json.loads(K.INPUTS.read_text())["files"]) if k not in I.ANSWERS and k not in ("v93_counts", "v95_result")}
    a, truth = v40(R, power, files)
    files.update(a)
    files.update(v44(R, power, files))
    files.update(lists(R, power, files, "v72", "liters", ()))
    files.update(lists(R, power, files, "v73", "sales", ("restaurants", "clothing", "furniture", "investing")))
    files.update(v71(R, power, files))
    # made-up stand-ins for the two published figures, so that a made-up run can never be taken for a real one
    files["v93_counts"] = json.dumps({"study": "made up", "categories": {"one": {"cover": 0.11}, "two": {"cover": 0.5}, "three": {"cover": 0.99}}})
    files["v95_result"] = json.dumps({"result": {"sets_in_studies": {"average": 0.5, "low": 0.4, "high": 0.6, "next_low": 0.1, "next_high": 0.9, "sets": 3, "studies": 2}}})
    for k, v in files.items():
        (folder / (k + ".txt")).write_text(v, encoding="utf-8")
    (folder / "_truth.json").write_text(json.dumps(truth, indent=1, sort_keys=True) + "\n")
    return truth


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    make(a[0], int(a[1]) if len(a) > 1 else 1, float(a[2]) if len(a) > 2 else 1.0)
    print("made-up files written to", a[0])

"""inputs_v0_87.py -- types, and the archived answers as naming rates.

rates() opens the real answers' coding. Only score_v0_87.py calls it for a result, after its guard. `python3 inputs_v0_87.py --check` prints how many
answers, brands and situations there are, and nothing about who was named.
"""
import csv
import hashlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

import config_v0_87 as K


def types(name):
    """{category: [(brand, type or None)]}, always in the order of the first set: the rates are stored in it, and the second set lists its brands
    in another order. Brands are matched by name."""
    def read(n):
        return [(r["category"], r["brand"], r["type"] if r["in_test"] == "1" else None)
                for r in csv.DictReader((K.PREREG / n).read_text(encoding="utf-8").splitlines())]
    rows, order = read(name), [x[:2] for x in read("types_v0_87.csv")]
    kind = {(c, b): t for c, b, t in rows}
    if len(kind) != len(rows) or len(rows) != len(order) or set(kind) != set(order):
        raise SystemExit(f"REFUSED: {name} doesn't list the same brands")
    return {c: [(b, kind[k, b]) for k, b in order if k == c] for c in K.CATEGORIES}


def loader():
    """v1.37's input script at its lock, byte for byte, staged in a new folder. It checks every answer file against a pinned SHA-256."""
    pins = json.loads((K.PREREG / "loader_pins_v0_87.json").read_text())
    tmp = Path(tempfile.mkdtemp(prefix="v87_"))
    for p, sha in pins.items():
        b = subprocess.run(["git", "-C", str(K.ROOT), "show", f"{K.C137}:{p}"], capture_output=True, check=True).stdout
        if hashlib.sha256(b).hexdigest() != sha:
            sys.exit(f"REFUSED: {p} differs from its pin")
        (tmp / p).parent.mkdir(parents=True, exist_ok=True)
        (tmp / p).write_bytes(b)
    spec = importlib.util.spec_from_file_location("archive_inputs_v1_37", tmp / "osf/methodology/v1_37/scripts/archive_inputs.py")
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    m.REPO = K.ROOT
    return m


def unit_names(m):
    """{category: {unit code of the coder: brand name of the types file}}"""
    out = {c: {u: d["name"] for u, d in us.items()} for c, us in m.product_registry().items()}
    for c in m.SERVICE:
        out[c] = {}
    for path in [k.split(":", 1)[1] for k in m.PINS if k.startswith(m.C044) and k.endswith(".csv")]:
        for r in csv.DictReader(io.StringIO(m.blob(m.C044, path).decode("utf-8-sig"))):
            if r.get("unit_id") and r.get("industry") in out:
                out[r["industry"]][r["unit_id"]] = r["brand"]
    return out


def to_rates(answers, names, brands):
    """answers: [{model, probe, run, named}] of one category -> (rate[model, brand, situation], situations, models)."""
    models, sits = sorted({a["model"] for a in answers}), sorted({a["probe"] for a in answers})
    at = {b: i for i, b in enumerate(brands)}
    k, n = np.zeros((len(models), len(brands), len(sits))), np.zeros((len(models), len(sits)))
    for a in answers:
        i, s = models.index(a["model"]), sits.index(a["probe"])
        n[i, s] += 1
        for u in a["named"]:
            k[i, at[names[u]], s] += 1
    if len(models) != K.MODELS or (n != K.RUNS).any():
        raise SystemExit("REFUSED: a question lacks answers")
    return k / K.RUNS, sits, models


def rates(coding="corrected"):
    m = loader()
    ans, names, T, out = m.naming(coding), unit_names(m), types("types_v0_87.csv"), {}
    for c in K.CATEGORIES:
        nm = names[c]
        brands = [b for b, _ in T[c]]
        if set(nm.values()) != set(brands) or len(nm) != len(brands):
            raise SystemExit(f"REFUSED: the brands of {c} differ from the types file")
        r, sits, models = to_rates([dict(a, named=set(a["named"])) for a in ans[c]], nm, brands)
        if len(sits) != K.SITUATIONS[c]:
            raise SystemExit(f"REFUSED: {c} has {len(sits)} situations")
        out[c] = (r, sits, models)
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        n = 0
        for c, (r, sits, models) in rates().items():
            n += r.shape[0] * r.shape[2] * K.RUNS
            print(c, "models", len(models), "brands", r.shape[1], "situations", len(sits))
        print("answers", n)

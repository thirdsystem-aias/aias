"""recognition_v0_95.py -- the repeat of v0.95 with recognition in place of naming for v0.26. Runs after the result, once the correction of v0.26 is public.

It reads data/recognition_v0_26.csv, copied from the public correction: set, rho (above zero: bigger brands are recognized more), brands, source (public address).
Sets: kitchen knives, headphones, skincare. Writes data/recognition_repeat_v0_95.json. The first result isn't touched.
"""
import csv
import json
import sys

import config_v0_95 as K
import pool_v0_95 as P
import score_v0_95 as S

THREE = ("kitchen knives", "headphones", "skincare")


def repeat(sets, rows):
    got = {r["set"]: r for r in rows}
    if len(rows) != 3 or set(got) != set(THREE) or not all(r["source"].startswith("https://") for r in rows):
        sys.exit("REFUSED: the file needs the three sets, each with its public address")
    main = [s for s in sets if sets[s]["part"] == "main" and sets[s]["counts"] and s != "cosmetics"]
    alt = {**sets, **{s: {**sets[s], "rho": float(got[s]["rho"]), "brands": int(got[s]["brands"])} for s in THREE}}
    return S.both(alt, main)


def main():
    import lock_v0_95 as L
    L.guard()
    src, first, out = K.DATA / "recognition_v0_26.csv", K.DATA / "v95_verdicts.json", K.DATA / "recognition_repeat_v0_95.json"
    if not first.exists() or not src.exists():
        sys.exit("REFUSED: this repeat waits for the first result and for the public correction of v0.26")
    if out.exists():
        sys.exit(f"REFUSED: {out.name} exists")
    with src.open(encoding="utf-8") as f:
        x = repeat(S.sets(*S.read()), list(csv.DictReader(f)))
    was = json.loads(first.read_text())["result"]
    x["same_sentence"] = (x["average_reading"], x["next_reading"]) == (was["average_reading"], was["next_reading"])
    out.write_text(json.dumps(x, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(x, indent=1))


if __name__ == "__main__":
    main()

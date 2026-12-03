#!/usr/bin/env python3
"""v1.28 draft r0: how many NEW brands could #35 (Coverage identity-load moderator) reach? COUNTS AND A PROJECTION ONLY.

What it reads (git objects only, pinned by commit and SHA-256):
  949be61  osf/methodology/v1_12/v112_unit_table.csv  Paper A's published unit table: `rated` flag, `pi_hat_N3_S0`
  306af42  osf/v44/v44_unit_table.csv                 v0.44's published unit table: `industry`, `tier`, `pi_hat`
What it computes:
  (1) per v0.44 industry, the units that are identity-load ELIGIBLE by v1.19's rule (0 < pi_hat < 1 on the six
      Phase B questions; v1.19 section 6.2); pi_hat is v0.44's published recall Presence, so this is a count of
      eligible brands, not an identity-load value;
  (2) a PROJECTION of how many of them a Coverage collection like Paper A's would rate on Cov* (n_b >= 14 and at
      least 2 panel models), from the share of Paper A's 112 units rated in each band of t4 pi_hat, applied to the
      v0.44 units in the same band; a bootstrap (omnibus units resampled within category; each v0.44 unit then
      rated or not at its band's resampled share) gives an interval and the chance of reaching v1.19's floor
      (45 units in categories with >= 5 units, and >= 3 such categories).
It never computes or prints an identity-load value, a channel split (R_cat, R_cult), a Cov* value or a correlation.
Usage: python3 eligibility_projection_v1_28.py --repo ~/aias --out eligibility_projection_v1_28.json
"""
import argparse
import collections
import csv
import hashlib
import io
import json
import subprocess

import numpy as np

PINS = {
    "paperA_unit_table": ("949be61", "osf/methodology/v1_12/v112_unit_table.csv",
                          "06b7875042ee5f5c17676cab604a9d58ffd1a15102f1edc5d5f075bfd16e97b0"),
    "v44_unit_table": ("306af42", "osf/v44/v44_unit_table.csv",
                       "ed51d2d3b350af4d88a9d5acc9b53743f411176de5fbeb33c8745f07ab68fb8d"),
}
BANDS = [(0.0, 1e-9), (1e-9, 0.05), (0.05, 0.10), (0.10, 0.20), (0.20, 0.30), (0.30, 0.50), (0.50, 1 - 1e-9),
         (1 - 1e-9, 1.01)]
FLOOR_N, FLOOR_PER_CAT, FLOOR_CATS = 45, 5, 3      # v1.19 section 6.3 as its scorer applies it (Paper A's paired())
SEED, DRAWS = 128900, 10000


def blob(repo, commit, path, sha):
    data = subprocess.check_output(["git", "-C", repo, "show", f"{commit}:{path}"])
    got = hashlib.sha256(data).hexdigest()
    if got != sha:
        raise SystemExit(f"REFUSED: {commit}:{path} has SHA-256 {got}, expected {sha}")
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


def band(p):
    for i, (lo, hi) in enumerate(BANDS):
        if lo <= p < hi:
            return i
    raise ValueError(p)


def is_rated(r):
    return str(r["rated"]) in ("1", "True", "true")


def floor_count(counts):
    """v1.19's floor as its scorer applies it: categories with < 5 units leave; n over the rest; >= 3 categories."""
    kept = {c: n for c, n in counts.items() if n >= FLOOR_PER_CAT}
    n = sum(kept.values())
    return n, len(kept), (n >= FLOOR_N and len(kept) >= FLOOR_CATS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    A = blob(a.repo, *PINS["paperA_unit_table"])
    V = blob(a.repo, *PINS["v44_unit_table"])
    omni = [(r["substrate"], band(float(r["pi_hat_N3_S0"])), is_rated(r)) for r in A]
    rate = {}
    for i in range(len(BANDS)):
        xs = [x for x in omni if x[1] == i]
        rate[i] = (sum(x[2] for x in xs), len(xs))
    units = [(r["industry"], r["tier"], float(r["pi_hat"])) for r in V]
    elig = [(ind, band(p)) for ind, tier, p in units if 0 < p < 1]
    per_ind = collections.Counter(ind for ind, _ in elig)
    expect = collections.defaultdict(float)
    for ind, b in elig:
        k, n = rate[b]
        expect[ind] += k / n if n else 0.0
    # bootstrap: omnibus units resampled within category -> band shares; each eligible v0.44 unit drawn at its share
    rng = np.random.default_rng(SEED)
    by_cat = collections.defaultdict(list)
    for s, b, rt in omni:
        by_cat[s].append((b, rt))
    totals, reach = [], 0
    for _ in range(DRAWS):
        kk, nn = np.zeros(len(BANDS)), np.zeros(len(BANDS))
        for s, xs in by_cat.items():
            for j in rng.integers(0, len(xs), len(xs)):
                kk[xs[j][0]] += xs[j][1]
                nn[xs[j][0]] += 1
        shares = np.divide(kk, nn, out=np.zeros(len(BANDS)), where=nn > 0)
        got = collections.Counter(ind for ind, b in elig if rng.random() < shares[b])
        n, ncat, ok = floor_count(got)
        totals.append(n)
        reach += ok
    # leave one omnibus category out of the band shares (expected count only)
    loco = {}
    for out_cat in sorted(by_cat):
        kk, nn = collections.Counter(), collections.Counter()
        for s, b, rt in omni:
            if s != out_cat:
                kk[b] += rt
                nn[b] += 1
        loco[out_cat] = round(sum(kk[b] / nn[b] if nn[b] else 0.0 for _, b in elig), 1)
    t = np.array(totals)
    doc = {
        "what": "counts of identity-load-eligible v0.44 units (0 < pi_hat < 1) and a projection of Cov*-rated ones; "
                "no identity-load value, channel split, Cov* value or correlation is computed",
        "pins": {k: {"commit": v[0], "path": v[1], "sha256": v[2]} for k, v in PINS.items()},
        "bands_pi_hat": [list(b) for b in BANDS],
        "paperA_rated_share_by_t4_pi_band": {str(BANDS[i]): {"rated": rate[i][0], "units": rate[i][1]}
                                             for i in range(len(BANDS))},
        "v44_units": len(units),
        "v44_units_per_industry": dict(sorted(collections.Counter(u[0] for u in units).items())),
        "v44_pi_hat_zero": sum(1 for u in units if u[2] == 0), "v44_pi_hat_one": sum(1 for u in units if u[2] == 1),
        "v44_il_eligible_total": len(elig), "v44_il_eligible_per_industry": dict(sorted(per_ind.items())),
        "projected_eligible_and_rated_per_industry": {k: round(v, 1) for k, v in sorted(expect.items())},
        "projected_eligible_and_rated_total": round(sum(expect.values()), 1),
        "bootstrap": {"seed": SEED, "draws": DRAWS,
                      "n_after_floor_rule_p10_p50_p90": [float(np.percentile(t, q)) for q in (10, 50, 90)],
                      "share_reaching_floor_45_and_3_categories": reach / DRAWS},
        "leave_one_omnibus_category_out_expected_total": loco,
        "floor": {"n": FLOOR_N, "per_category": FLOOR_PER_CAT, "categories": FLOOR_CATS},
    }
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({k: v for k, v in doc.items() if k != "pins"}, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""v0.49 full synthetic dry run (kit test, section 11): mock acquisition -> synthetic BRAND / On-Time / SOD inputs -> scorer.
Nothing real is read except, when both paths are given, v0.40's recorded answers and mention table for parity gate D-P1
(hash-checked). No network, no model call, no money. Output goes to --out-dir (never into the study's `outputs/`)."""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "length_check"))
sys.dont_write_bytecode = True

import acquire_v0_49 as ACQ  # noqa: E402
import build_ma2_join_v0_49 as J  # noqa: E402
import build_pa_v0_49 as BPA  # noqa: E402
import score_v0_49 as S  # noqa: E402
import v49_coding as C  # noqa: E402
import v49_synth as SY  # noqa: E402

MONTHS = [f"2025-{m:02d}" for m in range(8, 13)] + [f"2026-{m:02d}" for m in range(1, 8)]


def build_inputs(out_dir, world, seed=3):
    out = Path(out_dir)
    coder = C.get_coder()
    join = J.read_join(HERE / "frozen" / "ma2_join_v0_49.csv")
    xlsx = out / "synthetic_brand.xlsx"
    truth_ma2 = SY.synth_brand_xlsx(xlsx, join, world, seed=seed)
    # the scorer pins the real BRAND hash; a synthetic file cannot match it, so the dry run swaps the pin for this call
    ont = out / "ontime"
    truth_air = SY.synth_ontime(ont, MONTHS, coder)
    truth_bank, sod_main, sod_cty = SY.synth_sod(out / "sod", coder)
    win = out / "pa_window_synthetic.json"
    BPA.write_window(ont, win)
    return {"brand_xlsx": str(xlsx), "ontime_dir": str(ont), "window": str(win), "sod_main": str(sod_main), "county": str(sod_cty),
            "join": str(HERE / "frozen" / "ma2_join_v0_49.csv")}, {"ma2": truth_ma2, "air": truth_air, "bank": truth_bank}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--v40-raw")
    ap.add_argument("--v40-mentions")
    ap.add_argument("--persona-sd", type=float, default=0.0)
    ap.add_argument("--seed", type=int, default=11)
    a = ap.parse_args(argv)
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    world = SY.World(seed=a.seed, persona_sd=a.persona_sd)
    summary, _calls = ACQ.mock_run(out / "acquire", world, crash=True, log=lambda *x: None)
    inputs, truth = build_inputs(out, world)
    old = S.BRAND_SHA256
    S.BRAND_SHA256 = S.sha256_file(inputs["brand_xlsx"])
    try:
        cfg = dict(inputs, raw=str(out / "acquire" / "v49_raw.jsonl"), probes=str(HERE / "probes_v0_49.jsonl"),
                   v40_raw=a.v40_raw, v40_mentions=a.v40_mentions, out_dir=str(out / "scored"))
        res = S.score(cfg)
    finally:
        S.BRAND_SHA256 = old
    (out / "dry_run_summary.json").write_text(json.dumps({
        "kind": "v0_49_synthetic_dry_run", "synthetic": True, "seed": a.seed, "persona_sd": a.persona_sd,
        "acquire": {k: summary[k] for k in ("calls_recorded", "calls_ok", "mc_complete", "g1_ok", "spend_usd_collection")},
        "parity_gates": res.get("parity_gates"), "family_discriminant": res.get("family_discriminant"),
        "persona": res.get("persona", {}).get("verdicts")}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"parity_gates": res.get("parity_gates"), "family_discriminant": res.get("family_discriminant"),
                      "persona": res.get("persona", {}).get("verdicts"), "gates": res.get("gates")}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

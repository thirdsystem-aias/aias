"""v1.29 DRAFT r2 (review R43 SF4): the chance that set building completes, as a function of the per-round failure
probability q of a new sentence. ESTIMATE under a stated assumption: every new sentence fails independently with
probability q in each of the 3 rounds, so a slot is still open after round 3 with probability q**3 and all 70 slots
fill with probability (1 - q**3) ** 70. No network, no model. Usage: python3 -I void_risk_v1_29.py <out.json>"""
import json
import sys

ROUNDS, SLOTS = 3, 70
QS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40]


def complete_probability(q, rounds=ROUNDS, slots=SLOTS):
    return (1.0 - q ** rounds) ** slots


def main(out_path):
    rows = [{"q": q, "slot_open_after_3_rounds": q ** ROUNDS, "set_completes": complete_probability(q)} for q in QS]
    doc = {"phase": "v1.29", "draft": "r2", "label": "ESTIMATE (independence assumption stated in the docstring)",
           "rounds": ROUNDS, "slots": SLOTS, "rows": rows,
           "trial_threshold_round1_fail_share": 0.20}
    with open(out_path, "w") as fh:
        json.dump(doc, fh, indent=1)
        fh.write("\n")
    for r in rows:
        print(f"q={r['q']:.2f}  open={r['slot_open_after_3_rounds']:.4f}  completes={r['set_completes']:.3f}")


if __name__ == "__main__":
    main(sys.argv[1])

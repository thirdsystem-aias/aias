"""agree_readings_v0_96.py -- the two readings of the expectations, set side by side by id. Prints no result of a test and no hit. Writes agreement_readings_v0_96.json."""
import csv, json, sys
from pathlib import Path
P = Path(__file__).resolve().parent; sys.path.insert(0, str(P.parent / "scripts"))
import score_v0_96 as K
A, C = (K.load(P / f"coding_{x}_v0_96.csv") for x in "ac"); c = {r["id"]: r for r in C}
g = lambda x: " or ".join(sorted(x.split(" or "))); pairs = [(g(r["expected"]), g(c[r["id"]]["expected"])) for r in A]
n = len(pairs); po = sum(a == b for a, b in pairs) / n; pe = sum(sum(a == k for a, _ in pairs) * sum(b == k for _, b in pairs) for k in {a for a, _ in pairs}) / n / n
J = K.main_set(K.joined(A, C)); one = K.main_set(A); two = K.main_set([{**r, "expected": c[r["id"]]["expected"]} for r in A])
out = {"tests": n, "same": sum(a == b for a, b in pairs), "share": round(po, 3), "kappa": round((po - pe) / (1 - pe), 3),
       "main_set_first_alone": len(one), "main_set_second_alone": len(two), "main_set": len(J), "studies": len({r["study"] for r in J}), "other_than_a_plain_yes": sum(r["expected"] != "YES" for r in J),
       "new": sum(r["known"] == "NEW" for r in J), "left_out_of_the_main_set": sorted({r["id"] + " " + r["study"] + " " + r["test"] for r in one + two if r["id"] not in {j["id"] for j in J}}),
       "all_differences": [{"id": r["id"], "study": r["study"], "test": r["test"], "first": r["expected"], "second": c[r["id"]]["expected"]} for r in A if not K.same(r["expected"], c[r["id"]]["expected"])]}
(P / "agreement_readings_v0_96.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps({k: v for k, v in out.items() if k != "all_differences"}, indent=1))

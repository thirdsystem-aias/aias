"""Lane G: v0.35 section 3.4 t2 phantom transitions. t1 flags and analyzability from the deposited
v35_phantom_roster.csv; t1/t2 recall vectors from v41_three_wave_table.csv (same lineage)."""
import csv, ast, sys
ros = {(r["substrate"], r["brand"]): r for r in csv.DictReader(open(sys.argv[1]))}
k = {}
for r in csv.DictReader(open(sys.argv[2])):
    k[(r["wave"], r["substrate"], r["brand"])] = ast.literal_eval(r["k_per_model"])
fl = [u for u, r in ros.items() if r["flagged"] == "True"]
print("flagged", len(fl), "t1 analyzable", sum(ros[u]["analyzable"] == "True" for u in fl))
chk = [u for u in fl if (sum(k[("t1",) + u]) > 0) != (ros[u]["analyzable"] == "True")]
print("t1 table vs roster analyzability mismatches:", chk)
gain = [u for u in fl if sum(k[("t1",) + u]) == 0 and sum(k[("t2",) + u]) > 0]
drop = [u for u in fl if sum(k[("t1",) + u]) > 0 and sum(k[("t2",) + u]) == 0]
t2a = sum(sum(k[("t2",) + u]) > 0 for u in fl)
print("t1 all-zero -> t2 non-zero:", len(gain), gain)
print("t1 analyzable -> t2 all-zero:", len(drop), drop)
print("t2 analyzable phantoms:", t2a)

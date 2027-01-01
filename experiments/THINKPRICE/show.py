import json, sys
L = [json.loads(x) for x in open(sys.argv[1])]; S = sum(d["S"] for d in L); tb = sum(d["tables"] for d in L) / S; print(len(L), "worlds, tables", round(tb, 4))
for e in [k for k in L[0] if k not in ("seed", "tables", "S")]:
    h = sum(d[e][0] for d in L) / S; b = sum(d[e][1] for d in L) / S; print(f"K = M + {e:>4}: head {h:.3f} of S, paid {b:.3f}, false laws {sum(d[e][3] for d in L)} of {sum(d[e][2] for d in L)}, fell back in {sum(d[e][4] for d in L)} | total at p = .1/.3/.5/1: " + " ".join(f"{tb + b + p * h:.3f}" for p in (.1, .3, .5, 1)) + f" | breaks even at p = {(1 - tb - b) / h:.2f}")

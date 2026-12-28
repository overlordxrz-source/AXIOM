"""20 valid random drawing pairs (paired / concurrent, same matroid checked), all support patterns in 3 and 4 unknowns tested for realisability"""
import random, sys
from rev23 import *
r = random.Random(int(sys.argv[1])); want = int(sys.argv[2]); got = skipped = 0; pats = None; res = {3: [0, 0, 0], 4: [0, 0, 0]}
while got < want:
    V1, V2 = nine(r, False), nine(r, True); M1, M2 = matroid(V1), matroid(V2)
    if not (lines_ok(M1) and lines_ok(M2) and M1 == M2): skipped += 1; continue
    got += 1
    if pats is None: pats = {m: all_patterns(M1, 9, m, list(range(9))) for m in (3, 4)}
    for m in (3, 4):
        res[m][0] += len(pats[m]); res[m][1] += sum(realisable(V1, pt, m) for pt in pats[m]); res[m][2] += sum(realisable(V2, pt, m) for pt in pats[m])
print("valid draws", got, "skipped (extra coincidence)", skipped, "| patterns per draw m=3:", len(pats[3]), "m=4:", len(pats[4]))
for m in (3, 4): print("m=%d: pattern tests %d, realisable from paired %d, from concurrent %d" % (m, *res[m]))

import sys, random, itertools, time
import numpy as np
sys.path.insert(0, '.')
from freebits import Cube
from finite import World
n = 4; P = 16; NF = 1 << P
t0 = time.time(); G = np.arange(NF, dtype=np.uint64); cube = Cube(n, G); print("cube built", round(time.time() - t0, 1), flush=True)
cube4 = list(itertools.product((0, 1), repeat=4))
# my point index p: bit i = variable i. World instance k = cube4[k] = (x0,x1,x2,x3) -> p = sum x_i << i
pidx = [sum(x[i] << i for i in range(4)) for x in cube4]
W = World(cube4); rng = random.Random(7); bad = 0; t1 = time.time()
fs = [rng.randrange(1, NF - 1) for _ in range(12)]
for f in fs:
    A, B, C, EF, EG, ex, exb = cube.pair_stats(f)
    for g in [rng.randrange(1, NF - 1) for _ in range(25)]:
        ft = tuple((f >> pidx[k]) & 1 for k in range(16)); gt = tuple((g >> pidx[k]) & 1 for k in range(16))
        w = W.costs(ft, gt); mine = (A, int(B[g]), int(C[g]), int(EF[g]), int(EG[g]))
        if w != mine: bad += 1; print("MISMATCH", f, g, w, mine)
print("crosscheck 300 random 4-bit pairs, vectorised DP vs instance-set minimax: mismatches", bad, "secs per f", round((time.time() - t1) / 12, 2))
# the note's pair in my encoding
f4 = (1, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0); g4 = (1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0)
fi = sum(f4[k] << pidx[k] for k in range(16)); gi = sum(g4[k] << pidx[k] for k in range(16))
A, B, C, EF, EG, ex, exb = cube.pair_stats(fi); print("note's pair via DP:", (A, int(B[gi]), int(C[gi]), int(EF[gi]), int(EG[gi])))

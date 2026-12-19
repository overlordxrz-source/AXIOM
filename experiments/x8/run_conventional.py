"""Conventional arm: HiGHS on the natural MILP, n = 12, 5 instances per family, 20 s limit; and per-use cost of the
'told' textbook rule (S-full rule that attains the best cost). usage: run_conventional.py OUT.jsonl"""
import sys, json, time, zlib, numpy as np
sys.path.insert(0, 'experiments/x8'); sys.path.insert(0, 'experiments/x8/heldout')
import specialists_full
from train_families import FAMILIES
from heldout_families import HELDOUT
out = open(sys.argv[1], 'a')
for fid, F in {**FAMILIES, **HELDOUT}.items():
    rng = np.random.default_rng([20261220, 9, zlib.crc32(fid.encode())])
    for k in range(5):
        I = F.gen(12, rng); r = F.milp(I, 20); t = time.perf_counter(); C = specialists_full.candidates_full(I, F.cost)
        best = (float('inf'), None, None)
        for c in C:
            t = time.perf_counter(); s = specialists_full.run_full(c, I, F.cost); dt = time.perf_counter() - t; v = F.cost(I, s)
            if v < best[0] - 1e-9: best = (v, str(c), dt)
        out.write(json.dumps(dict(fam=fid, k=k, highs_s=round(r['s'], 3), proven=bool(r['proven']), highs_obj=r['obj'], nodes=r['nodes'], rule=best[1], rule_obj=best[0], rule_s=best[2])) + '\n'); out.flush()

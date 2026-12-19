# Extended check: REFERENCE vs proven F.milp optimum on 40 seeds x n in {6,7,8} per family (seeds disjoint from
# check_reference's). Prints one SUMMARY line per family.
import sys, numpy as np
from train_families import FAMILIES
from dsl import REFERENCE, run, TOL
for fid, F in FAMILIES.items():
    ok = tot = unproven = 0; worst = 0.0
    for n in (6, 7, 8):
        for sd in range(40):
            inst = F.gen(n, np.random.default_rng(77_000 + 100 * n + sd))
            r = F.milp(inst, 60.0); c = F.cost(inst, run(REFERENCE[fid], inst)); tot += 1
            if not r['proven']: unproven += 1; continue
            worst = max(worst, c - r['obj']); ok += abs(c - r['obj']) <= TOL
    print(f'SUMMARY {fid}: matched {ok}/{tot} proven; unproven={unproven}; worst ref-milp={worst:.3g}', flush=True)

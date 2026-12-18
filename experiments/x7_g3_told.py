"""X7 G3: the 'told' ceiling. Same givens as X7 G2's search part (replayed from seed 7720), plus a finer grid on a
fresh seed. For each instance: is the completion unique when the solver is TOLD the table is a relabelled copy of
O (experiments/x7_told.py, exact)?  Compared with G1 deduction (untold) on the same givens.
Usage: python experiments/x7_g3_told.py OUT.jsonl"""
import json, sys, time
import numpy as np
sys.path.insert(0, 'experiments')
from x7_g1_forcing import cube_group, relabel, givens, deduce
from x7_told import told_status, told_table, automorphism_count


def run_one(T, G, O, aut, out, **meta):
    t0 = time.time()
    st, c = told_status(G, O, aut)
    eq = None
    if st == 'unique':
        S = told_table(G, O); eq = bool((S == T).all())
    _, ded = deduce(G, 24)
    out.write(json.dumps(dict(meta, told=st, sigma=c, unique_equals_T=eq, deduced=ded,
                              secs=round(time.time() - t0, 3))) + '\n'); out.flush()


def main():
    out = open(sys.argv[1], 'x')
    O = cube_group(); aut = automorphism_count(O); assert aut == 24
    # (A) G2's exact search instances: replay seed 7720 in G2's order (relabel, then givens)
    rng = np.random.default_rng(7720)
    for f in [.04, .05, .06, .075, .10]:
        for k in range(10):
            T = relabel(O, rng); G = givens(T, f, rng)
            run_one(T, G, O, aut, out, part='paired_G2', frac=f, draw=k)
    # (B) finer grid, fresh seed
    rng = np.random.default_rng(7730)
    for f in [.01, .02, .03, .04, .05]:
        for k in range(20):
            T = relabel(O, rng); G = givens(T, f, rng)
            run_one(T, G, O, aut, out, part='grid', frac=f, draw=k)
    out.close()


if __name__ == '__main__':
    main()

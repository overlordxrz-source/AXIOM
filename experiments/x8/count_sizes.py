"""How many programs of the family's solution type exist per size in the frozen DSL? Counts only (no storage), so the
size cap of 7 used in count_library_reach.py can be told apart from inexpressibility. Dynamic programme over type
counts; pruning is NOT applied, so every count is an upper bound on what enumerate_programs yields; the unpruned DP is
checked against dsl.count_programs(prune=False) at sizes <= 6.
Forecast (before running): T7 (reference size 10) needs < 200,000 programs: p = .6; H4 size 12 needs > 1e8: p = .9."""
import sys, numpy as np, collections
sys.path.insert(0, 'experiments/x8'); sys.path.insert(0, 'experiments/x8/heldout')
import dsl
from train_families import FAMILIES
from heldout_families import HELDOUT
def counts(inst, S):
    b = {1: {t: len(v) for t, v in dsl._leaves(inst, ()).items()}}
    for s in range(2, S + 1):
        c = collections.Counter()
        for op, sl in dsl.SIGS.items():
            for a, o in sl:
                for sp in dsl._compositions(s - 1, len(a)):
                    k = 1
                    for z, t in zip(sp, a): k *= b[z].get(t, 0)
                    c[o] += k
        b[s] = {t: c[t] for t in dsl.TYPES}
    return b
for fid, F in {**FAMILIES, **HELDOUT}.items():
    if F.sol_type not in dsl.SOL_TYPE: print(fid, 'solution type not in DSL'); continue
    I = F.gen(7, np.random.default_rng(1)); b = counts(I, 13); w = dsl.SOL_TYPE[F.sol_type]
    chk = dsl.count_programs(I, 5, prune=False); assert all(chk[s][t] == b[s][t] for s in chk for t in chk[s]), fid
    pr = dsl.count_programs(I, 6); ref = dsl.size(dsl.REFERENCE[fid]) if fid in dsl.REFERENCE else {'H3': 10, 'H4': 12}.get(fid)
    cum = np.cumsum([b[s][w] for s in range(1, 14)])
    print(fid, w, 'known program size', ref, '| cumulative unpruned <=s:', ' '.join(f'{s}:{cum[s-1]:.3g}' for s in range(5, 14)), '| pruned <=6:', sum(pr[s][w] for s in pr), flush=True)

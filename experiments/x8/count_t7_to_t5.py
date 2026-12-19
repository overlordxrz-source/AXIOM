"""Count before build (TRAINING families only): if T7's rule has been learned, how large is the space in which T5's
rule sits? Library = schemas of every subterm of T7's found program, re-bound to T5's attributes (engine rules).
Upper bounds (unpruned DP). Also the reverse: T7 after T5. Nothing held out is touched."""
import sys, numpy as np, collections
sys.path.insert(0, 'experiments/x8')
import dsl, engine
from train_families import FAMILIES
def cum(inst, S, lib, w):
    b = {1: {t: len(v) for t, v in dsl._leaves(inst, lib).items()}}
    for s in range(2, S + 1):
        c = collections.Counter()
        for op, sl in dsl.SIGS.items():
            for a, o in sl:
                for sp in dsl._compositions(s - 1, len(a)):
                    k = 1
                    for z, t in zip(sp, a): k *= b[z].get(t, 0)
                    c[o] += k
        b[s] = {t: c[t] for t in dsl.TYPES}
    return np.cumsum([b[s][w] for s in range(1, S + 1)])
for src, dst in (('T7', 'T5'), ('T5', 'T7')):
    I = FAMILIES[dst].gen(7, np.random.default_rng(1)); es = engine.schemas_of(dsl.REFERENCE[src])
    lib = tuple(dict.fromkeys(q for e in es for q in engine.instantiate(e, I)))
    for name, L in (('none', ()), (f'all {len(es)} schemas of {src}', lib)):
        c = cum(I, 13, L, 'Subset'); print(f'{src}->{dst} library {name} ({len(L)} bound): cumulative Subset programs', ' '.join(f'{s}:{c[s-1]:.3g}' for s in range(5, 14)))
    for e in es: print('    schema', e[0])

"""Same program sequence as dsl.enumerate_programs, without building banks that the target type cannot use at the
final levels. The frozen dsl.py is imported, not changed. check() compares sequences with the frozen enumerator."""
import itertools, sys
sys.path.insert(0, 'experiments/x8')
import dsl
def enumerate_programs(inst, max_size, library=(), out_type=None):
    want = out_type or dsl.SOL_TYPE[inst['sol_type']]; lv = dsl._leaves(inst, tuple(library)); bank = {}
    def gen(t, s):
        if s == 1: yield from lv[t]; return
        for op, sl in dsl.SIGS.items():
            for a, o in sl:
                if o != t: continue
                for sp in dsl._compositions(s - 1, len(a)):
                    pools = [get(u, z) for u, z in zip(a, sp)]
                    if any(not p for p in pools): continue
                    for args in itertools.product(*pools):
                        if not dsl._pruned(op, args): yield (op,) + args
    def get(t, s):
        if (t, s) not in bank: bank[t, s] = list(gen(t, s))
        return bank[t, s]
    for s in range(1, max_size + 1): yield from gen(want, s)
def check():
    import numpy as np
    from train_families import FAMILIES
    for fid, F in FAMILIES.items():
        I = F.gen(7, np.random.default_rng(1)); R = dsl.REFERENCE[fid]
        libs = [(), tuple(q for q, t in dsl.subterms(R) if dsl.size(q) >= 2)]
        for L in libs:
            for S in ((7, 7) if F.sol_type != 'perm' else (6, 6))[:1]:
                a = list(dsl.enumerate_programs(I, S, library=L)); b = list(enumerate_programs(I, S, library=L))
                assert a == b, (fid, len(a), len(b)); print(fid, 'lib', len(L), 'size', S, 'programs', len(a), 'identical sequence')
if __name__ == '__main__': check()

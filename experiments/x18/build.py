"""X18: raw extraction -> numbers. Names are used only for order, families, files and the copy rule."""
import sys, functools, numpy as np
sys.setrecursionlimit(100000); raw = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])]; T = {r[3]: r for r in raw}
sel = lambda r: r[4] == 'false' and int(r[2]) > 0 and (r[1].startswith('Init.Data.') or r[1].startswith('Std.Data.'))
P = sorted((r for r in raw if sel(r)), key=lambda r: (int(r[0]), int(r[2]), r[3])); pos = {r[3]: i for i, r in enumerate(P)}
@functools.lru_cache(None)
def need(n):
    o = set()
    for c in T[n][7].split(',') if n in T else ():
        if c in pos: o.add(c)
        elif c in T and T[c][4] == 'true' and c != n: o |= need(c)
    return frozenset(o - {n})
NUM = 'Nat Int Fin BitVec UInt SInt Rat Dyadic Char Bool'.split(); SEQ = 'List Array Vector ByteArray Range Iterators Slice Option String'.split()
MAP = 'DTreeMap TreeMap TreeSet ExtDTreeMap ExtTreeMap ExtTreeSet DHashMap HashMap HashSet ExtDHashMap ExtHashMap ExtHashSet Internal'.split()
def fam(m): f = m.split('.')[2]; return 0 if f in NUM else 1 if f in SEQ else 2 if f in MAP else 3
sy = {}; ST, DD, F, M, cp, cn = [], [], [], [], [], []; seen, names = set(), set()
for i, r in enumerate(P):
    s = [x.rsplit('*', 1) for x in r[6].split(',') if x]; ST.append([sy.setdefault(a, len(sy)) for a, _ in s]); DD.append(sorted(j for j in (pos[c] for c in need(r[3])) if j < i))
    k = (r[3].split('.')[-1], tuple(sorted(int(b) for _, b in s))); cp.append(k in seen); seen.add(k); cn.append(k[0] in names); names.add(k[0]); F.append(fam(r[1])); M.append(int(r[0]))
fl = lambda L: (np.concatenate([np.array(x, np.int32) for x in L]), np.cumsum([0] + [len(x) for x in L]))
a, b = fl(ST); c, d = fl(DD); np.savez_compressed(sys.argv[2], S=a, Sp=b, D=c, Dp=d, fam=np.array(F, np.int8), mod=np.array(M, np.int32), copy=np.array(cp), samename=np.array(cn))
q = np.where((np.diff(d) >= 2) & ~np.array(cp) & (np.array(F) < 3))[0]; f = np.array(F)[q]; print(len(P), 'facts;', len(q), 'problems;', 'files', len(set(np.array(M)[q])))
for g in range(3): w = np.where(f == g)[0]; oth = np.cumsum(f != g)[w]; print('family', g, 'problems', len(w), '; earlier other-family problems at its 10/50/90% point', [int(x) for x in np.percentile(oth, [10, 50, 90])], '; with at least 1000:', int((oth >= 1000).sum()))

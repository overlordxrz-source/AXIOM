"""Ranges by leaving out one function (and one file type) for: bytes weighted per pair, bytes with a text home, binary home. And whole numbers with the exact judge."""
import sys, numpy as np
from own import *
import extra_path
import worlds as V
S = sys.argv[1]; d, O, inv = load(S, 'bytes'); kind = d['kind']; ks, I, J, C, n = counts(O, kind); FN = sorted({x for a in d['names'] for x in a.split(' of ')}); T = 25
def one(keep, sel, wt, ks=ks, C=C, n=n, kind=kind, O=O, s=5): x = summary(starts(O, kind, ks, I, J, C, n, s, T, np.random.default_rng(5), keep), sel, wt); return x[0] - x[1][3], x[2]
def has(fn): m = np.zeros(len(O), bool); m[inv[[i for i, x in enumerate(d['names']) if fn not in x.split(' of ')]]] = True; return np.flatnonzero(m[I] & m[J])
txt = [ks.index('.py'), ks.index('.json')]; bi = [i for i in range(len(ks)) if i not in txt]
for name, sel, wt in (('per pair', None, 'pair'), ('home text, per start', txt, 'start'), ('home binary, per start', bi, 'start')):
    for s in (5, 30):
        b = one(None, sel, wt, s=s); f = [one(has(x), sel, wt, s=s)[0] for x in FN]; f = np.array(f); se = np.sqrt((len(f) - 1) / len(f) * ((f - f.mean()) ** 2).sum()); k = []
        for a in range(len(ks)):
            m = np.arange(len(ks)) != a; q = np.isin(kind, np.array(ks)[m]); sl = None if sel is None else [i - (i > a) for i in sel if i != a]; k.append(one(np.flatnonzero(C[:, m].sum(1) > 0), sl, wt, [x for x, y in zip(ks, m) if y], C[:, m], n[m], kind[q], O[:, q], s)[0])
        print(f'bytes, {name}, after {s}: worth {b[1]:.1f}, minus ten {b[0]:+.2f} +-{1.96 * se:.2f} (functions); leaving out one file type: {min(k):+.2f} to {max(k):+.2f}', flush=True)
L = V.collect(0); import os; obj, kind = [], []
for e in V.TEXT:
    k, seen = [], set()
    for h, p in L.get(e, []):
        try:
            if not 200 <= os.path.getsize(p) < 3e6: continue
            raw = open(p, 'rb').read()
        except OSError: continue
        x = V.cut('numbers', raw, np.random.default_rng(int(h[:12], 16)))
        if x is not None and x not in seen: seen.add(x); k.append(x)
        if len(k) == V.EACH: break
    if len(k) >= 85: obj += k; kind += [e] * len(k)
kind = np.array(kind); O = np.unique(V.code(V.answers('numbers', obj)[0]), axis=0); ks, I, J, C, n = counts(O, kind)
for s in (5, 30): x = summary(starts(O, kind, ks, I, J, C, n, s, 40, np.random.default_rng(5))); print(f'whole numbers after {s}: worth {x[2]:.1f}, one other {x[0]:.3f}, home', x[1].round(2))

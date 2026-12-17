"""Independent recount of AX24 from raw prediction bytes. Own encoder and operation code; no import from experiments/."""
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import numpy as np
d = Path('results/AX24'); edges = list(combinations(range(6), 2)); BYTES = 2*4096*2
H = dict(I=lambda b,c,d,e: 0, A=lambda b,c,d,e: b*c, C=lambda b,c,d,e: b*(c+d+e >= 2), D=lambda b,c,d,e: b*((c+d+e) % 2),
         G=lambda b,c,d,e: (b+c+d*e) % 2, E=lambda b,c,d,e: (b+c) % 2, F=lambda b,c,d,e: (b+c+d+e) % 2)
held = np.random.default_rng(2400).permutation(2**15)[:4096]
Z = np.array([[int(i) >> k & 1 for k in range(15)] for i in held])
def wires(seed):
    g = np.random.default_rng(seed+500); p = g.permutation(15); L, R = sorted(p[:7]), sorted(p[7:])
    return L, R, [g.permutation(L)[:4] for _ in R]
def physical(cell, seed):
    if cell == 'X':
        v = np.random.default_rng(99).permutation(2**15)[held]
        return np.array([[int(i) >> k & 1 for k in range(15)] for i in v])
    L, R, src = wires(seed); X = Z.copy()
    for j, s in zip(R, src):
        X[:, j] = (Z[:, j]+np.asarray(H[cell](*Z[:, s].T))) % 2
    return X
def act(X, g):
    Y = np.empty_like(X)
    for k, (i, j) in enumerate(edges): Y[:, edges.index(tuple(sorted((g[i], g[j]))))] = X[:, k]
    return Y
src = sha256(Path('experiments/ax24.py').read_bytes()).hexdigest(); n = 0; cpu = {}
for m in 'HT':
    rows = [json.loads(x) for x in (d/f'{m}.jsonl').read_text().splitlines()]; raw = (d/f'{m}.pred').read_bytes()
    assert rows[0]['source'] == src and rows[0]['steps'] == 4000 and len(raw) == 51*BYTES
    by = {}
    for i, r in enumerate(rows[1:-1]):
        b = raw[i*BYTES:(i+1)*BYTES]; assert sha256(b).hexdigest() == r['predictions_sha256']
        P = np.unpackbits(np.frombuffer(b, np.uint8).reshape(2, 4096, 2), axis=2)[:, :, :15]
        X = physical(r['cell'], r['seed']); L, R, _ = wires(r['seed'])
        Y = [act(X, g) for g in ([1,2,3,4,5,0], [1,0,2,3,4,5])]
        mask = np.zeros((1, 15), int); mask[:, R] = 1; M = [act(mask, g)[0] == 1 for g in ([1,2,3,4,5,0], [1,0,2,3,4,5])]
        mixed = np.mean([(P[o] == Y[o])[:, M[o]].mean() for o in (0, 1)]); exact = np.mean([(P[o] == Y[o]).all(1).mean() for o in (0, 1)])
        assert abs(mixed-r['held']['mixed']) < 1e-12 and abs(exact-r['held']['exact']) < 1e-12
        assert [c[0] for c in r['curve']] == list(range(100, 4001, 100)); n += 1
        by.setdefault(r['seed'], set()).add((r['initial'])); by.setdefault((r['seed'], r['twin']), set()).add(r['rows']); cpu[m] = cpu.get(m, 0)+r['cpu']
    assert all(len(v) == 1 for v in by.values())   # one initialization per seed, one batch sequence per seed and twin flag
    for c in 'DGEF':
        q = [r for r in rows[1:-1] if r['cell'] == c and not r['twin']]
        print(m, c, 'post-hoc final held mixed', [round(r['held']['mixed'], 3) for r in q], 'train mixed', [round(r['train_fit']['mixed'], 3) for r in q])
print('runs recounted', n, 'cpu minutes', {k: round(v/60, 1) for k, v in cpu.items()})
def average_reads(h):
    """Post hoc: least expected number of reads over decision trees for a XOR h, uniform bits."""
    @lru_cache(None)
    def f(known):
        k = dict(known); free = [i for i in range(5) if i not in k]
        vals = {(a+h(b, c, d, e)) % 2 for a in (0,1) for b in (0,1) for c in (0,1) for d in (0,1) for e in (0,1)
                if all((a,b,c,d,e)[i] == v for i, v in k.items())}
        return 0 if len(vals) == 1 else 1+min(sum(f(tuple(sorted([*known, (i, v)]))) for v in (0, 1))/2 for i in free)
    return f(())
print('post-hoc average reads', {c: average_reads(h) for c, h in H.items()})

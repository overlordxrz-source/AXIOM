"""Reviewer's own code, from the TEXT of PARTNER_UNSURE.md. Exact ranks mod p = 2^31-1.
A set S of readings is a legal end in the true world T, with allowed worlds W, iff both targets are fixed in T and every other w in W
either fixes both targets too or gives a different set of possible transcripts (V_w != V_T).  python3 minima.py R"""
import itertools as I, numpy as np, sys, time
P = 2**31 - 1
def readings(r, shared):                      # shared: subset of 'ab'
    names = ['x1','x2','a1','b1'] + ([] if 'a' in shared else ['a2']) + ([] if 'b' in shared else ['b2'])
    names += [f'{s}{i}{j}' for i in (1,2) for s in 'yz' for j in range(2, r+1)]
    ix = {n:i for i,n in enumerate(names)}; e = np.eye(len(names), dtype=np.int64); v = lambda n: e[ix[n]]
    rows = []; lab = []
    for i in (1,2):
        a = v('a1') if i == 1 or 'a' in shared else v('a2'); b = v('b1') if i == 1 or 'b' in shared else v('b2'); x = v(f'x{i}')
        for s, tot, own in (('y', x+b, a), ('z', x+a, b)):
            q = [None] + [v(f'{s}{i}{j}') for j in range(2, r+1)]; q[0] = tot - sum(q[1:])
            rows += q + [own + sum((j+1)*q[j] for j in range(r))]; lab += [f'{s}{i}.{j+1}' for j in range(r)] + [('A' if s == 'y' else 'B') + str(i)]
    return np.array(rows) % P, np.array([v('x1'), v('x2')]) % P, lab
def inv(a):
    out = np.ones_like(a); e = P - 2; b = a.copy()
    while e:
        if e & 1: out = out*b % P
        b = b*b % P; e >>= 1
    return out
def rank(M):
    M = M.copy(); n, m, c = M.shape; rk = np.zeros(n, dtype=np.int64); ar = np.arange(n); rows = np.arange(m)
    for k in range(c):
        cand = (M[:, :, k] != 0) & (rows[None] >= rk[:, None]); has = cand.any(1); 
        if not has.any(): continue
        g = ar[has]; p = cand[g].argmax(1); t = rk[g]; tmp = M[g, p].copy(); M[g, p] = M[g, t]; tmp = tmp*inv(tmp[:, k])[:, None] % P; M[g, t] = tmp
        f = M[g, :, k].copy(); f[np.arange(len(g)), t] = 0; M[g] = (M[g] - f[:, :, None]*tmp[:, None, :]) % P; rk[g] += 1
    return rk
def batched(f, S, size=4096): return np.concatenate([f(S[i:i+size]) for i in range(0, len(S), size)]) if len(S) else np.zeros(0, dtype=np.int64)
W = {'P':'ab', 'A':'a', 'B':'b', 'N':''}
def study(r, sizes, trues):
    n = 4*r + 4; D = {k: readings(r, s) for k, s in W.items()}; best = {}
    for m in sizes:
        S = np.array(list(I.combinations(range(n), m)), dtype=np.int64)
        for T in trues:
            QT, XT, _ = D[T]; full = lambda s, Q, X: np.concatenate([Q[s], np.broadcast_to(X, (len(s),)+X.shape)], 1)
            rT = batched(lambda s: rank(QT[s]), S); ok = batched(lambda s: rank(full(s, QT, XT)), S) == rT; K = S[ok]; rk = rT[ok]
            if not len(K): continue
            good = {}
            for w in W:
                if w == T: continue
                Q, X, _ = D[w]; rw = batched(lambda s: rank(Q[s]), K); fx = batched(lambda s: rank(full(s, Q, X)), K) == rw
                same = (rw == rk) & (batched(lambda s: rank(np.concatenate([QT[s], Q[s]], 2)), K) == rk); good[w] = fx | ~same
            QN, XN, _ = D['N']; own = np.zeros(len(K), bool)
            for i in (0, 1):
                mask = (K//(2*r+2) == i)[:, :, None]; f = lambda idx: rank(np.concatenate([QN[K[idx]]*mask[idx], np.broadcast_to(XN[i:i+1], (len(idx), 1, QN.shape[1]))], 1)); g = lambda idx: rank(QN[K[idx]]*mask[idx]); al = np.arange(len(K)); own |= batched(f, al) == batched(g, al)
            others = [w for w in W if w != T]
            for c in range(len(others)+1):
                for al in I.combinations(others, c):
                    v = np.ones(len(K), bool)
                    for w in al: v &= good[w]
                    for tag, u in (('any', v), ('one finished by itself', v & own)):
                        if u.any() and (T, al, tag) not in best: best[T, al, tag] = (m, int(u.sum()))
    return best
if __name__ == '__main__':
    r = int(sys.argv[1]); t0 = time.time()
    if r < 4: sizes = range(0, 4*r+5); trues = 'PABN'
    else: sizes = [3*r+1, 3*r+2, 4*r, 4*r+1, 4*r+2]; trues = 'P'
    b = study(r, sizes, trues)
    print(f'r = {r}, sizes tried {list(sizes)}; formulas 2r+2={2*r+2} 3r+1={3*r+1} 3r+2={3*r+2} 4r+1={4*r+1} 4r+2={4*r+2}')
    for (T, al, tag), (m, k) in b.items():
        if tag == 'any': q = b.get((T, al, 'one finished by itself')); print(f'true world {T}, also allowed {"".join(al) or "-":4s} fewest {m:3d} ({k} plans) | one finished by itself {q[0]} ({q[1]} plans)' + ('  ALL cheapest finish one' if q == (m, k) else '  <-- not all / dearer'))
    print(round(time.time()-t0), 's')

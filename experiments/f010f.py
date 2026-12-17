"""F010f: adversarial search over message levels for the head-tail message with epsilon share of a_{p+1}. JSON."""
from itertools import combinations
import json
import sys
import numpy as np


def setup(n, k, eps):
    L = np.array([2.**-(i+2) for i in range(n)]); p = k+1; M = 2.**(k+2)
    W = L[p-1:].sum(); W1 = W-L[p-1]; S = 3*M-8+1/W
    w = np.r_[2/L[:p-1], M+1/W]/S
    R = np.zeros((p, n)); R[np.arange(p), np.arange(p)] = 1; R[p-1, p-1] = 1-eps; R[p-1, p] = eps
    C = np.array([R[i]/w[i]+R[i+1]/w[i+1] for i in range(k)])
    V = np.array([[0.]*(n-r)+[1.]*r for r in range(n+1)])        # simplex vertices, prices minus 1
    A = np.vstack([np.ones(n+1), C @ V.T])                       # barycentric equalities, (k+1) x (n+1)
    subs, invs = [], []
    for s in combinations(range(n+1), k+1):
        B = A[:, s]
        if np.linalg.matrix_rank(B, tol=1e-10) == k+1:
            subs.append(s); invs.append(np.linalg.inv(B))
    return dict(L=L, V=V, A=A, subs=np.array(subs), invs=np.array(invs), low=1/S, old=1/(2*M+1/W1) if W1 else 0., n=n, k=k)


def vertices(P, x):
    z = P['invs'] @ (P['A'] @ x)
    ok = (z >= -1e-11).all(1)
    return np.einsum('ij,ijk->ik', z[ok], P['V'][P['subs'][ok]])


def value(P, x, fine=True):
    a, L = vertices(P, x), P['L']
    def f(t):
        up = L[None, :, None]*np.clip(a[:, :, None]-t, 0, None); dn = L[None, :, None]*np.clip(t-a[:, :, None], 0, None)
        cu = np.concatenate([np.zeros((len(a), 1, len(t))), up.cumsum(1)], 1)
        cd = np.concatenate([np.zeros((len(a), 1, len(t))), dn.cumsum(1)], 1)
        return (cu+cd[:, -1:]-cd).max(0).min(0)
    t = np.linspace(0, 1, 241); y = f(t)
    best, at = y.max(), t[y.argmax()]
    if fine:
        for c in t[np.argsort(-y)[:4]]:
            h = 1/240
            for _ in range(5):
                g = np.clip(np.linspace(c-h, c+h, 25), 0, 1); v = f(g); c = g[v.argmax()]; h /= 10
                if v.max() > best: best, at = v.max(), c
    return float(best), float(at)


def attack(P, rng, starts=1500, keep=12, rounds=250):
    n = P['n']; pool = []
    for i in range(starts):
        x = rng.dirichlet(np.full(n+1, (.1, .3, 1.)[i % 3]))
        if i % 5 == 0:                                            # crowd all prices near 1
            x *= 10**rng.uniform(-3, 0); x[0] += 1-x.sum()
        pool.append((value(P, x, False)[0], i, x))
    pool.sort(key=lambda q: -q[0]); top = (0., None, None)
    for _, _, x in pool[:keep]:
        v, t = value(P, x); step = .3
        for _ in range(rounds):
            y = rng.dirichlet(np.full(n+1, .3)); d = step*rng.random()
            z = (1-d)*x+d*y
            if rng.random() < .5:
                z = np.clip(x*(1+step*rng.normal(size=n+1)), 0, None); z /= z.sum()
            u, s = value(P, z)
            if u > v: x, v, t = z, u, s
            else: step = max(step*.97, 1e-4)
        if v > top[0]: top = (v, x, t)
    return top


def main():
    out = {}
    pairs = []
    for n in range(2, 10):
        for k in range(1, min(n-1, 7)):
            P = setup(n, k, 0.)
            if P['old'] > P['low']*(1+1e-12): pairs.append((n, k))
    for n, k in pairs:
        for eps in (0., 1/6)+((.02, .4) if (n, k) == (7, 3) else ()):
            P = setup(n, k, eps); v, x, t = attack(P, np.random.default_rng(606+10*n+k))
            price = 1+np.cumsum(x[::-1])[:-1][::1] if x is not None else None
            out[f'{n},{k},{eps:.4f}'] = r = dict(found=v, lower=P['low'], old_upper=P['old'], excess=v-P['low'], t=1+t, level_point=(1+x @ P['V']).tolist(), fibre_vertices=len(vertices(P, x)))
            print(n, k, round(eps, 4), {a: r[a] for a in ('found', 'lower', 'old_upper', 'excess')}, file=sys.stderr, flush=True)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()

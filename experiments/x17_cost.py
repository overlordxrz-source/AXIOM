"""Checks and design counts for research/foundations/H3/COST_OF_EXPERIENCE.md. No trained system; simple smoothed counting learners (not optimal ones) on made-up environments whose answer is known. python experiments/x17_cost.py"""
import numpy as np, math
r = np.random.default_rng(1700); lg = np.log2
print('1. E[log2 tries] lies between H - log2(1 + ln N) and H, when candidates are tried in order of probability (H = entropy given what is known)')
for N in (10, 1000, 10 ** 5):
    for a in (.01, .1, 1., 10.): p = np.sort(r.dirichlet(np.full(N, a)) + 1e-300)[::-1]; p /= p.sum(); h = -(p * lg(p)).sum(); e = (p * lg(np.arange(1, N + 1))).sum(); assert h - lg(1 + math.log(N)) - 1e-9 <= e <= h + 1e-9; print(f'  N {N:6d} concentration {a:5.2f}: H {h:6.2f}  E log2 tries {e:6.2f}  lower bound {h - lg(1 + math.log(N)):6.2f}')
print('\n2. Order of experience needed. A domain = a chain of R mechanisms out of N; chains follow links (a Markov table with the given information per link). Bits needed for the next domain, averaged over 60 worlds: learner without memory, with contents only (frequencies), with contents and links, the same with links re-dealt, and one that knows the world')
def world(N, conc):
    st = r.dirichlet(np.full(N, 1.)); T = np.stack([r.dirichlet(np.full(N, conc) + 1e-9) for _ in range(N)]); return st, T
def run(N, R, conc, Ks, W=200, classes=0):
    K = max(Ks); o = {k: np.zeros(5) for k in Ks}; mi = 0
    for _ in range(W):
        st, T = world(N, conc)
        if classes: c = r.integers(classes, size=N); Tc = np.stack([r.dirichlet(np.full(classes, conc * N / classes)) for _ in range(classes)]); w = r.dirichlet(np.full(N, 1.)); T = np.stack([Tc[c[i]][c] * w for i in range(N)]) + 1e-12; T /= T.sum(1, keepdims=True)
        S = np.empty((K + 20, R), int); S[:, 0] = r.choice(N, K + 20, p=st); C = T.cumsum(1)
        for j in range(1, R): S[:, j] = np.minimum((r.random(K + 20)[:, None] > C[S[:, j - 1]]).sum(1), N - 1)
        pi = np.ones(N) / N
        for _ in range(50): pi = pi @ T
        mi += (pi[:, None] * T * lg((T + 1e-300) / (pi @ T))).sum()
        for k in Ks:
            D = S[:k]; nxt = S[K:]; a_ = D[:, :-1].ravel(); b_ = D[:, 1:].ravel(); f = np.bincount(D.ravel(), minlength=N) + .5; f = f / f.sum(); cnt = np.zeros((N, N)); np.add.at(cnt, (a_, b_), 1); dis = np.zeros((N, N)); np.add.at(dis, (a_, r.permutation(b_)), 1)
            g = np.zeros(5); g[0] = R * lg(N); g[1] = -lg(f[nxt]).sum(1).mean(); s0 = np.bincount(D[:, 0], minlength=N) + .5; s0 = s0 / s0.sum()
            for q, M in ((2, cnt), (3, dis)): best = None; P = (M + N * .5 * f[None]) / (M.sum(1, keepdims=True) + N * .5); P2 = (M + 3. * f[None]) / (M.sum(1, keepdims=True) + 3.); l = lambda P: np.logaddexp2.reduce([lg(.5) + x for x in (lg(P[nxt[:, :-1], nxt[:, 1:]]).sum(1), lg(f[nxt[:, 1:]]).sum(1))]); lk = np.logaddexp2(l(P), l(P2)) - 1; g[q] = -(lg(s0[nxt[:, 0]]) + lk).mean()
            g[4] = -(lg(st[nxt[:, 0]]) + lg(T[nxt[:, :-1], nxt[:, 1:]]).sum(1)).mean(); o[k] += g / W
    return o, mi / W
for N, R, conc, cl, nm in ((10, 4, .1, 0, 'X8-like: 10 mechanisms'), (20, 4, .1, 0, '20 mechanisms'), (20, 4, .1, 4, '20 mechanisms in 4 classes (links between classes)'), (40, 4, .1, 0, '40 mechanisms'), (20, 4, 3., 0, '20 mechanisms, links nearly uninformative (negative control)')):
    Ks = (3, 7, 15, 30, 60, 120, 250, 500, 1000); o, mi = run(N, R, conc, Ks, 60); print(f'  {nm}; {mi:.2f} bits per link'); print('    domains seen        ', *[f'{k:6d}' for k in Ks]); [print(f'    {n:20s}', *[f'{o[k][i]:6.2f}' for k in Ks]) for i, n in enumerate(('no memory', 'contents', 'contents + links', 'links re-dealt', 'knows the world'))]; need = next((k for k in Ks if o[k][1] - o[k][2] >= 1), None); print('    links worth at least 1 bit (half the search) from', need, 'domains')

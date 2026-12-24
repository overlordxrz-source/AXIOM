"""Own check of REVIEW_SECOND_KIND: whole life of 12 domains of a second kind, with s old rules, 2 ways to match the names and J re-codings u -> c*u+t (the same for both halves). Half the chances always go to 'no link'. python experiments/ask/two_kinds_life.py LIVES SEED"""
import sys, numpy as np
sys.path.insert(0, 'experiments/ask'); from keys import P, B, D, bill
n, s0 = int(sys.argv[1]), int(sys.argv[2]); C, S = np.meshgrid(np.arange(1, P), np.arange(P), indexing='ij'); C, S = C.ravel(), S.ravel()
print('links | one holds: questions over 12 domains, 95% | first three domains | none holds | fresh | link evaluations')
for s, J in ((1, 1), (2, 1), (8, 31), (64, 31), (8, 930), (64, 930)):
    c, t = (C, S) if J == 930 else (np.ones(J, int), np.arange(J)); R = []; E = []; F3 = []
    for z in range(s0, s0 + n):
        g = np.random.default_rng([z, s, J]); h = np.random.default_rng([z, 9]); a, b = g.integers(1, P, (s, 2)), g.integers(0, P, (s, 2)); U = np.stack([g.permutation(P)[:D] for _ in (0, 1)], 1)
        r, o, j = (x.ravel() for x in np.meshgrid(np.arange(s), (0, 1), np.arange(J), indexing='ij')); one = np.full(P * P, 1 / P / P); true = g.integers(len(r)); tot = np.zeros(3); ev = 0; first = []
        A, Bb = g.integers(1, P, 2), g.integers(0, P, 2); alive = [np.ones(len(r), bool), np.ones(len(r), bool)]; free = [.5, .5]      # case 0: a link holds; case 1: a new line, in general no link
        for d in range(D):
            u = U[d]; x = [(c[j] * np.where(o == i, u[0], u[1]) + t[j]) % P for i in (0, 1)]; L = ((a[r, 0] * x[0] + b[r, 0]) % P) * P + (a[r, 1] * x[1] + b[r, 1]) % P; bits = g.random(B) < .5; new = (A[0] * u[0] + Bb[0]) % P * P + (A[1] * u[1] + Bb[1]) % P
            for q, key in ((0, int(L[true])), (1, int(new))):
                k = alive[q]; ev += k.sum() if q == 0 else 0; w = free[q] * one + np.bincount(L[k], minlength=P * P) * .5 / len(r); y = bill(w / w.sum(), key, bits, h); tot[q] += y
                if q == 0: first.append(y)
                alive[q] = k & (L == key); free[q] /= P * P
            tot[2] += bill(one, int(new), bits, h)
        R.append(tot); E.append(ev); F3.append(first[:3])
    R = np.array(R); m, e = R.mean(0), 1.96 * R.std(0, ddof=1) / n ** .5; print(f'{len(r):7d} | {m[0]:6.0f} +-{e[0]:4.0f} |', *(f'{v:5.0f}' for v in np.mean(F3, 0)), f'| {m[1]:6.0f} +-{e[1]:4.0f} | {m[2]:6.0f} | {np.mean(E):9.0f}', flush=True)

"""Own check of the reviewer's extra rival: an arm that forms no rule but uses equal differences between solved cases. If the new name differs from a solved one as two other solved names differ, propose the key that differs likewise. python experiments/ask/keys_diff.py LIVES SEED TRUST"""
import sys, numpy as np
sys.path.insert(0, 'experiments/ask'); from keys import P, B, D, bill, rules
n, s0, t = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
for kind in ('line', 'square', 're-dealt'):
    T = []
    for s in range(s0, s0 + n):
        g = np.random.default_rng([s, 1]); h = np.random.default_rng([s, 3]); rule = rules(kind, g); U = np.stack([g.permutation(P)[:D] for _ in (0, 1)], 1); K = []; tot = 0
        for d in range(D):
            u = U[d]; k = rule(u); bits = g.random(B) < .5; q = []
            for i in (0, 1):
                v = np.ones(P)
                if d: v[[x[i] for x in K]] = 1e-3                                                # no key twice, as the arm 'never'
                v /= v.sum(); c = np.zeros(P)
                for a in range(d):
                    for b in range(d):
                        for e in range(d):
                            if a != b and (U[a, i] - U[b, i] - u[i] + U[e, i]) % P == 0: c[(K[e][i] + K[a][i] - K[b][i]) % P] += 1
                q.append((1 - t) * v + t * c / c.sum() if c.sum() else v)
            tot += bill(np.outer(*q).ravel(), k[0] * P + k[1], bits, h); K.append(k)
        T.append(tot)
    T = np.array(T); print('equal differences, trust', t, kind, f'{T.mean():.0f} +-{1.96 * T.std(ddof=1) / n ** .5:.0f}', 'lives', n, flush=True)

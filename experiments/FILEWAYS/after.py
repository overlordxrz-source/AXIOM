"""FILEWAYS, afterwards, deciding nothing: why did the control come out? Equal tries by number of tries, as registered and with the plain mean only."""
import json, numpy as np
NS = [0, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32]
Z = [np.load(f'results/FILEWAYS/{f}.npz') for f in ('practice', 'test')]; S = np.concatenate([z['size'] for z in Z]) * 8 / 4096
f = np.concatenate([z['field'] for z in Z]); D = S[:, :, 0] - S[:, :, 2]; d = D.mean(1); r = np.random.default_rng(5)
J = json.load(open('results/FILEWAYS/test_knn.json')); rows = J['real']['rows']; T = {x['field']: np.array(x['T']).mean(1) for x in rows}
print('loss of equal tries x 1000, as registered (weight of the usual lead chosen on the other fields), then the plain mean of the tries\n' + ' ' * 14 + ''.join(f'{n:8d}' for n in NS))
plain = {}
for g in T:
    i = np.flatnonzero(f == g); t = np.cumsum(D[i[:, None, None], r.integers(0, 64, (len(i), 400, 32))], 2)
    plain[g] = np.array([np.nan] + [(np.abs(d[i])[:, None] * ((t[:, :, n - 1] > 0) != (d[i] > 0)[:, None])).mean() for n in NS[1:]])
    print(f'{g:14s}' + ''.join(f'{v * 1000:8.3f}' for v in T[g])); print(' ' * 14 + ''.join(f'{v * 1000:8.3f}' for v in plain[g]))
A = np.mean(list(T.values()), 0); B = np.mean(list(plain.values()), 0); print('ALL registered' + ''.join(f'{v * 1000:8.3f}' for v in A)); print('ALL plain     ' + ''.join(f'{v * 1000:8.3f}' for v in B))
hull = lambda y, x: min((y[a] * (NS[b] - x) + y[b] * (x - NS[a])) / (NS[b] - NS[a]) for a in range(1, 11) for b in range(a + 1, 11) if NS[a] <= x <= NS[b])
for tag in J:
    for k in ('self', 'look', 'build'):
        n = np.mean([np.mean(x[k + '_tries']) for x in J[tag]['rows']]); L = np.mean([np.mean(x[k + '_allot']) for x in J[tag]['rows']])
        print(f"{tag:12s} {k:6s} tries {n:5.2f} loss x1000 {L * 1000:6.3f} | equal tries, registered {np.interp(n, NS, A) * 1000:6.3f}, best mix of two numbers by lot {hull(A, n) * 1000:6.3f}, plain mean {np.interp(n, NS[1:], B[1:]) * 1000:6.3f}")

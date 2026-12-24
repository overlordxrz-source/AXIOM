"""KEYS: can an arm FORM the rule that makes the useful question, without being told its class? A calibration (positive control), not a finding. python experiments/ask/keys.py LIVES SEED
World (the reviewer's, REVIEW_WHAT_TO_ASK section 4; own code): a domain shows two names in 0..30, never repeated in a life. An object is 12 random bits. Question = (key, position): yes if the key is right and that bit is 1. A proposal costs one question. One object per domain, 12 domains. Which key works is set by a secret rule per half of the key.
Every arm asks what it holds likeliest; a 'no' halves that key's weight. So the r-th question on key k has weight w[k]/2^r, and the number of questions to the first yes is a rank: exact given the object, ties broken at random.
Arms: fresh | same = the stored key, whole or half, else fresh | never = no word twice | rule3, rule5, rule7 = ALL expressions of up to 3, 5, 7 words from {the name, 0..30, + - x} modulo 31, each size equally likely, each expression of a size equally likely; plus, at even odds, 'there is no rule' | told."""
import sys, numpy as np
P, B, D = 31, 12, 12
def language():                                                                                  # for each size: distinct functions of the name and how many expressions write each
    u = np.arange(P); S = {1: (np.vstack([u] + [np.full(P, c) for c in range(P)]).astype(np.int8), np.ones(P + 1))}
    for n in (3, 5, 7):
        X, C = [], []
        for a in range(1, n - 1, 2):
            (F, cf), (G, cg) = S[a], S[n - 1 - a]
            for i in range(0, len(F), 64):
                f = F[i:i + 64, None].astype(int); c = (cf[i:i + 64, None] * cg[None]).ravel()
                for v in (f + G[None], f - G[None], f * G[None]): X.append((v % P).astype(np.int8).reshape(-1, P)); C.append(c)
        X = np.concatenate(X); C = np.concatenate(C); k = np.ascontiguousarray(X).view(np.dtype((np.void, P))).ravel(); _, i, inv = np.unique(k, return_index=True, return_inverse=True); S[n] = (X[i], np.bincount(inv.ravel(), C))
    return S
S = language(); RAW = {n: int(c.sum()) for n, (_, c) in S.items()}
def pool(top):
    ns = [n for n in S if n <= top]; return np.concatenate([S[n][0] for n in ns]), np.concatenate([S[n][1] / RAW[n] for n in ns]) / len(ns)
LANG = {f'rule{n}': pool(n) for n in (3, 5, 7)}
rest = lambda n: 1. if n == 0 else n + .5                                                        # n unknown bits left: ask n-1, then two candidates, a wrong proposal costs one
def bill(w, key, bits, g):
    on = np.flatnonzero(bits); r = on[0] if len(on) else B - 1; W = np.log2(np.maximum(w, 1e-300))[:, None] - np.arange(B) + g.random((len(w), 1)) * 1e-9
    return 1 + (W > W[key, r]).sum() + (rest(B - r - 1) if len(on) else 1)
def rules(kind, g):
    a, b = g.integers(1, P, 2), g.integers(0, P, 2); f = {'line': lambda i, u: a[i] * u + b[i], 'square': lambda i, u: a[i] * u * u + b[i], 'cube': lambda i, u: a[i] * u ** 3 + b[i], 'constant': lambda i, u: b[i]}.get(kind)
    return lambda u: tuple(int(f(i, u[i]) % P) for i in (0, 1)) if f else tuple(int(z) for z in g.integers(0, P, 2))
ARMS = ['fresh', 'same', 'never', 'rule3', 'rule5', 'rule7', 'told']
def life(kind, seed):
    g = np.random.default_rng([seed, 1]); h = np.random.default_rng([seed, 2]); rule = rules(kind, g); U = np.stack([g.permutation(P)[:D] for _ in (0, 1)], 1); seen = []; out = np.zeros((len(ARMS), D)); post = {}
    for a, (F, p) in LANG.items(): post[a] = [[p.copy(), .5] for _ in (0, 1)]                     # per half: weight of each function (times .5) and of 'no rule'
    for d in range(D):
        u = U[d]; k = rule(u); bits = g.random(B) < .5; one = np.full(P, 1 / P); key = k[0] * P + k[1]
        halves = {'fresh': (one, one)}
        if seen:
            q = []
            for i in (0, 1): c = np.bincount([s[i] for s in seen], minlength=P) / len(seen); q.append(.5 * one + .5 * c)
            halves['same'] = q; q = []
            for i in (0, 1): v = np.ones(P); v[[s[i] for s in seen]] = 1e-3; q.append(v / v.sum())
            halves['never'] = q
        for a, (F, p) in LANG.items():
            q = []
            for i in (0, 1): w, z = post[a][i]; v = np.bincount(F[:, u[i]], .5 * w, P) + z * one; q.append(v / v.sum())
            halves[a] = q
        for j, a in enumerate(ARMS): x = halves.get(a, halves['fresh']); out[j, d] = rest(B) if a == 'told' else bill(np.outer(*x).ravel(), key, bits, h)
        for a, (F, p) in LANG.items():
            for i in (0, 1): post[a][i][0] *= F[:, u[i]] == k[i]; post[a][i][1] /= P
        seen.append(k)
    return out
if __name__ == '__main__':
    n, s0 = int(sys.argv[1]), int(sys.argv[2])
    for m in S: print('SIZE', m, 'expressions', RAW[m], 'different functions', len(S[m][0]))
    for a, (F, _) in LANG.items(): print('LANGUAGE', a, 'different functions', len(np.unique(F, axis=0)))
    for kind in ('constant', 'line', 'square', 'cube', 're-dealt'):
        X = np.array([life(kind, s) for s in range(s0, s0 + n)]); T = X.sum(2)
        for j, a in enumerate(ARMS): print('B', kind, a, n, f'{T[:, j].mean():.1f}', f'{T[:, j].std(ddof=1) / n ** .5:.1f}', *(f'{x:.0f}' for x in X[:, j].mean(0)), flush=True)

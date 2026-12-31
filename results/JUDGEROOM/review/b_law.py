"""Review of JUDGEROOM: the error law s/(s+n) on other settings. Only false connections matter: rows = false pairs, columns = assignments, True = refuted there."""
import sys, os, math, time, numpy as np
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', '..', 'experiments', 'JUDGEROOM')); sys.path.insert(0, H)
import engine as E
from multiprocessing import Pool
from itertools import product
def terms_world(w, seed, K, longer=False):
    r = np.random.default_rng(seed); *o, m = w; a = np.arange(m); ops = [E.LIB[x](a[:, None] * np.ones(m, int), a[None] * np.ones((m, 1), int), m).astype(int) for x in o]; X = np.array(list(product(range(m), repeat=3))).T; memo = {}; U = []; hi = 6 if longer else 4; lo = 3 if longer else 1
    def val(t):
        if t not in memo: memo[t] = E.value(t, X, ops).astype(np.int8)
        return memo[t]
    while len(U) < K:
        s, t = E.term(r, int(r.integers(lo, hi))), E.term(r, int(r.integers(lo, hi)))
        if s == t: continue
        u = val(s) != val(t)
        if u.any(): U.append(u)
    return np.array(U)
def synth(kind, seed, K):
    r = np.random.default_rng(seed)
    if kind[0] == 'half': return r.random((K, kind[1])) < kind[2]          # every false pair refuted by a random share of the assignments
    a, n = kind[1], kind[2]; p = np.arange(1, n + 1) ** -a; p /= p.sum(); U = np.zeros((K, n), bool); U[np.arange(K), r.choice(n, K, p=p)] = True; return U    # uneven kinds, each refuted by its own single assignment
def greedy(U): return E.short_check(U)
def online(U, r):                                          # keep a list; when a false pair slips through, add one assignment that refutes it
    S = []; todo = U
    while len(todo):
        S.append(int(r.choice(np.where(todo[0])[0]))); todo = todo[~todo[:, S[-1]]]
    return S
def twice(U):                                              # forced longer: every false pair refuted twice where it can be
    need = np.minimum(U.sum(1), 2); S = []; free = np.ones(U.shape[1], bool)
    while (need > 0).any(): j = int(np.where(free, U[need > 0].sum(0), -1).argmax()); S.append(j); free[j] = False; need = need - U[:, j]
    return S
def padded(U, r): S = greedy(U); rest = np.setdiff1d(np.arange(U.shape[1]), S); return S + list(r.choice(rest, min(len(S), len(rest)), replace=False))
def job(a):
    name, w, seed = a; K = 8000 if name.startswith('big') else 15000; r = np.random.default_rng(seed)
    U = synth(w, seed, 2 * K) if name.startswith('synth') else terms_world(w, seed, 2 * K, 'longer' in name); V = U[K:]; U = U[:K]; res = {}
    for F in (30, 100, 300, 1000, 3000):
        for d in range(6):
            u = U[r.choice(K, F, replace=False)]
            for k, S in dict(greedy=greedy(u), online=online(u, r), twice=twice(u), padded=padded(u, r)).items(): res.setdefault((k, F), []).append((len(S), (~V[:, S].any(1)).mean()))
    loo = None
    u = U[r.choice(K, 300, replace=False)]; S0 = greedy(u); one = (u[:, S0].sum(1) == 1); ch = miss = chfree = 0
    for j in range(300):
        S = greedy(np.delete(u, j, 0)); c = set(S) != set(S0); ch += c; mm = not u[j, S].any(); miss += mm
    loo = (len(S0), ch, miss)
    return name, w, {k: np.mean(v, 0) for k, v in res.items()}, loo
if __name__ == '__main__':
    import b_law as M
    t0 = time.time(); W = E.WORLDS['deciding']
    J = [('engine', w, 900 + i) for i, w in enumerate(W)] + [('longer terms', w, 930 + i) for i, w in enumerate(W[:6])] + [('big number world', (*w[:3], m), 950 + i) for i, (w, m) in enumerate(zip([W[0], W[3], W[4], W[5], W[7], W[11]], [9, 9, 9, 9, 9, 9]))]
    J += [('synth random half', ('half', n, .5), 970 + n) for n in (64, 216, 2048)] + [('synth random tenth', ('half', n, .1), 971 + n) for n in (216, 2048)] + [('synth uneven kinds', ('zipf', a, 300), 990 + int(10 * a)) for a in (.5, 1., 1.5, 2., 3.)]
    with Pool(6) as p: R = p.map(M.job, J, 1)
    G = {}
    for name, w, res, loo in R: G.setdefault(name if not name.startswith('synth') else f'{name} {w[1:]}', []).append((res, loo))
    print('slip = share of new false pairs that pass the list; law = s/F; ratio = slip/law. Columns: F = 30, 100, 300, 1000, 3000 false pairs seen')
    for k, v in G.items():
        print(k, f'({len(v)} worlds); leave-one-out at F=300: list length, how often the list changes, how often the left-out one slips:', np.round(np.mean([x[1] for x in v], 0), 1))
        for rule in ('greedy', 'online', 'twice', 'padded'):
            FS = (30, 100, 300, 1000, 3000); s = [np.mean([x[0][rule, F][0] for x in v]) for F in FS]; e = [np.mean([x[0][rule, F][1] for x in v]) for F in FS]
            print(f'    {rule:<7} s', *(f'{x:.1f}' for x in s), '| slip', *(f'{x:.5f}' for x in e), '| slip/(s/F)', *(f'{x * F / y:.2f}' for x, y, F in zip(e, s, FS)), '| slip x F', *(f'{x * F:.1f}' for x, F in zip(e, FS)))
    print(f'{time.time() - t0:.0f} s')

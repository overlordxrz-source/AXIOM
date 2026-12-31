"""Review of JUDGEROOM: same worlds, own bookkeeping (terms kept). Rivals, duplicates, fresh pairs, steering, proof afterwards."""
import sys, os, time, math, pickle, numpy as np
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', '..', 'experiments', 'JUDGEROOM')); sys.path.insert(0, H)
import engine as E
from multiprocessing import Pool
from itertools import permutations
FINDS = (3, 10, 30, 100); COMM = {'add', 'mul', 'max', 'min', 'gap', 'mean', 'circle', 'next', 'cap', 'minus', 'half', 'same'}
def terms(seed):
    r = np.random.default_rng(seed); out = []
    while len(out) < 2 * E.SUPPLY:
        s, t = E.term(r, int(r.integers(1, 4))), E.term(r, int(r.integers(1, 4)))
        if s != t: out.append((s, t))
    return out
def ren(t, p): return p[t] if isinstance(t, int) else (t[0], ren(t[1], p), ren(t[2], p))
def upair(a, b): return (a, b) if repr(a) <= repr(b) else (b, a)
def canon(a, b): return min((upair(ren(a, p), ren(b, p)) for p in permutations(range(3))), key=repr)
def cform(t, c):
    if isinstance(t, int): return t
    a, b = cform(t[1], c), cform(t[2], c)
    return (t[0], b, a) if c[t[0]] and repr(b) < repr(a) else (t[0], a, b)
def shrink(tab, m, N):                                     # own finds + 10 finds of 'descriptions tell nothing'
    t, a, f = tab; T = t[0, 0, 0] + t[24, 24, 24]; F = f[0, 0, 0] + f[24, 24, 24]; k = E.PRIOR; return E.pick((t + k * a / m, a * (1 + k / T), f + k * F / T * a / m), m * (1 + k / T), N, 'naive')[0]
def one(a):
    w, seed, old = a; D, T, P, N, U = E.world(w, seed); h = E.SUPPLY; pr = terms(seed); c = [x in COMM for x in w[:3]]; out = {}; put = lambda k, v: out.setdefault(k, []).append(v)
    B = E.full(D[h:], T[h:], P[h:]); base = float(E.cost(h, E.tot(B[0]), E.tot(B[2]), N)); test = np.where(E.MASK, E.cost(h, B[0], B[2], N) / base, np.inf); r = np.random.default_rng(seed + 99); Tt, Ut = T[h:], U[h:]; nt = int(Tt.sum()); d = Ut.sum(1)
    # duplicates
    ex = [upair(*x) for x in pr]; memo = {}
    can = [memo.setdefault(x, None) or memo.__setitem__(x, canon(*x)) or memo[x] for x in ex]
    h1, h2 = set(ex[:h]), set(can[:h]); tt = np.where(Tt)[0] + h; ff = np.where(~Tt)[0] + h
    triv = np.array([cform(pr[i][0], c) == cform(pr[i][1], c) for i in tt])
    res = dict(w=w, N=N, base=base, g=h / nt / base, floor=(N + h / nt) / base, true_exact=np.mean([ex[i] in h1 for i in tt]), true_ren=np.mean([can[i] in h2 for i in tt]), false_exact=np.mean([ex[i] in h1 for i in ff]), false_ren=np.mean([can[i] in h2 for i in ff]), triv=triv.mean(), true_distinct=len({can[i] for i in tt}) / len(tt), steps_true=N)
    # steering proposals: choose the description on half one, generate only such pairs (price g each)
    A = E.full(D[:h], T[:h], P[:h])
    st = lambda X: np.where(E.MASK & (X[0] > 0), N + (X[1] + X[2]) / np.maximum(X[0], 1e-9), np.inf)
    sa = np.where(A[0] >= 20, st(A), np.inf); i = np.unravel_index(np.argmin(sa), sa.shape); res['steer'] = float(st(B)[i] / base); res['steer_what'] = E.words(i); res['steer_prec'] = float(B[0][i] / B[1][i]); res['steer_share'] = float(B[0][i] / nt); res['steer_limit'] = (N + 1) / base
    # tables: value each distinct term once, group equal ones
    dt = {t for x in pr[h:] for t in x}; res['tables'] = len(dt) * N / 2 / nt / base
    # fresh random assignments for every pair, r of them (no learning at all)
    R = np.arange(1, 41); slip = np.ones((len(d), 41)); 
    for j in range(40): slip[:, j + 1] = slip[:, j] * np.clip(N - d - j, 0, None) / (N - j)
    steps = np.cumsum(slip[:, :-1], 1); f = ~Tt
    def fresh(keep, r_): t = int((keep & Tt).sum()); return (h + steps[keep][:, r_ - 1].sum()) / max(t, 1) / base, slip[keep & f][:, r_].sum() / max(slip[keep & f][:, r_].sum() + t, 1e-9)
    res['fresh_all'] = np.array([fresh(np.ones(h, bool), int(x)) for x in R]); O = [np.mean([o[i] for o in old], 0) for i in range(3)]; O[2] = O[2] * N
    keepf = lambda i: D[h:][:, sorted(set(i))].all(1) if i is not None else np.ones(h, bool)
    fexp, fterm = np.array([ex[i] for i in range(0)]), None
    for n in FINDS:
        for q in range(E.DRAWS):
            o = r.permutation(h); m = int(np.searchsorted(np.cumsum(T[o]), n)) + 1; o = o[:m]; tab = E.full(D[o], T[o], P[o]); mix = [t + E.PRIOR * x for t, x in zip(tab, O)]
            c_ = dict(plain=E.pick(tab, m, N, 'plain')[0], naive=E.pick(tab, m, N, 'naive')[0], trust=E.pick(tab, m, N, 'trust')[0], shrink=shrink(tab, m, N), experienced=E.pick(mix, m + E.PRIOR * E.tot(O[1]), N, 'naive')[0])
            for k, i in c_.items(): put((k, n), float(test[i]) if i is not None else 1.)
            if q < 8:
                S = E.short_check(U[o][~T[o]]); s = len(S); F = int((~T[o]).sum()); miss = ~Ut[:, S].any(1) & f; K = keepf(c_['experienced']); put(('s', n), s); put(('F', n), F)
                put(('slip', n), miss.sum() / f.sum()); put(('wrong', n), miss.sum() / (miss.sum() + nt))
                hist = {can[i] for i in o}; hterm = {t for i in o for t in pr[i]}; new = np.array([can[i] not in hist for i in range(h, 2 * h)]); nw = np.array([pr[i][0] not in hterm and pr[i][1] not in hterm for i in range(h, 2 * h)])
                put(('slip_newpair', n), miss[new].sum() / max((f & new).sum(), 1)); put(('slip_newterms', n), miss[nw].sum() / max((f & nw).sum(), 1)); put(('share_newterms', n), nw.mean()); put(('share_newpair', n), new.mean())
                v, e = E.bill(K, Tt, Ut, S, h); v /= base; put(('short', n), v); put(('short_wrong', n), e); put(('short_found', n), (K & Tt).sum() / nt); put(('short_steps', n), s / base)
                # short check first, then full proof of every accepted pair
                t = int((K & Tt).sum()); mk = miss & K; put(('short_then_proof', n), v + (t * (N - s) + ((N + 1) / (d[mk] + 1)).sum()) / t / base)
                put(('fresh', n), np.array([fresh(K, int(x)) for x in R]))
    res['out'] = {k: np.array(v) for k, v in out.items()}; return res
if __name__ == '__main__':
    t0 = time.time(); prac = E.WORLDS['practice']; W = E.WORLDS['deciding']; import a_worlds as M
    with Pool(6) as p:
        L = p.map(E.seen_before, [(w, 11 + i) for i, w in enumerate(prac)], 1); Z = p.map(M.one, [(w, 211 + i, L) for i, w in enumerate(W)], 1); Y = p.map(M.one, [(w, 11 + i, [l for j, l in enumerate(L) if j != i]) for i, w in enumerate(prac)], 1)
    pickle.dump((Z, Y), open(sys.argv[1], 'wb')); print(f'{time.time() - t0:.0f} s')

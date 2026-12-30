"""OTHERKIND. A connection = two chains of functions that always give the same answer. It is proposed because it holds on five objects of one kind of source (home).
False ones among them: how many does ONE object of another kind refute, against 1, 2, 5, 10, 20, 50 more objects of the home kind?
Works on a table of answers: row = chain, column = object; every column has a kind. No true connection can be refuted, so only misses count."""
import numpy as np
START, LATE, MANY, DRAWS, BOOT = 5, 30, (1, 2, 5, 10, 20, 50), 240, 400   # LATE: the same after 30 objects of the home kind have passed


def classes(O):                                            # chains with the same answers on all objects are one and the same as far as anybody can see
    return np.unique(O, axis=0)
def number(O):                                             # answers as small whole numbers, column by column
    return np.stack([np.unique(O[:, j], return_inverse=True)[1] for j in range(O.shape[1])], 1).astype(np.int32)


def test(O, kind, seed=1, START=START):
    """O: distinct chains only. Returns for every measure a value and its 95% range, chains (both ends of a pair) and starts drawn again together"""
    r = np.random.default_rng(seed); ks = np.unique(kind); by = {k: np.flatnonzero(kind == k) for k in ks}; n = len(O); W = np.vstack([np.ones(n), r.multinomial(n, np.ones(n) / n, BOOT)]); D = np.vstack([np.ones(DRAWS), r.multinomial(DRAWS, np.ones(DRAWS) / DRAWS, BOOT)]); tot = np.zeros(BOOT + 1); hit = np.zeros((len(MANY) + 1, BOOT + 1)); pairs = 0
    for d in range(DRAWS):
        h = ks[d % len(ks)]; c = r.permutation(by[h])[:START + max(MANY)]; o = ks[ks != h][r.integers(len(ks) - 1)]; x = by[o][r.integers(len(by[o]))]
        g = np.unique(O[:, c[:START]], axis=0, return_inverse=True)[1].ravel(); order = np.argsort(g, kind='stable'); cut = np.flatnonzero(np.diff(g[order])) + 1; I, J = [], []
        for m in np.split(order, cut):
            if len(m) > 1: a, b = np.triu_indices(len(m), 1); I.append(m[a]); J.append(m[b])
        if not I: continue
        I, J = np.concatenate(I), np.concatenate(J)
        if len(I) > 4000: q = r.choice(len(I), 4000, replace=False); I, J = I[q], J[q]
        w = W[:, I] * W[:, J] * D[:, d:d + 1] / len(I); pairs += len(I); tot += w.sum(1); diff = O[I][:, c[START:]] != O[J][:, c[START:]]; first = np.where(diff.any(1), diff.argmax(1), 10 ** 6)  # every start weighs the same
        for i, m in enumerate(MANY): hit[i] += w @ (first < m)
        hit[-1] += w @ (O[I, x] != O[J, x])
    s = hit / tot; q = lambda v: (float(v[0]), *np.quantile(v[1:], [.025, .975]).round(3)); worth = np.array([np.interp(s[-1, b], np.r_[0, s[:-1, b]], np.r_[0, np.log2(MANY) + 1]) for b in range(BOOT + 1)]); worth = np.where(worth < 1, worth, 2 ** (worth - 1))  # objects of the home kind that catch as much
    return dict(pairs=pairs, home={m: q(s[i]) for i, m in enumerate(MANY)}, other=q(s[-1]), worth=q(worth), against_one=q(s[-1] - s[0]), against_ten=q(s[-1] - s[MANY.index(10)]))
def verdict(t):
    if t['pairs'] < 2000: return 'TOO FEW'
    return 'BEATS TEN' if t['against_ten'][1] > 0 else 'NO BETTER THAN ONE' if t['against_one'][1] <= 0 else 'BETTER THAN ONE, NOT THAN TEN' if t['against_ten'][2] < 0 else 'BETTER THAN ONE, TEN OPEN'
def show(name, t):
    f = lambda v: f'{v[0]:.2f}'; print(f"{name:<34} {verdict(t):<30} caught by one of another kind {t['other'][0]:.3f} [{t['other'][1]:.2f},{t['other'][2]:.2f}]; home " + ' '.join(f'{m}:{f(v)}' for m, v in t['home'].items()) + f"; worth {t['worth'][0]:.1f} [{t['worth'][1]:.1f},{t['worth'][2]:.1f}] home objects; minus ten [{t['against_ten'][1]:+.2f},{t['against_ten'][2]:+.2f}] ({t['pairs']} pairs)", flush=True)


def made_up(strength, r, n=300, kinds=6, each=150, traits=60):
    """chains differ in which hidden traits of an object they react to. strength 0: every kind has a trait equally often; 1: a trait sits in some kinds only; 2: in one kind only, and there often"""
    kind = np.repeat(np.arange(kinds), each); base = 10 ** r.uniform(-2.5, -.3, traits); lean = np.where(r.random((traits, kinds)) < .5, 0., 2.); p = np.clip(base[:, None] * ((1 - strength) + strength * lean), 0, 1) if strength <= 1 else np.where(np.arange(kinds) == r.integers(0, kinds, traits)[:, None], np.clip(5 * base[:, None], 0, .9), 0)
    T = r.random((traits, len(kind))) < p[:, kind]; core = r.integers(0, 25, n); val = r.integers(0, 40, (25, len(kind))); O = val[core].copy()
    for i in range(n):
        for t in r.choice(traits, r.integers(1, 4), replace=False): O[i, T[t]] = 1000 + t
    return number(classes(O)), kind


def grows(a, b): return 'TOO FEW' if min(a['pairs'], b['pairs']) < 2000 else 'GROWS' if b['worth'][1] > a['worth'][2] else 'SHRINKS' if b['worth'][2] < a['worth'][1] else 'NOT SHOWN'


if __name__ == '__main__':
    from multiprocessing import Pool
    from power import job
    jobs = [(s, k, t) for s in (0, .6, 1, 2) for k in range(12) for t in (START, LATE)]
    with Pool(8) as P: res = dict(zip(jobs, P.starmap(job, jobs)))
    for s in (0, .6, 1, 2):
        for t in (START, LATE): T = [res[s, k, t] for k in range(12)]; v = [verdict(x) for x in T]; print(f'made-up, difference between kinds {s:.1f}, after {t:>2}: worth', ' '.join(f"{x['worth'][0]:.1f}" for x in T), '|', {x: v.count(x) for x in dict.fromkeys(v)})
        g = [grows(res[s, k, START], res[s, k, LATE]) for k in range(12)]; print('   worth after 30 against after 5:', {x: g.count(x) for x in dict.fromkeys(g)}); show('   for example', res[s, 0, START]); show('   late', res[s, 0, LATE])

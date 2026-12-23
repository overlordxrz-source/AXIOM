"""K0b (exploratory): two checks on k0.py. (1) The 15 machines only the reaction method proves: run each for 20 million steps, none may stop; and check their proofs with a second, naive checker where small enough. (2) The method on ordinary hard machines: cost against search and against the best mixture without memory (rival6: 3,002 on 'known', 91,228 on 'new', search alone 17,375 and 367,593)."""
import sys, time, collections, numpy as np; sys.path.insert(0, 'experiments/never'); import never as N, k0 as K
t0 = time.time(); z, o = np.load('scratch/never/left7.npz'), np.load('scratch/never/k0_left.npz')['o']; g, b = np.load('scratch/never/gate1_left.npz')['by'] >= 0, np.load('scratch/never/gate1b_left.npz')['by'] >= 0; blk = np.zeros(len(g), bool); blk[np.where(~g)[0]] = b
if sys.argv[1] == 'only':
    I = np.where(~g & ~blk & (o[:, 0] >= 0))[0]; print('only by reactions:', len(I), '| stop within 20 million steps:', sum(N.stops(z['m'][i], 2 * 10 ** 7) >= 0 for i in I), '| left by all three:', int((~g & ~blk & (o[:, 0] < 0)).sum()))
    def naive(tr, d):   # another formulation: least fixed point over (class, state, symbol) with stack symbols on the right, as summaries: S[x] = set of (class, state) in which control returns after popping, started in x
        n = len(tr) // 2; dep = collections.defaultdict(set); L = collections.defaultdict(set); L[0].add((0, 0)); seen = {('m', 0, 0, 0)}; todo = [('m', 0, 0, 0)]; ret = collections.defaultdict(set); callers = collections.defaultdict(set); lefts = collections.defaultdict(set)
        # item (root, class, state, symbol): root = 'm' for the empty right side, else the entry node (class, state, symbol) after a push
        def add(r, a, q, s):
            if (r, a, q, s) not in seen: seen.add((r, a, q, s)); todo.append((r, a, q, s))
        while todo:
            r, a, q, s = todo.pop(); x = int(tr[2 * q + s])
            if x < 0: return 0
            w, q2 = x & 1, x >> 2
            if x & 2:
                a2 = int(d[2 * a + w])
                if (a, w) not in L[a2]:
                    L[a2].add((a, w))
                    for (r3, q3, w3) in list(lefts[a2]): e = (a, q3, w); callers[e].add((r3, w3)); add(e, *e); [add(r3, a4, q4, w3) for a4, q4 in list(ret[e])]
                if r == 'm': add('m', a2, q2, 0)
                elif (a2, q2) not in ret[r]:
                    ret[r].add((a2, q2)); [add(r4, a2, q2, w4) for r4, w4 in list(callers[r])]
            else:
                lefts[a].add((r, q2, w))
                for (f, y) in list(L[a]): e = (f, q2, y); callers[e].add((r, w)); add(e, *e); [add(r, a4, q4, w) for a4, q4 in list(ret[e])]
        return 1
    ck = []
    for i in list(I) + list(np.where(o[:, 0] >= 0)[0][:60]):
        j, s = o[i, 0], o[i, 1]; tr = N.mirror(z['m'][i]) if s else np.ascontiguousarray(z['m'][i], np.int8); d, _ = K.build(tr, *K.STEPS[j]); ck.append(naive(tr, d)); assert N.closure(tr, d)[0] == 1
    bad = sum(naive(np.ascontiguousarray(m, np.int8), N.suffix(3)) for m in N.sample(5, 3000, 9, 20000)[0][:0]); print('second checker accepts', sum(ck), 'of', len(ck)); m, k, _ = N.sample(5, 3000, 9, 200000); late = m[k > 15][:150]; r = [(naive(np.ascontiguousarray(x, np.int8), d), N.closure(x, d)[0]) for x in list(late) + list(z['m'][:60]) for d in (N.suffix(2), N.suffix(4))]; print('second checker = closure():', sum(a == b for a, b in r), 'of', len(r), 'accepted', sum(a for a, b in r), '| stopping machines accepted', sum(a for a, b in r[:300]))
else:
    H, br, need, d = [], [], [], []; got = set()
    for f in ('scratch/never/count2/count2_5_1.npz', 'scratch/never/count2b/count2_5_2.npz'): q = np.load(f); new = ~np.isin(q['branch'], list(got)); [a.append(q[k][new]) for a, k in ((H, 'm'), (br, 'branch'), (need, 'need'))]; got |= set(q['branch'].tolist())
    H, br, need = map(np.concatenate, (H, br, need)); u = np.random.default_rng(3).permutation(np.unique(br)); te = np.where(~np.isin(br, u[:len(u) // 2]) & (need >= 4) & (need <= 7))[0]; te = np.random.default_rng(6).permutation(te)[:2500]; x = [K.ladder(H[i]) for i in te]; c = np.array([a[3] for a in x]); ok = np.array([a[0] >= 0 for a in x]); print(f'held-out machines needing 4 to 7 classes, sample {len(te)}: proved {ok.mean():.4f}, moves mean {c.mean():.0f}, median {np.median(c):.0f}'); [print(f'   needs {q}: {(need[te] == q).sum()}, proved {ok[need[te] == q].mean():.3f}, mean {c[need[te] == q].mean():.0f}') for q in (4, 5, 6, 7)]
print(f'[{time.time() - t0:.0f}s]')

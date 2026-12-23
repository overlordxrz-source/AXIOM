"""LIVE1, see LIVE1.md: three real rounds with the real engine; memory only from the learner's own live proofs.
live1.py accept OUT0 OUT1 | build FIELD STAGE DIR | score DIR
STAGE 1: N resemblance alone, X every fourth place from a second resemblance order. 2: L1, one round of memory. 3: L2, two rounds; P, L2 consulting a random eighth of its stock;
on 1,200 problems per field H (the human's facts first), T (a teacher's memory), D (L2's proofs re-dealt); second tries on a random half of N's failures: B2, X2, M2.
Engine output of stage k is read from DIR/out{k}_{FIELD}; facts the finisher refuses from results/LOOP3/live1_refused.txt"""
import sys, re, gzip, os, collections, numpy as np
R = np.load('results/X18/record.npz'); S, Sp, D, Dp, fam, copy, MOD = (R[k] for k in ('S', 'Sp', 'D', 'Dp', 'fam', 'copy', 'mod')); n = len(fam); nd = np.diff(Dp); B, SHARE = 16, 4; FN = ['numbers', 'sequences', 'maps']; REF = 'results/LOOP3/live1_refused.txt'; NCTRL = int(os.environ.get('NCTRL', '1200')); LIMIT = int(os.environ.get('LIMIT', '0'))
names = [l.rstrip('\n') for l in gzip.open('results/X18/names.txt.gz', 'rt')]; good = lambda x: all(c.isalnum() or c in "._'?!" or ord(c) > 127 for c in x) and '_private' not in x
own = re.compile(r'^(Nat\.ToInt|Int\.Internal|Int\.Nonneg|Int\.Linear|Nat\.Internal|Lean\.|Std\.\w*Package|\w+(\.\w+)*\.inst\w*Package)')
closed = lambda u, strict=False: u[1] == '1' and len(u) > 5 and u[3] == 'kernel' and not any(x and (strict or not own.match(x)) for x in u[5].split(','))
ALL, SOME = ('N', 'X', 'L1', 'L2', 'P'), ('H', 'T', 'D'); SECOND = ('B2', 'X2', 'M2')
def problems(G):   # scored as in OWN7: at least two needed facts, no near copy, not provable without facts
    free = set()
    for l in gzip.open(f'results/LOOP3/own{7 if G == 0 else 4}_engine.tsv.gz', 'rt'):
        u = l.rstrip('\n').split('\t'); i, k, _ = u[0].split(':')
        if k == 'none' and closed(u): free.add(int(i))
    Q = np.array([i for i in range(n) if fam[i] == G and nd[i] >= 2 and not copy[i] and i not in free and good(names[i])]); g = np.random.default_rng([20, G]); o = g.permutation(len(Q))
    if LIMIT: o = o[:LIMIT]
    block = np.full(len(Q), -1); block[o] = np.arange(len(o)) % 3; keep = block >= 0; return Q[keep], block[keep]
def similar(Q):   # as OWN11: weights of the whole library, cosine
    post = collections.defaultdict(list)
    for i in range(n):
        for s in S[Sp[i]:Sp[i + 1]]: post[int(s)].append(i)
    at = np.full(n, -1); at[Q] = np.arange(len(Q)); M = np.zeros((len(Q), len(Q)), np.float32)
    for s, v in post.items():
        j = at[np.array(v)]; j = j[j >= 0]
        if len(j): M[np.ix_(j, j)] += np.float32(np.log(n / len(v)) ** 2)
    d = np.sqrt(np.diag(M)) + 1e-9; return M / d[:, None] / d[None, :], {k: np.array(v) for k, v in post.items()}
def resemblance(Q, post, ok, power=2, kappa=.3, k=4):   # S' (power 2, .3) and the second order X (power 1, 3), both from the reviewers; only facts stated before that the finisher takes
    ln = np.diff(Sp).astype(float); mean = np.cumsum(ln) / np.arange(1, n + 1); out = []
    for i in Q:
        a = np.zeros(i)
        for s in S[Sp[i]:Sp[i + 1]]: p = post[int(s)]; c = np.searchsorted(p, i); a[p[:c]] += np.log((i + 1) / (c + 1)) ** power
        v = np.where(ok[:i], a / (kappa + ln[:i] / mean[i - 1]), -1.); o = np.argsort(-v, kind='stable')[:k * B]; out.append(o[v[o] >= 0].tolist())
    return out
def bundle(SL, L):   # three of four places for resemblance, one for the second list; B different facts
    b = []; seen = set(); x = y = t = 0
    while len(b) < B and (x < len(SL) or y < len(L)):
        A, z = (SL, x) if t % SHARE < SHARE - 1 else (L, y)
        while z < len(A) and A[z] in seen: z += 1
        if z < len(A): b.append(A[z]); seen.add(A[z]); z += 1
        if t % SHARE < SHARE - 1: x = z
        else: y = z
        t += 1
    return b
def links(i, sim, stock, ok):   # stock: list of (position, facts); the 100 most similar remembered problems, weighted votes, ties by use counts
    if not stock: return []
    v = np.array([sim[p] for p, _ in stock]); o = np.argsort(-v, kind='stable')[:100]; w = collections.defaultdict(float); c = collections.Counter(f for _, F in stock for f in F)
    for k in o:
        if v[k] > 0:
            for f in stock[k][1]: w[f] += float(v[k])
    return sorted((f for f in w if f < i and ok[f]), key=lambda f: (-w[f], -c[f], f))[:4 * B]
def second(SL, L):   # after N has failed: the first 8 of resemblance again, then 8 new facts of the list; filled up with resemblance beyond N
    N = SL[:B]; b = N[:B // 2] + [f for f in L if f not in N][:B // 2]; return b + [f for f in SL[B:] if f not in b][:B - len(b)]
def read(f):   # (problem, arm) -> (closed, facts used, milliseconds, closed under the strict leak filter)
    at = {x: j for j, x in enumerate(names)}; r = {}
    for l in open(f):
        u = l.rstrip('\n').split('\t'); g, i, arm = u[0].split('|'); y = closed(u); r[int(i), arm] = (y, sorted({at[x] for x in u[4].split(',') if x in at}) if y else [], int(u[2]), closed(u, True))
    return r
def bundles(d, G):
    b = {}
    for k in (1, 2, 3):
        if os.path.exists(f'{d}/bun{k}_{G}.npz'): z = np.load(f'{d}/bun{k}_{G}.npz'); b.update({(int(i), str(a)): f[f >= 0].tolist() for i, a, f in zip(z['i'], z['a'], z['f'])})
    return b
if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'accept':
        o = [open(f, 'w') for f in sys.argv[2:4]]; [o[t % 2].write(f'{j}:grind\ttrivial\tgrind only [_root_.{names[j]}]\n') for t, j in enumerate(j for j in range(n) if good(names[j]))]
    elif what == 'build':
        G, k, d = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; Q, blk = problems(G); bad = {int(x) for x in open(REF)}; ok = np.array([good(x) for x in names[:n]]); ok[list(bad)] = False; M, post = similar(Q); SL = resemblance(Q, post, ok); I, A, F = [], [], []
        def put(i, a, b): assert len(set(b)) == len(b) <= B and all(f < i and ok[f] for f in b); I.append(int(i)); A.append(a); F.append(b + [-1] * (B - len(b)))
        XL = resemblance(Q, post, ok, 1, 3.) if k != 2 else None
        if k == 1:
            for p, i in enumerate(Q): put(i, 'N', bundle(SL[p], [])); put(i, 'X', bundle(SL[p], XL[p]))
        else:
            b = bundles(d, G); r1 = read(f'{d}/out1_{G}'); st = lambda r, arm, z: [e for e in [(p, [f for f in r[int(i), arm][1] if f in b[int(i), arm]]) for p, i in enumerate(Q) if blk[p] == z and r[int(i), arm][0]] if e[1]]; st1 = [st(r1, 'N', z) for z in range(3)]   # proofs found without memory in block z
            if k == 2: [put(i, 'L1', bundle(SL[p], links(int(i), M[p], st1[(blk[p] - 1) % 3], ok))) for p, i in enumerate(Q)]
            else:
                r2 = read(f'{d}/out2_{G}'); st2 = [st(r2, 'L1', z) for z in range(3)]; g = np.random.default_rng([21, G]); C = set(g.permutation(len(Q))[:NCTRL].tolist()); half = np.random.default_rng([24, G]).random(len(Q)) < .5; g8 = np.random.default_rng([23, G])
                T = [(q, [int(f) for f in sorted(set(D[Dp[j]:Dp[j + 1]].tolist())) if ok[f]]) for q, j in enumerate(Q)]
                for p, i in enumerate(Q):
                    z = blk[p]; X = st1[(z - 2) % 3] + st2[(z - 1) % 3]; assert all(q != p and blk[q] != z for q, _ in X); lk = links(int(i), M[p], X, ok); put(i, 'L2', bundle(SL[p], lk)); e = [X[a] for a in np.sort(g8.permutation(len(X))[:-(-len(X) // 8)])]; put(i, 'P', bundle(SL[p], links(int(i), M[p], e, ok)))
                    if p in C:
                        need = [f for f in T[p][1]][:B]; put(i, 'H', need + [f for f in SL[p] if f not in need][:B - len(need)]); put(i, 'T', bundle(SL[p], links(int(i), M[p], [t for t in T if blk[t[0]] != z], ok))); o = g.permutation(len(X)); put(i, 'D', bundle(SL[p], links(int(i), M[p], [(X[a][0], X[c][1]) for a, c in enumerate(o)], ok)))
                    if half[p] and not r1[int(i), 'N'][0]: put(i, 'B2', [f for f in SL[p][B:2 * B]]); put(i, 'X2', second(SL[p], XL[p])); put(i, 'M2', second(SL[p], lk))
        np.savez_compressed(f'{d}/bun{k}_{G}.npz', i=np.array(I), a=np.array(A), f=np.array(F))
        with open(f'{d}/in{k}_{G}', 'w') as o: [o.write(f'{G}|{i}|{a}\t{names[i]}\t(intros; grind only [{", ".join("_root_." + names[x] for x in f if x >= 0)}])\n') for i, a, f in zip(I, A, F)]
        print(FN[G], 'stage', k, dict(collections.Counter(A)), 'problems', len(Q), 'blocks', np.bincount(blk).tolist(), '' if k == 1 else f'stock per block without memory {[len(x) for x in st1]}' + ('' if k == 2 else f', with one round of memory {[len(x) for x in st2]}'))
    else:
        d = sys.argv[2]; out = []; say = lambda s='': (out.append(s), print(s, flush=True)); ARMS = ALL + SOME + SECOND; col = {a: j for j, a in enumerate(ARMS)}; Y, YS, MS, FI, IDX = [], [], [], [], []
        for G in (0, 1, 2):
            Q, blk = problems(G); r = {}
            for k in (1, 2, 3):
                q = read(f'{d}/out{k}_{G}'); w = {(int(i), str(a)) for i, a in zip(*(lambda z: (z['i'], z['a']))(np.load(f'{d}/bun{k}_{G}.npz')))}; assert set(q) == w, (FN[G], k, 'missing or extra lines', len(w - set(q)), len(set(q) - w)); r.update(q)
            f = lambda t: np.array([[float(r[int(i), a][t]) if (int(i), a) in r else np.nan for a in ARMS] for i in Q]); Y.append(f(0)); YS.append(f(3)); MS.append(f(2)); FI += [(G, int(MOD[i])) for i in Q]; IDX += Q.tolist(); say(f'{FN[G]}: {len(Q)} problems')
            for a in ARMS: v = Y[-1][:, col[a]]; m = ~np.isnan(v); say(f'   {a:2s} closes {int(v[m].sum())} of {m.sum()} ({v[m].mean():.1%}); without memory on the same problems {int(Y[-1][m, 0].sum())}; engine milliseconds, median {np.median(MS[-1][m, col[a]]):.0f}, mean with a cap of 2 s {np.minimum(MS[-1][m, col[a]], 2000).mean():.0f}')
        Y, YS, FI, IDX = np.concatenate(Y), np.concatenate(YS), np.array(FI), np.array(IDX); u, k = np.unique(FI[:, 0] * 10 ** 6 + FI[:, 1], return_inverse=True); uf = u // 10 ** 6; g = np.random.default_rng(1); draws = np.concatenate([g.choice(np.where(uf == f)[0], (4000, (uf == f).sum())) for f in range(3)], 1)
        def diff(a, b, sel=None, Z=None, show=True, tag='pooled'):   # per 100 problems; files resampled within fields
            Z = Y if Z is None else Z; e = Z[:, col[a]] - Z[:, col[b]]; m = ~np.isnan(e) & (True if sel is None else sel); E, W = np.bincount(k, np.where(m, e, 0), len(u)), np.bincount(k, m.astype(float), len(u)); v = 100 * E[draws].sum(1) / np.maximum(W[draws].sum(1), 1); lo, hi = np.percentile(v, [2.5, 97.5]); c = 100 * E.sum() / W.sum()
            if show: say(f'   {a} - {b} {tag}: {c:+.2f} per 100 [{lo:+.2f}, {hi:+.2f}]; only {a} {int((e[m] > 0).sum())}, only {b} {int((e[m] < 0).sum())}, n {int(m.sum())}')
            return c, lo, hi
        res = {}
        for a, b in (('L2', 'N'), ('L2', 'X'), ('X', 'N'), ('L2', 'P'), ('L2', 'L1'), ('L1', 'N'), ('L2', 'D'), ('D', 'N'), ('T', 'N'), ('H', 'N')):
            res[a, b] = diff(a, b); [diff(a, b, FI[:, 0] == f, tag=FN[f]) for f in range(3)]
        say('SECOND TRY after N has failed (a reading, no verdict)'); [(diff(a, b), [diff(a, b, FI[:, 0] == f, tag=FN[f]) for f in range(3)]) for a, b in (('M2', 'B2'), ('M2', 'X2'), ('X2', 'B2'))]
        say('READINGS beside the verdicts, pooled'); big = np.zeros(len(IDX), bool)
        for f in range(3): v, c = np.unique(FI[FI[:, 0] == f, 1], return_counts=True); big |= (FI[:, 0] == f) & (FI[:, 1] == v[c.argmax()])
        last = [x.split('.')[-1] for x in names]; first = {}; [first.setdefault(x, j) for j, x in enumerate(last)]; rep = np.array([first[last[i]] < i for i in IDX]); slv = np.array([bool(own.match(names[i])) for i in IDX])
        for t, sel, Z in (('without the largest file of each field', ~big, None), ('without repeated last names', ~rep, None), ("without the solver's own theorems", ~slv, None), ('strict leak filter', None, YS)): [diff(a, b, sel, Z, tag=t) for a, b in (('L2', 'N'), ('L2', 'X'), ('L2', 'P'), ('L2', 'D'))]
        pos = lambda *x: res[x][1] > 0
        say(); say('OUTCOME by the table in LIVE1.md (first row that fits)')
        if not pos('H', 'N'): v = 'H - N not above 0: NOTHING IS READ'
        elif res['L2', 'N'][2] < 0: v = 'THIS MEMORY HARMS: closed'
        elif not pos('L2', 'N'): v = 'UNDECIDED: not shown, but a lead of 1 in 100 is not excluded' if res['L2', 'N'][2] >= 1 else 'CLOSED for own proofs of this kind (a teacher\'s memory does help)' if pos('T', 'N') else 'CLOSED for memory consulted in this way (less than 1 in 100)'
        elif not pos('L2', 'X'): v = 'NO MORE THAN A SECOND ORDER WITHOUT MEMORY WAS SHOWN'
        elif not pos('L2', 'D'): v = 'OFTEN-USED FACTS HELP, NOT SIMILAR PROBLEMS: closed for links'
        elif not pos('L2', 'P'): v = 'OWN MEMORY PAYS, GROWTH NOT SHOWN'
        else: v = 'OWN MEMORY PAYS, AND MORE OF IT PAYS MORE'
        say(v); open(f'{d}/score.txt', 'w').write('\n'.join(out) + '\n')

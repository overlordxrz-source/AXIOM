"""LIVE1, see LIVE1.md: three real rounds with the real engine; memory only from the learner's own live proofs.
live1.py accept OUT0 OUT1 | build FIELD STAGE DIR | score DIR.  STAGE: 1 = no memory; 2 = one round of memory; 3 = two rounds, and the controls: H the human's own facts first (ceiling), T a teacher's memory, D the memory re-dealt.
Engine output of stage k is read from DIR/out{k}_{FIELD}; facts the finisher refuses from results/LOOP3/live1_refused.txt"""
import sys, re, gzip, os, collections, numpy as np
R = np.load('results/X18/record.npz'); S, Sp, D, Dp, fam, copy, MOD = (R[k] for k in ('S', 'Sp', 'D', 'Dp', 'fam', 'copy', 'mod')); n = len(fam); nd = np.diff(Dp); B, SHARE = 16, 4; FN = ['numbers', 'sequences', 'maps']; REF = 'results/LOOP3/live1_refused.txt'; NCTRL = int(os.environ.get('NCTRL', '1200')); LIMIT = int(os.environ.get('LIMIT', '0'))
names = [l.rstrip('\n') for l in open(os.environ['NAMES'])]; good = lambda x: all(c.isalnum() or c in "._'?!" or ord(c) > 127 for c in x) and '_private' not in x
own = re.compile(r'^(Nat\.ToInt|Int\.Internal|Int\.Nonneg|Int\.Linear|Nat\.Internal|Lean\.|Std\.\w*Package|\w+(\.\w+)*\.inst\w*Package)')
closed = lambda u: u[1] == '1' and len(u) > 5 and u[3] == 'kernel' and not any(x and not own.match(x) for x in u[5].split(','))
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
def resemblance(Q, post, ok):   # the reviewer's S': sum of squared weights of shared symbols / (.3 + length / mean length); only facts stated before, only facts the finisher takes
    ln = np.diff(Sp).astype(float); mean = np.cumsum(ln) / np.arange(1, n + 1); out = []
    for i in Q:
        a = np.zeros(i)
        for s in S[Sp[i]:Sp[i + 1]]: p = post[int(s)]; c = np.searchsorted(p, i); a[p[:c]] += np.log((i + 1) / (c + 1)) ** 2
        v = np.where(ok[:i], a / (.3 + ln[:i] / mean[i - 1]), -1.); o = np.argsort(-v, kind='stable')[:2 * B]; out.append(o[v[o] >= 0].tolist())
    return out   # 2B candidates per problem
def bundle(SL, L):   # three of four places for resemblance, one for memory; B different facts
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
    return sorted((f for f in w if f < i and ok[f]), key=lambda f: (-w[f], -c[f], f))[:2 * B]
def read(f):   # x -> (closed, facts of the bundle used, milliseconds)
    at = {x: j for j, x in enumerate(names)}; r = {}
    for l in open(f):
        u = l.rstrip('\n').split('\t'); g, i, arm = u[0].split('|'); y = closed(u); r[int(i), arm] = (y, sorted({at[x] for x in u[4].split(',') if x in at}) if y else [], int(u[2]))
    return r
def sets(d, G):   # stock of each round: only facts that were in the bundle
    b = {}
    for k in (1, 2, 3):
        if os.path.exists(f'{d}/bun{k}_{G}.npz'): z = np.load(f'{d}/bun{k}_{G}.npz'); b.update({(int(i), str(a)): set(f[f >= 0].tolist()) for i, a, f in zip(z['i'], z['a'], z['f'])})
    return b
if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'accept':
        o = [open(f, 'w') for f in sys.argv[2:4]]; [o[t % 2].write(f'{j}:grind\ttrivial\tgrind only [_root_.{names[j]}]\n') for t, j in enumerate(j for j in range(n) if good(names[j]))]
    elif what == 'build':
        G, k, d = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; Q, blk = problems(G); bad = {int(x) for x in open(REF)}; ok = np.array([good(x) for x in names[:n]]); ok[list(bad)] = False; M, post = similar(Q); SL = resemblance(Q, post, ok); pos = {int(i): p for p, i in enumerate(Q)}; I, A, F = [], [], []
        def add(i, a, L): b = bundle(SL[pos[i]], L); I.append(i); A.append(a); F.append(b + [-1] * (B - len(b)))
        if k == 1: [add(int(i), 'N', []) for i in Q]
        else:
            b = sets(d, G); r1 = read(f'{d}/out1_{G}'); st = lambda r, arm, z: [(p, [f for f in r[int(i), arm][1] if f in b[int(i), arm]]) for p, i in enumerate(Q) if blk[p] == z and r[int(i), arm][0]]; st1 = [[e for e in st(r1, 'N', z) if e[1]] for z in range(3)]   # proofs found without memory in block z
            if k == 2: [add(int(i), 'L1', links(int(i), M[p], st1[(blk[p] - 1) % 3], ok)) for p, i in enumerate(Q)]
            else:
                r2 = read(f'{d}/out2_{G}'); st2 = [[e for e in st(r2, 'L1', z) if e[1]] for z in range(3)]; g = np.random.default_rng([21, G]); C = set(g.permutation(len(Q))[:NCTRL].tolist())
                for p, i in enumerate(Q):
                    z = blk[p]; X = st1[(z - 2) % 3] + st2[(z - 1) % 3]; add(int(i), 'L2', links(int(i), M[p], X, ok))
                    if p in C:
                        T = [(q, [int(f) for f in sorted(set(D[Dp[j]:Dp[j + 1]].tolist())) if ok[f]]) for q, j in enumerate(Q) if blk[q] != z]; add(int(i), 'T', links(int(i), M[p], T, ok)); need = [int(f) for f in sorted(set(D[Dp[i]:Dp[i + 1]].tolist())) if ok[f]][:B]; hb = need + [f for f in SL[p] if f not in need][:B - len(need)]; I.append(int(i)); A.append('H'); F.append(hb + [-1] * (B - len(hb))); o = g.permutation(len(X)); add(int(i), 'D', links(int(i), M[p], [(X[a][0], X[c][1]) for a, c in enumerate(o)], ok))
        F = np.array(F); np.savez_compressed(f'{d}/bun{k}_{G}.npz', i=np.array(I), a=np.array(A), f=F)
        with open(f'{d}/in{k}_{G}', 'w') as o: [o.write(f'{G}|{i}|{a}\t{names[i]}\t(intros; grind only [{", ".join("_root_." + names[x] for x in f if x >= 0)}])\n') for i, a, f in zip(I, A, F)]
        print(FN[G], 'stage', k, collections.Counter(A), 'problems', len(Q), 'blocks', np.bincount(blk).tolist(), '' if k == 1 else f'stock per round without memory {[len(x) for x in st1]}' + ('' if k == 2 else f', with one round of memory {[len(x) for x in st2]}'))
    else:
        d = sys.argv[2]; out = []; say = lambda s: (out.append(s), print(s, flush=True)); rows = []
        for G in (0, 1, 2):
            if not os.path.exists(f'{d}/out3_{G}'): continue
            Q, blk = problems(G); r = {}; [r.update(read(f'{d}/out{k}_{G}')) for k in (1, 2, 3)]; assert all((int(i), a) in r for i in Q for a in ('N', 'L1', 'L2')); say(f'{FN[G]}: {len(Q)} problems')
            for a in ('N', 'L1', 'L2', 'H', 'T', 'D'): X = [i for i in Q if (int(i), a) in r]; c = sum(r[int(i), a][0] for i in X); m = sum(r[int(i), 'N'][0] for i in X); say(f'   {a:2s} closes {c} of {len(X)} ({c / len(X):.1%}); without memory on the same problems {m}; engine seconds per problem {np.mean([r[int(i), a][2] for i in X]) / 1000:.2f}')
            rows += [(G, int(MOD[i]), *[float(r[int(i), a][0]) if (int(i), a) in r else np.nan for a in ('N', 'L1', 'L2', 'T', 'D', 'H')]) for i in Q]
        X = np.array(rows); key = X[:, 0] * 1e6 + X[:, 1]; u, k = np.unique(key, return_inverse=True); g = np.random.default_rng(1); col = dict(N=2, L1=3, L2=4, T=5, D=6, H=7)
        def diff(a, b, G=None):   # per 100 problems; files resampled within each field
            e = X[:, col[a]] - X[:, col[b]]; m = ~np.isnan(e) & (True if G is None else X[:, 0] == G); E, W = np.bincount(k, np.where(m, e, 0), len(u)), np.bincount(k, m.astype(float), len(u)); num, den = np.zeros(4000), np.zeros(4000)
            for f in np.unique(X[:, 0]): j = np.where(u // 1e6 == f)[0]; I = g.choice(j, (4000, len(j))); num += E[I].sum(1); den += W[I].sum(1)
            v = 100 * num / np.maximum(den, 1); lo, hi = np.percentile(v, [2.5, 97.5]); say(f'   {a} - {b} {"pooled" if G is None else FN[int(G)]}: {100 * E.sum() / W.sum():+.2f} per 100 [{lo:+.2f}, {hi:+.2f}]; only {a} {int((e[m] > 0).sum())}, only {b} {int((e[m] < 0).sum())}, n {int(m.sum())}'); return lo, hi
        res = {}
        for a, b in (('L2', 'N'), ('L2', 'L1'), ('L1', 'N'), ('L2', 'D'), ('D', 'N'), ('T', 'N'), ('H', 'N')):
            res[a, b] = diff(a, b)
            for G in np.unique(X[:, 0]): diff(a, b, G)
        c = res['H', 'N'][0] > 0; say(f'control, the human\'s own facts above none: {"YES" if c else "NO"}')
        for t, x in (('1. own memory pays with the real engine', ('L2', 'N')), ('2. more own experience pays more', ('L2', 'L1')), ('3. it is which problem the proof belonged to', ('L2', 'D'))): lo, hi = res[x]; say(f'{t}: ' + ('YES' if lo > 0 else 'BELOW ZERO' if hi < 0 else 'NOT SHOWN' if c else 'NOT READ, control failed'))
        open(f'{d}/score.txt', 'w').write('\n'.join(out) + '\n')

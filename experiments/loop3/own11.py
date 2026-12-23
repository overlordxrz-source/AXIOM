"""OWN11, see OWN11.md: OWN10 with a stronger resemblance order (another length normalisation). own11.py FIELD(0|1|2) NAMES ENGINE_FILES..."""
import sys, re, numpy as np
R = np.load('results/X18/record.npz'); S, Sp, D, Dp, fam, copy, MOD = (R[k] for k in ('S', 'Sp', 'D', 'Dp', 'fam', 'copy', 'mod')); nd = np.diff(Dp); n = len(fam); G, B, DRAWS = int(sys.argv[1]), 64, 3; FN = ['numbers', 'sequences', 'maps'][G]; out = []
def say(s): out.append(s); print(s, flush=True)
own = re.compile(r'^(Nat\.ToInt|Int\.Internal|Int\.Nonneg|Int\.Linear|Nat\.Internal|Lean\.|Std\.\w*Package|\w+(\.\w+)*\.inst\w*Package)')
names = [l.rstrip('\n') for l in open(sys.argv[2])]; proofs, free = {}, set()
for f in sys.argv[3:]:
    for l in open(f):
        u = l.rstrip('\n').split('\t'); i, k, e = u[0].split(':'); i = int(i)
        if fam[i] != G or u[1] != '1' or len(u) < 6 or u[3] != 'kernel' or any(x and not own.match(x) for x in u[5].split(',')): continue
        if k == 'none': free.add(i); continue
        h = {names[int(j)]: int(j) for j in D[Dp[i]:Dp[i + 1]]}; proofs.setdefault(i, []).append(sorted({h[x] for x in u[4].split(',') if x in h}) or sorted(set(int(j) for j in D[Dp[i]:Dp[i + 1]])))
proofs = {i: p for i, p in proofs.items() if i not in free and not copy[i]}; P = np.array(sorted(proofs)); np_ = len(P); assert all(x < i for i, ps in proofs.items() for p in ps for x in p)
scored = nd[P] >= 2; top = P[-1] + 1; post = {}; Pset = set(P.tolist())
for i in range(top):
    for s in S[Sp[i]:Sp[i + 1]]: post.setdefault(int(s), []).append(i)
post = {k: np.array(v) for k, v in post.items()}; Slist = {}; ln = np.diff(Sp)[:top].astype(float); mean_ln = np.cumsum(ln) / np.arange(1, top + 1)
# resemblance order, as in OWN7 (weights as of the problem's place in the library)
for i in range(top):
    sy = S[Sp[i]:Sp[i + 1]]; q = i in Pset; acc = np.zeros(i) if q else None; nn = 0.
    for s in sy:
        p = post[int(s)]; c = np.searchsorted(p, i); w = np.log((i + 1) / (c + 1)) ** 2; nn += w
        if q: acc[p[:c]] += w
    if q: v = acc / (1 + ln[:i] / mean_ln[i - 1]); o = np.argpartition(-v, min(2 * B, i - 1))[:2 * B]; Slist[i] = o[np.argsort(-v[o], kind='stable')].tolist()
# problem against problem: weights of the whole library, the same for all arms
W = {k: np.log(top / len(v)) ** 2 for k, v in post.items()}; at = np.full(top, -1); at[P] = np.arange(np_); M = np.zeros((np_, np_), np.float32)
for a, i in enumerate(P):
    for s in S[Sp[i]:Sp[i + 1]]: j = at[post[int(s)]]; M[a, j[j >= 0]] += W[int(s)]
dg = np.sqrt(np.diag(M)) + 1e-9; M /= dg[:, None] * dg[None, :]
ARMS = ['none', 'links', 'latest', 'first third', 'first two thirds', 're-dealt', 'teacher all', 'teacher latest']
def places(i, L):   # SSSL, each letter adds one new fact; returns {fact: place}
    pos = {}; SL = Slist[i]; a = b = t = 0; lim = min(B, i)
    while len(pos) < lim and (a < len(SL) or b < len(L)):
        if t % 4 < 3:
            while a < len(SL) and SL[a] in pos: a += 1
            if a < len(SL): pos[SL[a]] = len(pos) + 1
        else:
            while b < len(L) and L[b] in pos: b += 1
            if b < len(L): pos[L[b]] = len(pos) + 1
        t += 1
    return pos
def one(draw):
    g = np.random.default_rng([10, draw]); stream = g.permutation(np_); sc = scored[stream]; nq = sc.sum(); rank = np.cumsum(sc) - 1; c1, c2 = nq // 3, 2 * nq // 3; r7 = np.random.default_rng([7, draw])
    keep = {a: [] for a in ARMS}; mem = {a: {} for a in ARMS}; cnt = {a: np.zeros(top) for a in ARMS}; la = {a: np.full(top, -1.) for a in ARMS}; size = {}; win = {a: np.zeros(np_, bool) for a in ARMS}; price = {a: np.full(np_, float(B)) for a in ARMS}; near = {a: np.zeros(np_) for a in ARMS}
    for t, x in enumerate(stream):
        i = int(P[x])
        if rank[t] >= c1 and not size: size = {'latest': len(keep['links']), 'teacher latest': len(keep['teacher all'])}
        for a in ARMS:
            L = []
            if a != 'none':
                m = keep[a][-size[a]:] if a in size and size else keep[a]; cn, l1 = cnt[a], la[a]
                if a in size and size and len(keep[a]) > len(m):
                    cn = np.zeros(top); l1 = np.full(top, -1.)
                    for y in m: cn[mem[a][y]] += 1; l1[mem[a][y]] = keep_t[a][y]
                nz = np.flatnonzero(cn[:i])
                if len(m) and len(nz):
                    ma = np.array(m); v = M[x, ma]; o = np.argsort(-v, kind='stable')[:100]; near[a][x] = v[o[0]]; src = r7.permutation(ma) if a == 're-dealt' else ma; ls = np.zeros(top)
                    for y, w in zip(src[o], v[o]):
                        if w > 0: ls[mem[a][int(y)]] += w
                    c_ = cn[nz]; rc = 1 / (1 + t - l1[nz]); C = .5 * c_ / c_.sum() + .5 * rc / rc.sum(); L = nz[np.argsort(-(ls[nz] + 1e-7 * C), kind='stable')[:2 * B]].tolist()
            pos = places(i, L); ok = [p for p in proofs[i] if all(z in pos for z in p)]
            if ok: win[a][x] = True; price[a][x] = min(max(pos[z] for z in p) for p in ok)
            st = None if a == 'none' else min(proofs[i], key=len) if a.startswith('teacher') else min(ok, key=len) if ok else None
            if a == 'first third' and rank[t] >= c1 or a == 'first two thirds' and rank[t] >= c2: st = None
            if st is not None: keep[a].append(int(x)); mem[a][int(x)] = st; cnt[a][st] += 1; la[a][st] = t; keep_t.setdefault(a, {})[int(x)] = t
    third = np.empty(np_, int); third[stream] = np.where(rank < c1, 0, np.where(rank < c2, 1, 2)); return win, price, near, third, size, {a: len(keep[a]) for a in ARMS}
res = []
for dr in range(1, DRAWS + 1): keep_t = {}; res.append(one(dr))
say(f'{FN}, bundle {B}, {DRAWS} random orders of meeting; closable problems {np_}, scored {scored.sum()}')
for a in ARMS: say(f'{a:17s} closed {np.mean([r[0][a][scored].sum() for r in res]):6.0f}  thirds ' + ' '.join(f'{np.mean([r[0][a][scored & (r[3] == t)].mean() for r in res]):.1%}' for t in range(3)) + '  price ' + ' '.join(f'{np.mean([r[1][a][scored & (r[3] == t)].mean() for r in res]):.1f}' for t in range(3)) + f'  remembered {np.mean([r[5][a] for r in res]):.0f}')
say(f'remembered after the first third, per draw: {[(r[4]["latest"], r[4]["teacher latest"]) for r in res]}'); f = MOD[P]; u, k = np.unique(f, return_inverse=True); I = np.random.default_rng(1).integers(0, len(u), (4000, len(u)))
def d(a, b, w, t, unit):   # mean over draws, per 100 scored closable problems of that part; files resampled
    e = np.mean([(r[w][a].astype(float) - r[w][b]) * (scored & ((r[3] == t) if t is not None else True)) for r in res], 0); m = np.mean([(scored & ((r[3] == t) if t is not None else True)).astype(float) for r in res], 0); E, Q = np.bincount(k, e, len(u)), np.bincount(k, m, len(u)); v = E[I].sum(1) / np.maximum(Q[I].sum(1), 1e-9) * unit; lo, hi = np.percentile(v, [2.5, 97.5]); say(f'   {a} minus {b}: {E.sum() / Q.sum() * unit:+.2f} [{lo:+.2f}, {hi:+.2f}]   per draw ' + ' '.join(f'{((r[w][a].astype(float) - r[w][b])[scored & ((r[3] == t) if t is not None else True)]).mean() * unit:+.2f}' for r in res))
say('ALL, closed per 100 closable'); d('links', 'none', 0, None, 100); d('links', 're-dealt', 0, None, 100)
say('LAST THIRD, closed per 100 closable')
for a, b in [('links', 'none'), ('links', 'latest'), ('links', 'first third'), ('links', 'first two thirds'), ('first two thirds', 'first third'), ('latest', 'first third'), ('teacher all', 'none'), ('teacher all', 'teacher latest')]: d(a, b, 0, 2, 100)
say('LAST THIRD, price in places (lower is cheaper)')
for a, b in [('links', 'none'), ('links', 'latest'), ('links', 'first third'), ('teacher all', 'teacher latest')]: d(a, b, 1, 2, 1)
say('Coverage: how near is the nearest remembered problem (mean): ' + ', '.join(f'{a} {np.mean([r[2][a][scored & (r[3] == 2)].mean() for r in res]):.3f}' for a in ('links', 'latest', 'first third')))
A = np.concatenate([np.stack([r[2]['links'], r[2]['latest'], r[0]['links'], r[0]['latest']], 1)[scored & (r[3] == 2)] for r in res]); same = A[:, 0] <= A[:, 1] + 1e-6; say(f'links - latest per 100: nearest equally near ({same.sum()} cases) {100 * (A[same, 2] - A[same, 3]).mean():+.2f}; nearer with the larger stock ({(~same).sum()} cases) {100 * (A[~same, 2] - A[~same, 3]).mean():+.2f}')
open(f'results/LOOP3/own11_{FN}.txt', 'w').write('\n'.join(out) + '\n'); np.savez_compressed(f'results/LOOP3/own11_{FN}.npz', P=P, scored=scored, **{f'{w}_{a.replace(" ", "_")}': np.stack([r[z][a] for r in res]).astype(np.float32) for z, w in ((0, 'win'), (1, 'price'), (2, 'near')) for a in ARMS}, third=np.stack([r[3] for r in res]))

"""OWN13, see OWN13.md: OWN11 with the share for own links fixed, chosen by the learner, or chosen by the learner per nearness. own13.py FIELD(0|1|2) NAMES ENGINE_FILES..."""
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
PAT = ['S', 'SSSL', 'SL', 'SLLL']; FIX = ['share 0', 'share 1/4', 'share 1/2', 'share 3/4']; OWN = ['own share', 'own share by nearness']; ARMS = FIX + OWN; EPS = .1
def places(i, L, pat):
    pos = {}; SL = Slist[i]; a = b = t = 0; lim = min(B, i); two = 'L' in pat
    while len(pos) < lim and (a < len(SL) or two and b < len(L)):
        if pat[t % len(pat)] == 'S':
            while a < len(SL) and SL[a] in pos: a += 1
            if a < len(SL): pos[SL[a]] = len(pos) + 1
        else:
            while b < len(L) and L[b] in pos: b += 1
            if b < len(L): pos[L[b]] = len(pos) + 1
        t += 1
    return pos
def one(draw):
    stream = np.random.default_rng([10, draw]).permutation(np_); sc = scored[stream]; nq = sc.sum(); rank = np.cumsum(sc) - 1; c1, c2 = nq // 3, 2 * nq // 3; g6 = {a: np.random.default_rng([6, draw, k]) for k, a in enumerate(OWN)}
    keep = {a: [] for a in ARMS}; mem = {a: {} for a in ARMS}; cnt = {a: np.zeros(top) for a in ARMS}; la = {a: np.full(top, -1.) for a in ARMS}; win = {a: np.zeros(np_, bool) for a in ARMS}; price = {a: np.full(np_, float(B)) for a in ARMS}; near = {a: np.zeros(np_) for a in ARMS}; shr = {a: np.zeros(np_) for a in OWN}; rec = {a: [[], [], []] for a in OWN}; hist = {a: [] for a in OWN}
    for t, x in enumerate(stream):
        i = int(P[x])
        for a in ARMS:
            L = []; m = keep[a]; nz = np.flatnonzero(cnt[a][:i])
            if a != 'share 0' and len(m) and len(nz):
                ma = np.array(m); v = M[x, ma]; o = np.argsort(-v, kind='stable')[:100]; near[a][x] = v[o[0]]; ls = np.zeros(top)
                for y, w in zip(ma[o], v[o]):
                    if w > 0: ls[mem[a][int(y)]] += w
                c_ = cnt[a][nz]; rc = 1 / (1 + t - la[a][nz]); C = .5 * c_ / c_.sum() + .5 * rc / rc.sum(); L = nz[np.argsort(-(ls[nz] + 1e-7 * C), kind='stable')[:2 * B]].tolist()
            if a in FIX: pos = places(i, L, PAT[FIX.index(a)])
            else:
                h = hist[a][-500:]; z = 0 if a == 'own share' or len(h) < 50 else int(np.digitize(near[a][x], np.quantile(h, [1 / 3, 2 / 3]))); hist[a].append(near[a][x]); rr = rec[a][z][-(500 if a == 'own share' else 250):]
                val = np.sum(rr, 0) if rr else np.zeros(4); c = int(np.argmax(val + 1e-9 * (np.arange(4) == 0))); pi = np.full(4, EPS / 4); pi[c] += 1 - EPS; b_ = int(g6[a].choice(4, p=pi)); allp = [places(i, L, p) for p in PAT]; pos = allp[b_]; shr[a][x] = b_ / 4
            ok = [p for p in proofs[i] if all(y in pos for y in p)]; v4 = np.zeros(4)
            if ok:
                win[a][x] = True; price[a][x] = min(max(pos[y] for y in p) for p in ok); st = min(ok, key=len); keep[a].append(int(x)); mem[a][int(x)] = st; cnt[a][st] += 1; la[a][st] = t
                if a in OWN: has = np.array([all(y in q for y in st) for q in allp]); v4 = has / pi[has].sum()
            if a in OWN: rec[a][z].append(v4)
    third = np.empty(np_, int); third[stream] = np.where(rank < c1, 0, np.where(rank < c2, 1, 2)); return win, price, near, third, shr, {a: len(keep[a]) for a in ARMS}
res = [one(dr) for dr in range(1, DRAWS + 1)]
say(f'{FN}, bundle {B}, {DRAWS} random orders of meeting; closable problems {np_}, scored {scored.sum()}')
for a in ARMS: say(f'{a:17s} closed {np.mean([r[0][a][scored].sum() for r in res]):6.0f}  thirds ' + ' '.join(f'{np.mean([r[0][a][scored & (r[3] == t)].mean() for r in res]):.1%}' for t in range(3)) + '  price ' + ' '.join(f'{np.mean([r[1][a][scored & (r[3] == t)].mean() for r in res]):.1f}' for t in range(3)) + f'  remembered {np.mean([r[5][a] for r in res]):.0f}')
f = MOD[P]; u, k = np.unique(f, return_inverse=True); I = np.random.default_rng(1).integers(0, len(u), (4000, len(u)))
def d(a, b, w, t, unit):   # mean over draws, per 100 scored closable problems of that part; files resampled
    e = np.mean([(r[w][a].astype(float) - r[w][b]) * (scored & ((r[3] == t) if t is not None else True)) for r in res], 0); m = np.mean([(scored & ((r[3] == t) if t is not None else True)).astype(float) for r in res], 0); E, Q = np.bincount(k, e, len(u)), np.bincount(k, m, len(u)); v = E[I].sum(1) / np.maximum(Q[I].sum(1), 1e-9) * unit; lo, hi = np.percentile(v, [2.5, 97.5]); say(f'   {a} minus {b}: {E.sum() / Q.sum() * unit:+.2f} [{lo:+.2f}, {hi:+.2f}]   per draw ' + ' '.join(f'{((r[w][a].astype(float) - r[w][b])[scored & ((r[3] == t) if t is not None else True)]).mean() * unit:+.2f}' for r in res))
tot = {a: np.mean([r[0][a][scored].sum() for r in res]) for a in FIX}; bf = max(tot, key=tot.get); say(f'best fixed share in hindsight: {bf}')
for nm, t in (('ALL', None), ('LAST THIRD', 2)):
    say(f'{nm}, closed per 100 closable')
    for a, b in [('own share by nearness', 'own share'), ('own share by nearness', 'share 1/4'), ('own share by nearness', bf), ('own share', 'share 1/4'), ('own share by nearness', 'share 0'), ('share 1/2', 'share 1/4')]:
        if a != b: d(a, b, 0, t, 100)
nr, sh = [np.concatenate([r[z]['own share by nearness'][scored & (r[3] > 0)] for r in res]) for z in (2, 4)]; q = np.quantile(nr, [1 / 3, 2 / 3]); say('mean share given, far / middle / near thirds, after the first third of the stream: ' + ' / '.join(f'{sh[np.digitize(nr, q) == z].mean():.0%}' for z in range(3)))
V = np.stack([r[2]['share 1/4'] for r in res]); m = np.broadcast_to(scored, V.shape); q = np.quantile(V[m], [.2, .4, .6, .8]); b = np.digitize(V, q); say('fixed shares by fifths of nearness (closed %, 0 | 1/4 | 1/2 | 3/4): ' + '; '.join(f'{z + 1}: ' + ' | '.join(f'{100 * np.stack([r[0][a] for r in res])[m & (b == z)].mean():.1f}' for a in FIX) for z in range(5)))
open(f'results/LOOP3/own13_{FN}.txt', 'w').write('\n'.join(out) + '\n'); np.savez_compressed(f'results/LOOP3/own13_{FN}.npz', P=P, scored=scored, **{f'{w}_{a.replace(" ", "_").replace("/", "")}': np.stack([r[z][a] for r in res]).astype(np.float32) for z, w in ((0, 'win'), (1, 'price'), (2, 'near')) for a in ARMS}, third=np.stack([r[3] for r in res]), **{f'share_{a.replace(" ", "_")}': np.stack([r[4][a] for r in res]).astype(np.float32) for a in OWN})

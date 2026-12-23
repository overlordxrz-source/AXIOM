"""OWN9, see OWN9.md: mixed order that respects dependencies. SEED=n own9.py FIELD(1 sequences|2 maps) BUNDLE ENGINE_FILES... Facts per bundle: B DIFFERENT ones, orders take turns."""
import sys, re, numpy as np
R = np.load('results/X18/record.npz'); S, Sp, D, Dp, fam, copy = (R[k] for k in ('S', 'Sp', 'D', 'Dp', 'fam', 'copy')); nd = np.diff(Dp); MODS = R['mod']; import os, heapq; SEED = int(os.environ['SEED']); G, B = int(sys.argv[1]), int(sys.argv[2]); out = []; say = lambda s: (out.append(s), print(s, flush=True))
own = re.compile(r'^(Nat\.ToInt|Int\.Internal|Int\.Nonneg|Int\.Linear|Nat\.Internal|Lean\.|Std\.\w*Package|\w+(\.\w+)*\.inst\w*Package)')
names = [l.rstrip('\n') for l in open(sys.argv[3])]; proofs, free, tried, rej, late = {}, set(), set(), 0, 0
for f in sys.argv[4:]:
    for l in open(f):
        u = l.rstrip('\n').split('\t'); i, k, e = u[0].split(':'); i = int(i)
        if fam[i] != G: continue
        tried.add(i)
        if u[1] != '1': continue
        if len(u) < 6 or u[3] != 'kernel': rej += 1; continue
        if any(x and not own.match(x) for x in u[5].split(',')): late += 1; continue
        if k == 'none': free.add(i); continue
        h = {names[int(j)]: int(j) for j in D[Dp[i]:Dp[i + 1]]}; proofs.setdefault(i, []).append(sorted({h[x] for x in u[4].split(',') if x in h} | {h[x] for x in re.findall(r'[^,]+', u[4]) if x in h}))
for i in proofs: proofs[i] = [p if p else sorted(int(j) for j in D[Dp[i]:Dp[i + 1]]) for p in proofs[i]]   # nothing recognised as used although it does not close without facts: ask for all of them
n = len(fam); g9 = np.random.default_rng([9, SEED]); key = g9.random(n); need = np.array([len(set(D[Dp[i]:Dp[i + 1]].tolist())) for i in range(n)]); ch = [[] for _ in range(n)]
for i in range(n):
    for j in set(D[Dp[i]:Dp[i + 1]].tolist()): ch[int(j)].append(i)
h = [(key[i], i) for i in range(n) if need[i] == 0]; heapq.heapify(h); order = []
while h:
    _, i = heapq.heappop(h); order.append(i)
    for c in ch[i]:
        need[c] -= 1
        if need[c] == 0: heapq.heappush(h, (key[c], c))
assert len(order) == n; order = np.array(order); new = np.empty(n, int); new[order] = np.arange(n)
S = np.concatenate([S[Sp[i]:Sp[i + 1]] for i in order]); Sp = np.r_[0, np.cumsum(np.diff(Sp)[order])]; D = np.concatenate([new[D[Dp[i]:Dp[i + 1]]] for i in order]); Dp = np.r_[0, np.cumsum(np.diff(Dp)[order])]; fam, copy, nd, MODS = fam[order], copy[order], nd[order], MODS[order]
proofs = {int(new[i]): [sorted(int(new[x]) for x in p) for p in ps] for i, ps in proofs.items() if not copy[new[i]]}; free = {int(new[i]) for i in free}; tried = {int(new[i]) for i in tried if not copy[new[i]]}
assert all(x < i for i, ps in proofs.items() for p in ps for x in p)
best = {i: min(p, key=len) for i, p in proofs.items()}; T = np.array(sorted(tried)); q = np.array([i for i in T if nd[i] >= 2 and not copy[i] and i not in free]); top = T[-1] + 1; Q = set(q.tolist()); th = len(q) // 3; cut1, cut2 = q[th], q[2 * th]
say(f'{["numbers", "sequences", "maps"][G]}, bundle {B}: {len(T)} theorems tried; closable without facts {len(free)}; with needed facts {len(proofs)}; closed tries refused by the kernel {rej}, using something from the target or later {late}'); say(f'scored {len(q)}, of them closable {len(Q & set(proofs))}; facts used per proof, median {np.median([len(b) for b in best.values()]):.0f}')
post = {}
for i in range(top):
    for s in S[Sp[i]:Sp[i + 1]]: post.setdefault(int(s), []).append(i)
post = {k: np.array(v) for k, v in post.items()}; idfn = np.zeros(top); rng = np.random.default_rng(0)
MIX = {'S': 'S', 'S:C 3:1': 'SSSC', 'S:L 3:1': 'SSSL', 'S:C:L 2:1:1': 'SCSL', 'S:C 1:1': 'SC', 'S:L 1:1': 'SL', 'S:C:L 1:1:1': 'SCL'}; mk = list(MIX); CH = []; ARMS = CH + ['none', 'links', 'latest', 'teacher all', 'teacher first third', 'teacher latest']; tsize = None; N0 = [0]; PAT = {'none': 'S', 'counts': 'SSSC'}; size = None; r7 = np.random.default_rng(7); WIN = 500
keep = {a: [] for a in ARMS}; cnt = {a: np.zeros(top) for a in ARMS}; lst = {a: np.full(top, -1.) for a in ARMS}; sol = {a: [] for a in ARMS}; rec = {a: [] for a in CH}; used = []; r6 = {a: np.random.default_rng(6 + n) for n, a in enumerate(CH)}
def store(a, i, p): keep[a].append(i); mem[a][i] = p; cnt[a][p] += 1; lst[a][p] = i
mem = {a: {} for a in ARMS}
def head(p, tie, k): v = p + 1e-7 * tie; o = np.argpartition(-v, min(k, len(v) - 1))[:k] if len(v) > k else np.arange(len(v)); return o[np.argsort(-v[o], kind='stable')]
def bundle(O, pat):   # the pattern's letters take turns, each adds one new fact; B different facts
    inb = set(); pt = dict.fromkeys(set(pat), 0); t = 0
    while len(inb) < min(B, i) and any(pt[k] < len(O[k]) for k in pt):
        k = pat[t % len(pat)]; t += 1; o = O[k]
        while pt[k] < len(o) and int(o[pt[k]]) in inb: pt[k] += 1
        if pt[k] < len(o): inb.add(int(o[pt[k]]))
    return inb
def found(inb): return next((p for p in sorted(proofs[i], key=len) if all(x in inb for x in p)), None) if i in proofs else None
def orders(a, sim, need):
    m = np.array(keep[a], int); cn, la = cnt[a][:i], lst[a][:i]
    lim = size if a == 'latest' else tsize if a == 'teacher latest' else None
    if lim is not None:
        m = np.array(keep[a][-lim:] if lim else [], int); cn = np.zeros(i); la = np.full(i, -1.)
        for j in m: cn[mem[a][int(j)]] += 1; la[mem[a][int(j)]] = j
    rc = np.where(la >= 0, 1 / (1 + i - la), 0); C = .5 * cn / max(cn.sum(), 1) + .5 * rc / max(rc.sum(), 1e-12); O = {'S': head(sim, C, 2 * B)}
    if 'C' in need: O['C'] = head(C, sim, 2 * B)
    if 'L' in need:
        ls = np.zeros(i)
        if len(m):
            v = sim[m]; o = np.argsort(-v, kind='stable')[:100]
            for j, w in zip((r7.permutation(m) if a == 'dummy' else m)[o], v[o]):
                if w > 0: ls[mem[a][int(j)]] += w
        O['L'] = head(ls, C, 2 * B)
    return O
for i in T.tolist():
    sy = S[Sp[i]:Sp[i + 1]]; acc = np.zeros(i); nn = 0.
    for s in sy: p = post[int(s)]; p = p[:np.searchsorted(p, i)]; w = np.log((i + 1) / (len(p) + 1)); acc[p] += w * w; nn += w * w
    idfn[i] = np.sqrt(nn) + 1e-9
    if (idfn[:i] == 0).any():
        for j in np.where(idfn[:i] == 0)[0]: s2 = S[Sp[j]:Sp[j + 1]]; idfn[j] = np.sqrt(sum(np.log((j + 1) / (np.searchsorted(post[int(s)], j) + 1)) ** 2 for s in s2)) + 1e-9
    if i in free: continue
    sim = acc / (idfn[:i] * idfn[i])
    if i >= cut1 and size is None: size, tsize = NF, len(keep['teacher first third'])
    for a in ARMS[len(CH):]:
        t = a.startswith('teacher')
        if i not in Q and (a == 'none' or t):
            if t and i in proofs and not (a == 'teacher first third' and i >= cut1): store(a, i, best[i])
            continue
        pat = PAT.get(a, 'SSSL'); p = found(bundle(orders(a, sim, pat), pat))
        if i in Q: sol[a].append(p is not None)
        if t: (store(a, i, best[i]) if i in proofs and not (a == 'teacher first third' and i >= cut1) else None)
        elif p is not None and a != 'none': store(a, i, p)
    if i < cut1: NF = len(keep['links'])
    for a in CH:
        EPS = .1 if a == 'adaptive' else 1.; rr = rec[a]
        val = np.sum(rr[-WIN:], 0) if rr else np.zeros(len(mk)); c = int(np.argmax(val + 1e-9 * (np.arange(len(mk)) == 0))); pi = np.full(len(mk), EPS / len(mk)); pi[c] += 1 - EPS; b = int(r6[a].choice(len(mk), p=pi)); O = orders(a, sim, 'SCL'); p = found(bundle(O, MIX[mk[b]])); v = np.zeros(len(mk))
        if p is not None: has = np.array([k == b or all(x in inb for x in p) for k, inb in enumerate(bundle(O, MIX[x]) for x in mk)]); v = has / pi[has].sum(); store(a, i, p)
        rr.append(v)
        if i in Q: sol[a].append(p is not None)
X = {a: np.array(s, float) for a, s in sol.items()}; f = MODS[q]; u, k = np.unique(f, return_inverse=True); I = np.random.default_rng(1).integers(0, len(u), (4000, len(u))); last = np.arange(len(q)) >= 2 * th
def d(a, b, m=None): e = (X[a] - X[b]) * (1 if m is None else m); v = np.bincount(k, e, len(u))[I].sum(1); lo, hi = np.percentile(v, [2.5, 97.5]); say(f'   {a} minus {b}: {e.sum():+.0f} [{lo:+.0f}, {hi:+.0f}]'); return lo
for a in ARMS: x = X[a]; say(f'{a:17s} closed {x.sum():.0f} (thirds {x[:th].sum():.0f} {x[th:2 * th].sum():.0f} {x[2 * th:].sum():.0f}); remembered at the end {len(keep[a])}')
say(f'remembered after the first third: learner {size}, teacher {tsize}'); d('links', 'none'); cl = np.array([int(x) in proofs for x in q]); say('lead of links over none per third, as a share of the closable problems: ' + ', '.join(f'{(X["links"] - X["none"])[m].sum() / cl[m].sum():.1%} ({(X["links"] - X["none"])[m].sum():+.0f} of {cl[m].sum()})' for m in (np.arange(len(q)) < th, (np.arange(len(q)) >= th) & ~last, last))); say('teacher the same: ' + ', '.join(f'{(X["teacher all"] - X["none"])[m].sum() / cl[m].sum():.1%}' for m in (np.arange(len(q)) < th, (np.arange(len(q)) >= th) & ~last, last)))
say('LAST third only'); d('teacher all', 'none', last); d('teacher first third', 'none', last); d('teacher all', 'teacher first third', last); d('teacher all', 'teacher latest', last); d('links', 'latest', last); d('links', 'none', last)
open(f'results/LOOP3/own9_s{SEED}_{["numbers", "sequences", "maps"][G]}_{B}.txt', 'w').write('\n'.join(out) + '\n')

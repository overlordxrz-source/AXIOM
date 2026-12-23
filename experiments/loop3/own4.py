"""OWN4, rule in OWN4.md. own4.py FIELD(1 sequences|2 maps) BUNDLE ENGINE_FILES... Facts per bundle: B DIFFERENT ones, orders take turns."""
import sys, re, numpy as np
R = np.load('results/X18/record.npz'); S, Sp, D, Dp, fam, copy = (R[k] for k in ('S', 'Sp', 'D', 'Dp', 'fam', 'copy')); nd = np.diff(Dp); G, B = int(sys.argv[1]), int(sys.argv[2]); out = []; say = lambda s: (out.append(s), print(s, flush=True))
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
best = {i: min(p, key=len) for i, p in proofs.items()}; T = np.array(sorted(tried)); q = np.array([i for i in T if nd[i] >= 2 and not copy[i] and i not in free]); top = T[-1] + 1; Q = set(q.tolist()); th = len(q) // 3; cut1, cut2 = q[th], q[2 * th]
say(f'{["", "sequences", "maps"][G]}, bundle {B}: {len(T)} theorems tried; closable without facts {len(free)}; with needed facts {len(proofs)}; closed tries refused by the kernel {rej}, using something from the target or later {late}'); say(f'scored {len(q)}, of them closable {len(Q & set(proofs))}; facts used per proof, median {np.median([len(b) for b in best.values()]):.0f}')
post = {}
for i in range(top):
    for s in S[Sp[i]:Sp[i + 1]]: post.setdefault(int(s), []).append(i)
post = {k: np.array(v) for k, v in post.items()}; idfn = np.zeros(top); rng = np.random.default_rng(0)
ARMS = {'none': '', 'counts': 'C', 'links': 'CL', 'dummy': 'CD', 'counts-all': 'Ca', 'links-all': 'CLa', 'first third': 'CL1', 'first two thirds': 'CL2', 'latest': 'CLw'}
keep = {a: [] for a in ARMS}; cnt = {a: np.zeros(top) for a in ARMS}; lst = {a: np.full(top, -1.) for a in ARMS}; sol = {a: [] for a in ARMS}; size = None
def store(a, i):
    keep[a].append(i); d = best[i]; cnt[a][d] += 1; lst[a][d] = i
def head(p, tie, k): v = p + 1e-7 * tie; o = np.argpartition(-v, min(k, len(v) - 1))[:k] if len(v) > k else np.arange(len(v)); return o[np.argsort(-v[o], kind='stable')]
for i in T.tolist():
    if i == cut1: size = len(keep['first third'])
    sy = S[Sp[i]:Sp[i + 1]]; acc = np.zeros(i); nn = 0.
    for s in sy: p = post[int(s)]; p = p[:np.searchsorted(p, i)]; w = np.log((i + 1) / (len(p) + 1)); acc[p] += w * w; nn += w * w
    idfn[i] = np.sqrt(nn) + 1e-9
    if (idfn[:i] == 0).any():
        for j in np.where(idfn[:i] == 0)[0]: s2 = S[Sp[j]:Sp[j + 1]]; idfn[j] = np.sqrt(sum(np.log((j + 1) / (np.searchsorted(post[int(s)], j) + 1)) ** 2 for s in s2)) + 1e-9
    if i in free: continue
    sim = acc / (idfn[:i] * idfn[i]); hS = {}
    for a, c in ARMS.items():
        if i not in Q and a in ('none', 'counts-all', 'links-all'):
            if c[-1:] == 'a' and i in proofs: store(a, i)
            continue
        if c[-1:] == 'w' and size is not None:   # only the latest `size` proofs
            m = np.array(keep[a][-size:] if size else [], int); cn = np.zeros(i); la = np.full(i, -1.)
            for j in m: cn[best[j]] += 1; la[best[j]] = j
        else: m = np.array(keep[a], int); cn, la = cnt[a][:i], lst[a][:i]
        O = []
        if c: rec = np.where(la >= 0, 1 / (1 + i - la), 0); C = .5 * cn / max(cn.sum(), 1) + .5 * rec / max(rec.sum(), 1e-12); O = [head(sim, C, 2 * B), head(C, sim, 2 * B)]
        else: C = np.zeros(i); O = [head(sim, C, 2 * B)]
        if 'L' in c or 'D' in c:
            ls = np.zeros(i)
            if len(m):
                src = rng.permutation(m) if 'D' in c else m; v = sim[m]; o = np.argsort(-v, kind='stable')[:100]
                for j, w in zip(src[o], v[o]):
                    if w > 0: ls[best[j]] += w
            O.append(head(ls, C, 2 * B))
        inb = set(); pt = [0] * len(O); t = 0
        while len(inb) < min(B, i) and any(pt[k] < len(O[k]) for k in range(len(O))):
            k = t % len(O); t += 1
            while pt[k] < len(O[k]) and int(O[k][pt[k]]) in inb: pt[k] += 1
            if pt[k] < len(O[k]): inb.add(int(O[k][pt[k]]))
        got = i in proofs and any(all(x in inb for x in p) for p in proofs[i])
        if i in Q: sol[a].append(got)
        if c[-1:] == 'a': (store(a, i) if i in proofs else None)
        elif c and got and not (c[-1] == '1' and i >= cut1) and not (c[-1] == '2' and i >= cut2): store(a, i)
X = {a: np.array(s, float) for a, s in sol.items()}; f = R['mod'][q]; u, k = np.unique(f, return_inverse=True); I = np.random.default_rng(1).integers(0, len(u), (4000, len(u))); last = np.arange(len(q)) >= 2 * th
def d(a, b, m=None): e = (X[a] - X[b]) * (1 if m is None else m); v = np.bincount(k, e, len(u))[I].sum(1); lo, hi = np.percentile(v, [2.5, 97.5]); say(f'   {a} minus {b}: {e.sum():+.0f} [{lo:+.0f}, {hi:+.0f}]'); return e.sum(), lo, hi
for a in ARMS: x = X[a]; say(f'{a:17s} closed {x.sum():.0f} (thirds {x[:th].sum():.0f} {x[th:2 * th].sum():.0f} {x[2 * th:].sum():.0f}); remembered at the end {len(keep[a]) if a != "latest" else size}')
cl = np.array([i in proofs for i in q]); say(f'closable per third {cl[:th].sum()} {cl[th:2 * th].sum()} {cl[2 * th:].sum()}; files {len(u)}, in the last third {len(np.unique(f[last]))}'); say('ALL SCORED PROBLEMS'); d('counts', 'none'); a, b = d('links', 'counts'), d('links', 'dummy'); d('counts-all', 'none'); d('links-all', 'counts-all'); d('links-all', 'links'); say(f'1. own links pay for their places: {"YES" if a[1] > 0 and b[1] > 0 else "NO"}')
say('LAST THIRD ONLY'); d('first third', 'none', last); s = d('first two thirds', 'first third', last); a = d('links', 'first third', last); say(f'2. more experience helps on the same problems: {"YES" if a[1] > 0 and s[0] >= 0 else "NO"}'); b = d('links', 'latest', last); say(f'3. amount, not only nearness: {"AMOUNT" if b[1] > 0 else "NEARNESS CANNOT BE EXCLUDED"}')
open(f'results/LOOP3/own4_{["", "sequences", "maps"][G]}_{B}.txt', 'w').write('\n'.join(out) + '\n')

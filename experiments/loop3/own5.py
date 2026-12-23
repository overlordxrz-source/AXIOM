"""OWN5, exploratory, see OWN5.md: own4.py with other memories; also stores the outcome of every problem. own5.py FIELD(1 sequences|2 maps) BUNDLE ENGINE_FILES... Facts per bundle: B DIFFERENT ones, orders take turns."""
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
ARMS = {'none': '', 'counts': 'C', 'links': 'CL', 'dummy': 'CD', 'counts-all': 'Ca', 'links-all': 'CLa', 'within': 'CLi', 'beyond': 'CLb', 'effort': 'CLe'}; ARMS.pop('dummy'); ARMS.pop('counts-all'); thin = np.random.default_rng(7); PW, PB = 1., 1.; reach = {}
keep = {a: [] for a in ARMS}; cnt = {a: np.zeros(top) for a in ARMS}; lst = {a: np.full(top, -1.) for a in ARMS}; sol = {a: [] for a in ARMS}; size = None
def store(a, i):
    keep[a].append(i); d = best[i]; cnt[a][d] += 1; lst[a][d] = i
def head(p, tie, k): v = p + 1e-7 * tie; o = np.argpartition(-v, min(k, len(v) - 1))[:k] if len(v) > k else np.arange(len(v)); return o[np.argsort(-v[o], kind='stable')]
import os; f0 = os.environ.get('SHARES')
if os.environ.get('COUNT'): ARMS = {'none': ''}
if f0: PW, PB = map(float, f0.split(','))
for i in T.tolist():
    sy = S[Sp[i]:Sp[i + 1]]; acc = np.zeros(i); nn = 0.
    for s in sy: p = post[int(s)]; p = p[:np.searchsorted(p, i)]; w = np.log((i + 1) / (len(p) + 1)); acc[p] += w * w; nn += w * w
    idfn[i] = np.sqrt(nn) + 1e-9
    if (idfn[:i] == 0).any():
        for j in np.where(idfn[:i] == 0)[0]: s2 = S[Sp[j]:Sp[j + 1]]; idfn[j] = np.sqrt(sum(np.log((j + 1) / (np.searchsorted(post[int(s)], j) + 1)) ** 2 for s in s2)) + 1e-9
    if i in free: continue
    sim = acc / (idfn[:i] * idfn[i]); hS = {}
    for a, c in ARMS.items():
        if i not in Q and a == 'links-all':
            if i in proofs: store(a, i)
            continue
        if False:   # only the latest `size` proofs
            m = np.array(keep[a][-size:] if size else [], int); cn = np.zeros(i); la = np.full(i, -1.)
            for j in m: cn[best[j]] += 1; la[best[j]] = j
        else: m = np.array(keep[a], int); cn, la = cnt[a][:i], lst[a][:i]
        O = []; KB = 256 if c[-1:] == 'e' else B
        if c: rec = np.where(la >= 0, 1 / (1 + i - la), 0); C = .5 * cn / max(cn.sum(), 1) + .5 * rec / max(rec.sum(), 1e-12); O = [head(sim, C, 2 * KB), head(C, sim, 2 * KB)]
        else: C = np.zeros(i); O = [head(sim, C, 2 * KB)]
        if 'L' in c or 'D' in c:
            ls = np.zeros(i)
            if len(m):
                src = rng.permutation(m) if 'D' in c else m; v = sim[m]; o = np.argsort(-v, kind='stable')[:100]
                for j, w in zip(src[o], v[o]):
                    if w > 0: ls[best[j]] += w
            O.append(head(ls, C, 2 * KB))
        inb = set(); pt = [0] * len(O); t = 0; gotB = None
        while len(inb) < min(KB, i) and any(pt[k] < len(O[k]) for k in range(len(O))):
            k = t % len(O); t += 1
            while pt[k] < len(O[k]) and int(O[k][pt[k]]) in inb: pt[k] += 1
            if pt[k] < len(O[k]): inb.add(int(O[k][pt[k]]))
            if len(inb) == B and gotB is None: gotB = i in proofs and any(all(x in inb for x in p) for p in proofs[i])
        got = i in proofs and any(all(x in inb for x in p) for p in proofs[i])
        if i in Q: sol[a].append(got if gotB is None else gotB)
        if a == 'none': reach[i] = got
        if c[-1:] == 'a': (store(a, i) if i in proofs else None)
        elif c[-1:] == 'i': (store(a, i) if i in proofs and reach[i] and thin.random() < PW else None)
        elif c[-1:] == 'b': (store(a, i) if i in proofs and not reach[i] and thin.random() < PB else None)
        elif c and got: store(a, i)
if os.environ.get('COUNT'): w = sum(1 for i in proofs if reach.get(i)); b = sum(1 for i in proofs if i in reach and not reach[i]); print('SHARES', min(1, b / w), min(1, w / b), 'within', w, 'beyond', b); sys.exit()
X = {a: np.array(s, float) for a, s in sol.items()}; f = R['mod'][q]; u, k = np.unique(f, return_inverse=True); I = np.random.default_rng(1).integers(0, len(u), (4000, len(u))); last = np.arange(len(q)) >= 2 * th
def d(a, b, m=None): e = (X[a] - X[b]) * (1 if m is None else m); v = np.bincount(k, e, len(u))[I].sum(1); lo, hi = np.percentile(v, [2.5, 97.5]); say(f'   {a} minus {b}: {e.sum():+.0f} [{lo:+.0f}, {hi:+.0f}]'); return e.sum(), lo, hi
for a in ARMS: x = X[a]; say(f'{a:17s} closed {x.sum():.0f} (thirds {x[:th].sum():.0f} {x[th:2 * th].sum():.0f} {x[2 * th:].sum():.0f}); remembered at the end {len(keep[a])}')
print('provable and in reach of resemblance', sum(1 for i in proofs if reach.get(i)), 'not in reach', sum(1 for i in proofs if i in reach and not reach[i]))
for a, b in (('links', 'none'), ('within', 'none'), ('beyond', 'none'), ('beyond', 'within'), ('effort', 'none'), ('effort', 'links'), ('links-all', 'beyond')): d(a, b)
def notice(both, W):   # choose none or links by earlier outcomes; W: window of remembered outcomes (None: all)
    n = len(q); h = {'none': [], 'links': []}; got = np.empty(n); used = 0; cur = 'none'
    for t in range(n):
        m = {a: np.mean(v[-W:] if W else v) if v else .5 for a, v in h.items()}; c = 'links' if m['links'] > m['none'] else 'none'; other = 'none' if c == 'links' else 'links'
        if not both and t % 10 == 9: c, other = other, c
        got[t] = X[c][t]; h[c].append(X[c][t]); used += c == 'links'
        if both: h[other].append(X[other][t])
    return got.sum(), used / n
for both in (True, False):
    for W in (30, 300, None): g, u = notice(both, W); say(f'noticing, {"both outcomes known" if both else "own outcome only"}, memory of {W or "all"} outcomes: closed {g:.0f}, links used on {u:.0%}  (none {X["none"].sum():.0f}, links {X["links"].sum():.0f}, better one per problem {np.maximum(X["none"], X["links"]).sum():.0f})')
np.savez_compressed(f'results/LOOP3/own5_{["", "sequences", "maps"][G]}_{B}.npz', q=q, **{a.replace(' ', '_').replace('-', '_'): X[a].astype(np.int8) for a in ARMS})
open(f'results/LOOP3/own5_{["", "sequences", "maps"][G]}_{B}.txt', 'w').write('\n'.join(out) + '\n')

"""OWN7, rule in OWN7.md: a quarter of the places for own links. own7.py FIELD(0 numbers, confirmation; 1, 2 exploration)(1 sequences|2 maps) BUNDLE ENGINE_FILES... Facts per bundle: B DIFFERENT ones, orders take turns."""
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
say(f'{["numbers", "sequences", "maps"][G]}, bundle {B}: {len(T)} theorems tried; closable without facts {len(free)}; with needed facts {len(proofs)}; closed tries refused by the kernel {rej}, using something from the target or later {late}'); say(f'scored {len(q)}, of them closable {len(Q & set(proofs))}; facts used per proof, median {np.median([len(b) for b in best.values()]):.0f}')
post = {}
for i in range(top):
    for s in S[Sp[i]:Sp[i + 1]]: post.setdefault(int(s), []).append(i)
post = {k: np.array(v) for k, v in post.items()}; idfn = np.zeros(top); rng = np.random.default_rng(0)
MIX = {'S': 'S', 'S:C 3:1': 'SSSC', 'S:L 3:1': 'SSSL', 'S:C:L 2:1:1': 'SCSL', 'S:C 1:1': 'SC', 'S:L 1:1': 'SL', 'S:C:L 1:1:1': 'SCL'}; mk = list(MIX); ARMS = ['adaptive', 'none', 'links', 'counts', 'dummy', 'first third', 'first two thirds', 'latest', 'links-all']; PAT = {'none': 'S', 'counts': 'SSSC'}; size = None; r7 = np.random.default_rng(7); EPS, WIN = .1, 500
keep = {a: [] for a in ARMS}; cnt = {a: np.zeros(top) for a in ARMS}; lst = {a: np.full(top, -1.) for a in ARMS}; sol = {a: [] for a in ARMS}; rec = []; used = []; r6 = np.random.default_rng(6)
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
    if a == 'latest' and size is not None:
        m = np.array(keep[a][-size:] if size else [], int); cn = np.zeros(i); la = np.full(i, -1.)
        for j in m: cn[mem[a][int(j)]] += 1; la[mem[a][int(j)]] = j
    rc = np.where(la >= 0, 1 / (1 + i - la), 0); C = .5 * cn / max(cn.sum(), 1) + .5 * rc / max(rc.sum(), 1e-12); O = {'S': head(sp_, C, 2 * B)}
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
    sim = acc / (idfn[:i] * idfn[i]); ln_ = np.diff(Sp)[:i]; sp_ = acc / (.3 + ln_ / max(ln_.mean(), 1e-9)) if i else sim
    if i >= cut1 and size is None: size = len(keep['first third'])
    for a in ARMS[1:]:
        if i not in Q and a in ('none', 'links-all'):
            if a == 'links-all' and i in proofs: store(a, i, best[i])
            continue
        pat = PAT.get(a, 'SSSL'); p = found(bundle(orders(a, sim, pat), pat))
        if i in Q: sol[a].append(p is not None)
        if a == 'links-all': (store(a, i, best[i]) if i in proofs else None)
        elif p is not None and a != 'none' and not (a == 'first third' and i >= cut1) and not (a == 'first two thirds' and i >= cut2): store(a, i, p)
    # the adaptive learner: chooses BEFORE trying, from earlier found proofs only
    val = np.sum(rec[-WIN:], 0) if rec else np.zeros(len(mk)); c = int(np.argmax(val + 1e-9 * (np.arange(len(mk)) == 0))); pi = np.full(len(mk), EPS / len(mk)); pi[c] += 1 - EPS; b = int(r6.choice(len(mk), p=pi)); O = orders('adaptive', sim, 'SCL'); p = found(bundle(O, MIX[mk[b]])); v = np.zeros(len(mk))
    if p is not None: has = np.array([k == b or all(x in inb for x in p) for k, inb in enumerate(bundle(O, MIX[x]) for x in mk)]); v = has / pi[has].sum(); store('adaptive', i, p)
    rec.append(v)
    if i in Q: sol['adaptive'].append(p is not None); used.append(c)
X = {a: np.array(s, float) for a, s in sol.items()}; f = R['mod'][q]; u, k = np.unique(f, return_inverse=True); I = np.random.default_rng(1).integers(0, len(u), (4000, len(u))); last = np.arange(len(q)) >= 2 * th; used = np.array(used)
def d(a, b, m=None): e = (X[a] - X[b]) * (1 if m is None else m); v = np.bincount(k, e, len(u))[I].sum(1); lo, hi = np.percentile(v, [2.5, 97.5]); say(f'   {a} minus {b}: {e.sum():+.0f} [{lo:+.0f}, {hi:+.0f}]'); return lo
for a in ARMS: x = X[a]; say(f'{a:17s} closed {x.sum():.0f} (thirds {x[:th].sum():.0f} {x[th:2 * th].sum():.0f} {x[2 * th:].sum():.0f}); remembered at the end {len(keep[a])}')
yes = lambda *t: 'YES' if all(t) else 'NO'
say('ALL SCORED PROBLEMS'); a = d('links', 'none'); b, c = d('links', 'counts'), d('links', 'dummy'); e = d('adaptive', 'none'); d('adaptive', 'links'); g = d('links-all', 'none'); d('counts', 'none')
say(f'1. own memory helps: {yes(a > 0)}'); say(f'2. it is the links: {yes(b > 0, c > 0)}'); say(f'3. the learner finds its share: {yes(e > 0)}'); say(f'   positive control, links-all above none: {yes(g > 0)}')
say('LAST THIRD ONLY'); a = d('links', 'first third', last); b = d('links', 'none', last); d('first two thirds', 'first third', last); d('adaptive', 'none', last); c = d('links', 'latest', last); ok = ((X['first two thirds'] - X['first third']) * last).sum() >= 0
say(f'4. more experience helps on the same problems, and beats none: {yes(a > 0, b > 0, ok)}'); say(f'5. amount, not nearness: {yes(c > 0)}'); say('chosen as best: ' + ', '.join(f'{m} {np.mean(used == n):.0%}' for n, m in enumerate(mk)))
shr = np.array([MIX[m].count('S') / len(MIX[m]) for m in mk]); say(f'share of places given to memory (C and L), mean over problems: {1 - shr[used].mean():.0%}')
open(f'/private/tmp/claude-501/s/973041216138/scratchpad/loop3/chk/own7sp_{["numbers", "sequences", "maps"][G]}_{B}.txt', 'w').write('\n'.join(out) + '\n')

"""own2.py with one change, checking a finding of REVIEW_HELP_OR_HURT.md: every arm gets the same number of DIFFERENT facts. own3_check.py BUNDLE main ENGINE_FILES..."""
import sys, numpy as np
R = np.load('results/X18/record.npz'); S, Sp, D, Dp, fam, copy = (R[k] for k in ('S', 'Sp', 'D', 'Dp', 'fam', 'copy')); n = len(fam); nd = np.diff(Dp); B = int(sys.argv[1]); strict = sys.argv[2] == 'strict'; out = []; say = lambda s: (out.append(s), print(s, flush=True))
need, none, al = set(), set(), set()
for f in sys.argv[3:]:
    for l in open(f): a, e, r, t = l.rstrip('\n').split('\t'); i, _, k = a.split(':'); al.add(int(i)); (need if k == 'need' else none).add(int(i)) if r == '1' else None
q = np.where((nd >= 2) & ~copy & (fam == 0))[0]; Q = set(q.tolist()); top = q[-1] + 1; feed = {i for i in al if i not in Q}; say(f'bundle {B}, {sys.argv[2]}: {len(q)} scored problems (closed with needed facts {len(need & Q)}, with none {len(none & Q)}), {len(feed)} further theorems feed the memories (closable {len(need & feed)})')
post = {}
for i in range(top):
    for s in S[Sp[i]:Sp[i + 1]]: post.setdefault(int(s), []).append(i)
post = {k: np.array(v) for k, v in post.items()}; norm = np.zeros(top); rng = np.random.default_rng(0)
arms = {'S': '', 'S+C own': 'C', 'S+C+L own': 'CL', 'S+C+dummy own': 'CD', 'S+C human': 'Ch', 'S+C+L human': 'CLh', 'S+C+dummy human': 'CDh'}; keep = {a: [] for a in arms}; cnt = {a: np.zeros(top) for a in arms}; lst = {a: np.zeros(top) for a in arms}; sol = {a: [] for a in arms}
need_of = [D[Dp[i]:Dp[i + 1]] for i in range(top)]; rk = lambda p, s: np.argsort(np.lexsort((np.arange(len(p)), -s, -p))) + 1
def store(a, i): keep[a].append(i); d = need_of[i]; cnt[a][d] += 1; lst[a][d] = i
for i in range(top):
    sy = S[Sp[i]:Sp[i + 1]]; df = np.array([np.searchsorted(post[int(s)], i) for s in sy]); idf = np.log((i + 1) / (df + 1)); norm[i] = np.sqrt((idf ** 2).sum()) + 1e-9; d = need_of[i]
    if i in Q or i in feed:
        acc = np.zeros(i)
        for s, k, w in zip(sy, df, idf): acc[post[int(s)][:k]] += w * w
        sim = acc / (norm[:i] * norm[i])
        for a, c in arms.items():
            if a.endswith('human') and i not in Q: continue
            rec = 1 / (1 + i - lst[a][:i]); C = .5 * cnt[a][:i] / max(cnt[a].sum(), 1) + .5 * rec / rec.sum(); P = [rk(sim, C if c else np.zeros(i))]
            if c: P.append(rk(C, sim))
            if 'L' in c or 'D' in c:
                ls = np.zeros(i); m = np.array(keep[a], int)
                if len(m):
                    src = rng.permutation(m) if 'D' in c else m; v = sim[m]; o = np.argsort(-v, kind='stable')[:100]
                    for j, w in zip(src[o], v[o]):
                        if w > 0: ls[need_of[j]] += w
                P.append(rk(ls, C))
            inb = set()   # B DIFFERENT facts: the orders take turns, a fact already in the bundle is skipped and costs nothing
            if len(d):
                O = [np.argsort(p) for p in P]; pt = [0] * len(O); t = 0
                while len(inb) < min(B, i):
                    o, k0 = O[t % len(O)], t % len(O)
                    while pt[k0] < i and int(o[pt[k0]]) in inb: pt[k0] += 1
                    if pt[k0] < i: inb.add(int(o[pt[k0]]))
                    t += 1
            got = i in need and len(d) > 0 and all(int(x) in inb for x in d)
            if i in Q: sol[a].append((got or i in none, got and i not in none))
            if not a.endswith('human') and got and not (strict and i in none): store(a, i)
    if len(d):
        for a in arms:
            if a.endswith('human'): store(a, i)
T = {a: np.array(s, float) for a, s in sol.items()}; f = R['mod'][q]; th = len(q) // 3; u, k = np.unique(f, return_inverse=True); I = np.random.default_rng(1).integers(0, len(u), (2000, len(u)))
for a in arms: s = T[a][:, 1]; say(f'{a:16s} closed {T[a][:, 0].sum():.0f}; without free closures {s.sum():.0f} (thirds {s[:th].sum():.0f} {s[th:2 * th].sum():.0f} {s[2 * th:].sum():.0f}); remembered {len(keep[a])}')
for a, b in (('S+C own', 'S'), ('S+C+L own', 'S+C own'), ('S+C+L own', 'S+C+dummy own'), ('S+C human', 'S'), ('S+C+L human', 'S+C human'), ('S+C+L human', 'S+C+dummy human'), ('S+C+L human', 'S+C+L own')):
    e = T[a][:, 1] - T[b][:, 1]; v = np.bincount(k, e)[I].sum(1); say(f'   {a} minus {b}: {e.sum():+.0f} [{np.percentile(v, 2.5):+.0f}, {np.percentile(v, 97.5):+.0f}]')
open(f'results/LOOP3/own3_check_{B}_{sys.argv[2]}.txt', 'w').write('\n'.join(out) + '\n')

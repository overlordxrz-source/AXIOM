"""Loop 3, replay in numbers: memory fed only by problems the loop itself could have closed (engine closes with the needed facts, and all of them stand in the bundle), against memory fed by every human proof.
One bundle of B facts per problem, equal mixture of the arm's orders. Forecast (written before running): own frequencies beat resemblance alone (.8); own links add at least 10% more solved problems to that (.35); human memory solves at least 1.5 times as many as own memory (.5).
own.py ENGINE_OUTPUT_PREFIX B"""
import sys, glob, numpy as np
R = np.load('results/X18/record.npz'); S, Sp, D, Dp, fam, copy = (R[k] for k in ('S', 'Sp', 'D', 'Dp', 'fam', 'copy')); n = len(fam); nd = np.diff(Dp); B = int(sys.argv[2]); out = []; say = lambda s: (out.append(s), print(s, flush=True))
need, none = set(), set(); al = set()
for f in glob.glob(sys.argv[1] + '*.tsv'):
    for l in open(f): a, e, r, t = l.rstrip('\n').split('\t'); i, _, k = a.split(':'); al.add(int(i)); (need if k == 'need' else none).add(int(i)) if r == '1' else None
q = np.where((nd >= 2) & ~copy & (fam == 0))[0]; say(f'{len(q)} problems, {len(al)} tried by the engine: closed with the needed facts {len(need)} ({len(need) / len(al):.0%}), with none {len(none)}'); post = {}
for i in range(n):
    if fam[i] == 0 or i < q[-1]:
        for s in S[Sp[i]:Sp[i + 1]]: post.setdefault(int(s), []).append(i)
post = {k: np.array(v) for k, v in post.items()}; top = q[-1] + 1; norm = np.zeros(top)
arms = {'S': 'S', 'S+C own': 'SC', 'S+C+L own': 'SCL', 'S+C human': 'SCh', 'S+C+L human': 'SCLh'}; mem = {a: np.zeros(top, bool) for a in arms}; cnt = {a: np.zeros(top) for a in arms}; lst = {a: np.zeros(top) for a in arms}; sol = {a: [] for a in arms}; mine = set(q.tolist())
rk = lambda p, s: np.argsort(np.lexsort((np.arange(len(p)), -s, -p))) + 1
for i in range(top):
    sy = S[Sp[i]:Sp[i + 1]]; df = np.array([np.searchsorted(post[int(s)], i) for s in sy]); idf = np.log((i + 1) / (df + 1)); norm[i] = np.sqrt((idf ** 2).sum()) + 1e-9
    if i not in mine:
        for a in arms:
            if a.endswith('human') and nd[i]: d = D[Dp[i]:Dp[i + 1]]; mem[a][i] = True; cnt[a][d] += 1; lst[a][d] = i
        continue
    acc = np.zeros(i); d = D[Dp[i]:Dp[i + 1]]
    for s, k, w in zip(sy, df, idf): acc[post[int(s)][:k]] += w * w
    sim = acc / (norm[:i] * norm[i]); 
    for a, c in arms.items():
        rec = 1 / (1 + i - lst[a][:i]); C = .5 * cnt[a][:i] / max(cnt[a].sum(), 1) + .5 * rec / rec.sum(); P = [rk(sim, C if 'C' in c else np.zeros(i))]
        if 'C' in c: P.append(rk(C, sim))
        if 'L' in c:
            ls = np.zeros(i); e = np.where(mem[a][:i] & (sim > 0))[0]
            for j in e[np.argsort(-sim[e], kind='stable')[:100]]: ls[D[Dp[j]:Dp[j + 1]]] += sim[j]
            P.append(rk(ls, C))
        m = np.min(P, 0) * len(P); ok = i in need and m[d].max() <= B or i in none; sol[a].append(ok)
        if ok or a.endswith('human'): mem[a][i] = True; cnt[a][d] += 1; lst[a][d] = i
f = R['mod'][q]; third = len(q) // 3
for a in arms: s = np.array(sol[a]); say(f'bundle {B}, {a:12s}: closed {s.sum()} ({s.mean():.1%}); by thirds {s[:third].sum()} {s[third:2 * third].sum()} {s[2 * third:].sum()}')
rng = np.random.default_rng(0); u, k = np.unique(f, return_inverse=True)
for a, b in (('S+C own', 'S'), ('S+C+L own', 'S+C own'), ('S+C+L human', 'S+C human'), ('S+C+L human', 'S+C+L own')):
    e = np.array(sol[a]) * 1. - np.array(sol[b]); v = np.bincount(k, e)[rng.integers(0, len(u), (1000, len(u)))].sum(1); say(f'   {a} minus {b}: {e.sum():+.0f} problems [{np.percentile(v, 2.5):+.0f}, {np.percentile(v, 97.5):+.0f}]')
open(f'results/LOOP3/own_{B}.txt', 'w').write('\n'.join(out) + '\n')

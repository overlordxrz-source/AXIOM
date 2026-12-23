"""ROOM.md. room.py build DIR | score DIR"""
import sys, os, numpy as np; sys.path.insert(0, 'experiments/loop3'); from live1 import *
d = sys.argv[2]; W = int(os.environ.get('PLACES', '64')); B = 64   # LIVE1's own B is 16; the counts here used 64 candidates
if sys.argv[1] == 'build':
    with open(f'{d}/in', 'w') as o:
        for G in (0, 1, 2):
            Q, blk = problems(G); Q = np.sort(np.random.default_rng([22, G]).choice(Q, 200, replace=False)); bad = {int(x) for x in open(REF)}; ok = np.array([good(x) for x in names[:n]]); ok[list(bad)] = False; M, post = similar(Q); import live1; live1.B = 64; SL = resemblance(Q, post, ok); hit = []; miss = []
            for i, L in zip(Q, SL):
                need = sorted(set(D[Dp[i]:Dp[i + 1]].tolist())); H = [f for f in need if ok[f]][:W]; hit.append(set(H) <= set(L[:W])); miss.append(len(need) - len(H)); b = H + [f for f in L if f not in H][:W - len(H)]
                for a, F in (('N', L[:W]), ('H', b)): o.write(f'{G}|{i}|{a}\t{names[i]}\t(intros; grind only [{", ".join("_root_." + names[x] for x in F)}])\n')
            print(FN[G], 'all needed facts already in N:', f'{np.mean(hit):.0%}', ' problems with a needed fact the finisher refuses:', f'{np.mean(np.array(miss) > 0):.0%}', flush=True)
else:
    r = {}
    for l in open(f'{d}/out'): u = l.rstrip('\n').split('\t'); g, i, a = u[0].split('|'); r.setdefault(int(g), {}).setdefault(int(i), {})[a] = (closed(u), int(u[2]))
    for g, v in r.items():
        v = {i: x for i, x in v.items() if len(x) == 2}; e = np.array([x['H'][0] * 1. - x['N'][0] for x in v.values()]); m = np.array([MOD[i] for i in v]); u, k = np.unique(m, return_inverse=True); I = np.random.default_rng(1).integers(0, len(u), (4000, len(u))); E, W = np.bincount(k, e), np.bincount(k); z = 100 * E[I].sum(1) / W[I].sum(1)
        print(f'{FN[g]}: {len(v)} problems; N closes {np.mean([x["N"][0] for x in v.values()]):.0%}, H closes {np.mean([x["H"][0] for x in v.values()]):.0%}; H - N {100 * e.mean():+.1f} per 100 [{np.percentile(z, 2.5):+.1f}, {np.percentile(z, 97.5):+.1f}]; only H {int((e > 0).sum())}, only N {int((e < 0).sum())}; seconds per try N {np.mean([x["N"][1] for x in v.values()]) / 1000:.2f}, H {np.mean([x["H"][1] for x in v.values()]) / 1000:.2f}')

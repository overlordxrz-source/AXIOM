"""X18: where does each store put the facts a problem needs, and what is visible before the first try? No policy is judged here.
Usage: places.py RECORD.npz OUT_PREFIX WORKER WORKERS [every-nth problem gets the fusion rival]"""
import sys, numpy as np
R = np.load(sys.argv[1]); out = sys.argv[2]; wk, nw = int(sys.argv[3]), int(sys.argv[4]); RRF = int(sys.argv[5]) if len(sys.argv) > 5 else 8
S, Sp, D, Dp, fam, mod, copy = (R[k] for k in ('S', 'Sp', 'D', 'Dp', 'fam', 'mod', 'copy')); n = len(fam); nd = np.diff(Dp); NB = 100
q = np.where((nd >= 2) & ~copy & (fam < 3))[0]; mine = set(q[wk::nw].tolist())
post = [[] for _ in range(S.max() + 1)]
for i in range(n):
    for s in S[Sp[i]:Sp[i + 1]]: post[s].append(i)
post = [np.array(p, np.int32) for p in post]; has = nd > 0
# --- memories: which facts each earlier proof is remembered to have used
rng = np.random.default_rng(0); files = np.unique(mod); badf = set(rng.permutation(files)[:len(files) // 2].tolist()); bad = np.array([m in badf for m in mod]); withn = np.where(has)[0]
needs = [D[Dp[i]:Dp[i + 1]] for i in range(n)]; first = {}; 
for i, m in enumerate(mod): first.setdefault(int(m), i)
noise = list(needs); coh = list(needs); tot = np.bincount(D, minlength=n)
for j in withn[bad[withn]]:
    e = withn[:np.searchsorted(withn, j)]; noise[j] = needs[rng.choice(e)] if len(e) else needs[j]
part = {}
for j in withn[bad[withn]]:   # coherent but wrong: per bad file a fixed exchange of facts of similar frequency, all older than the file
    f = int(mod[j]); a = first[f]
    if a < 50: continue
    if f not in part: o = np.argsort(-(tot[:a] + rng.random(a))); part[f] = (o, np.empty(a, int)); part[f][1][o] = np.arange(a); part[f] += ({},)
    o, rk, mp = part[f]; new = []
    for l in needs[j]:
        if l not in mp:
            r0 = rk[l] if l < a else np.searchsorted(-tot[o], -tot[l]); mp[l] = o[int(np.clip(r0 + rng.choice([-1, 1]) * rng.integers(5, 60), 0, a - 1))]
        new.append(mp[l])
    coh[j] = np.unique(np.array(new))
u = rng.random(n); vis = {'q16': u < 1 / 16, 'q4': u < 1 / 4}
worlds = ['clean', 'noise', 'coh', 'q16', 'q4']; mem = dict(clean=needs, noise=noise, coh=coh, q16=needs, q4=needs)
def agree(v, lists, cnt, tc):
    v = v / v.sum(); L = np.concatenate(lists); w = np.concatenate([np.full(len(l), a / len(l)) for a, l in zip(v, lists)]); f, k = np.unique(L, return_inverse=True); p = np.bincount(k, w)
    one = 1 - (v ** 2).sum(); 
    if one < 1e-9: return 0.
    same = (p ** 2).sum() - sum(a * a / len(l) for a, l in zip(v, lists)); return float(np.log2((max(same, 0) / one + 1e-4) / ((p * cnt[f]).sum() / max(tc, 1) + 1e-4)))
cnt = np.zeros(n); last = np.zeros(n); norm = np.zeros(n); acc = np.zeros(n); inlist = np.zeros(n, bool); PL = {w: [] for w in worlds}; PC, PS, FU = [], [], []; SG = {w: [] for w in worlds}; A, B, RD, BS, ids, pp = [], {w: [] for w in worlds}, [], [], [], []; seenfile = {}
def place(prim, sec, l): g = prim > prim[l]; e = prim == prim[l]; return g.sum() + (e & (sec > sec[l])).sum() + ((e & (sec == sec[l])).sum() + 1) / 2
for i in range(n):
    sy = S[Sp[i]:Sp[i + 1]]; df = np.array([np.searchsorted(post[s], i) for s in sy]); idf = np.log((i + 1) / (df + 1)); norm[i] = np.sqrt((idf ** 2).sum()) + 1e-9
    if i in mine:
        kn = df > 0; ix = np.concatenate([post[s][:d] for s, d in zip(sy[kn], df[kn])]) if kn.any() else np.zeros(0, int); acc[:i] = np.bincount(ix, np.repeat(idf[kn] ** 2, df[kn]), minlength=i)[:i] if len(ix) else 0
        sim = acc[:i] / (norm[:i] * norm[i]); rec = 1 / (1 + i - last[:i]); tc = cnt.sum(); C = .5 * cnt[:i] / max(tc, 1) + .5 * rec / rec.sum(); nl = needs[i]; ids.append(i); pp.append(len(nl))
        PC += [((C > C[l]).sum() + ((C == C[l]).sum() + 1) / 2) for l in nl]; PS += [place(sim, C, l) for l in nl]
        # signals from the problem alone
        ki = idf[kn]; A.append([np.log2(len(sy)), 1 - kn.mean(), ki.max() if len(ki) else 0., np.log2(i + 1), np.log2(1 + seenfile.get(int(mod[i]), 0))])
        cand = np.where(has[:i] & (sim > 0))[0]; rare = sy[kn][np.argsort(-ki)] if kn.any() else []; look = np.zeros(0, int)
        for s in rare:
            c = post[s][:np.searchsorted(post[s], i)]; c = c[has[c]]
            if len(c): look = c[-10:]; break
        RD.append([len(look) + sum(len(needs[j]) for j in look), len(ix)]); ss = np.sort(sim)[::-1][:10] if i >= 10 else np.zeros(10); tops = np.argsort(-sim, kind='stable')[:10]
        for w in worlds:
            m = mem[w]; cd = cand[vis[w][cand]] if w in vis else cand; nb = cd[np.argsort(-sim[cd], kind='stable')[:NB]]; v = sim[nb]; ls = np.zeros(i)
            for j, a in zip(nb, v): ls[m[j]] += a / 1.
            lst = np.where(ls > 0)[0]
            PL[w] += [place(ls, C, l) for l in nl]
            lk = look[vis[w][look]] if w in vis else look; b = [len(lk), float(sim[lk].mean()) if len(lk) else 0., agree(np.maximum(sim[lk], 1e-6), [m[j] for j in lk], cnt, tc) if len(lk) > 1 else 0.]
            top = lst[np.argsort(-ls[lst], kind='stable')[:10]]
            c = [v[0] if len(v) else 0., v[9] if len(v) > 9 else 0., np.log2(1 / ((v / v.sum()) ** 2).sum()) if len(v) else 0., agree(v, [m[j] for j in nb], cnt, tc) if len(v) > 1 else 0., float(ls[top[0]] / v.sum()) if len(top) else 0., ss[0], ss[9], len(np.intersect1d(top, tops)) / 10, float(sim[top].mean()) if len(top) else 0.]
            B[w].append(b + c)
            if w == 'noise': BS.append(float((v * bad[nb]).sum() / v.sum()) if len(v) else 0.)
            if w == 'clean' and len(ids) % RRF == 0:
                rk = []; 
                for pr in (C, sim, ls): o = np.lexsort((-C, -pr)); r = np.empty(i); r[o] = np.arange(1, i + 1); rk.append(r)
                f = sum(1 / (60 + r) for r in rk); FU.append([len(ids) - 1, max((f > f[l]).sum() + ((f == f[l]).sum() + 1) / 2 for l in nl)])
    last[i] = i; d = needs[i]; cnt[d] += 1; last[d] = i; seenfile[int(mod[i])] = seenfile.get(int(mod[i]), 0) + 1
np.savez_compressed(f'{out}_{wk}.npz', ids=ids, pp=pp, C=PC, S=PS, A=A, RD=RD, BS=BS, FU=np.array(FU, float).reshape(-1, 2), **{f'L_{w}': PL[w] for w in worlds}, **{f'B_{w}': B[w] for w in worlds}, badfile=bad[np.array(ids)])
print(wk, len(ids), 'problems done')

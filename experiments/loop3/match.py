"""Gate C, see GATE_C.md. match.py TREES OUT WORKER WORKERS FAMILY ; writes places of needed facts in M, M-same, M-wrong, M-other (neighbours from other fields only)."""
import sys, numpy as np, collections as C
R = np.load('results/X18/record.npz'); D, Dp, fam, copy = R['D'], R['Dp'], R['fam'], R['copy']; n = len(fam); nd = np.diff(Dp); wk, nw, g = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); NB = 60
T = [l.rstrip('\n').split('\t')[1].split(' ') for l in open(sys.argv[1])]; assert len(T) == n; cid = {}; CS = []; sk = {}; SK = np.zeros(n, int); FE = []; ff = {}; TR = []
AR = {'P': 2, 'L': 1, 'T': 2}
def parse(t):   # list of (kind, symbol or -1, children) in prefix order; kind 'C' for every symbol
    out = []; 
    def rec(p):
        k = t[p]; me = len(out); out.append(None); a = int(k[1:]) + 1 if k[0] == 'A' else 1 if k[0] == 'J' else AR.get(k, 0); p += 1; ch = []
        for _ in range(a): ch.append(len(out)); p = rec(p)
        out[me] = ('C' if k[0] == 'C' else k[0] if k[0] == 'V' else k, cid.setdefault(k, len(cid)) if k[0] == 'C' else -1, ch); return p
    rec(0); return out
sys.setrecursionlimit(100000)
for i, t in enumerate(T):
    t = parse(t) if t[0] else []; TR.append(t); CS.append(np.array([s for k, s, c in t if s >= 0], np.int32)); vn = ' '.join(x if x[0] != 'C' else 'C' for x in T[i]); SK[i] = sk.setdefault(vn, len(sk)); f = C.Counter()
    for k, s, ch in t:
        if ch: a = (k,) + tuple(t[c][0] for c in ch); f[a] += 1; f[a + tuple(tuple(t[d][0] for d in t[c][2]) for c in ch)] += 1
    FE.append([ff.setdefault(a, len(ff)) for a in f])
post = [[] for _ in ff]
for i, f in enumerate(FE):
    for a in f: post[a].append(i)
post = [np.array(p, np.int32) for p in post]; grp = {}
for i in range(n): grp.setdefault(SK[i], []).append(i)
grp = {k: (np.array(v), np.stack([CS[i] for i in v]) if len(CS[v[0]]) else None) for k, v in grp.items()}
def align(a, b):   # a new, b old: votes old symbol -> new symbol; share of nodes walked together
    v = C.Counter(); same = 0; st = [(0, 0)]
    while st:
        x, y = st.pop(); (kx, sx, cx), (ky, sy, cy) = a[x], b[y]
        if kx != ky: continue
        same += 1
        if sx >= 0: v[sy, sx] += 1
        st += zip(cx, cy)
    m = {}
    for (o, w), c in v.most_common(): m.setdefault(o, w)
    return m, same / max(len(a), len(b))
q = np.where((nd >= 2) & ~copy & (fam == g))[0][wk::nw]; has = nd > 0; norm = np.zeros(n)
rng = np.random.default_rng(wk); cnt = np.zeros(n); last = np.zeros(n); out = {k: [] for k in ('M', 'same', 'wrong', 'other')}; ids, ex, na, exo = [], [], [], []; mine = set(q.tolist())
def place(p, s, l): a = p > p[l]; e = p == p[l]; return a.sum() + (e & (s > s[l])).sum() + ((e & (s == s[l])).sum() + 1) / 2
def propose(ls, j, m, w, i):
    for f in D[Dp[j]:Dp[j + 1]]:
        v, X = grp[SK[f]]; k = np.searchsorted(v, i)
        if X is None or k == 0: continue
        tgt = np.array([m.get(c, c) for c in CS[f]]); s = (X[:k] == tgt).mean(1); b = s.max(); h = v[:k][s == b]; ls[h] += w * b ** 4 / len(h)
for i in range(n):
    f = FE[i]; df = np.array([np.searchsorted(post[a], i) for a in f]); idf = np.log((i + 1) / (df + 1)); norm[i] = np.sqrt((idf ** 2).sum()) + 1e-9
    if i in mine:
        acc = np.zeros(i); 
        for a, d, w in zip(f, df, idf): acc[post[a][:d]] += w * w
        sim = np.where(has[:i], acc / (norm[:i] * norm[i]), 0); tc = cnt.sum(); rec = 1 / (1 + i - last[:i]); Cc = .5 * cnt[:i] / max(tc, 1) + .5 * rec / rec.sum(); L = {k: np.zeros(i) for k in out}
        for kind, pool in (('all', sim), ('other', np.where(fam[:i] != g, sim, 0))):
            for j in np.argsort(-pool, kind='stable')[:NB]:
                if pool[j] <= 0: break
                m, al = align(TR[i], TR[j]); w = pool[j] * al
                if kind == 'other': propose(L['other'], j, m, w, i); continue
                propose(L['M'], j, m, w, i); L['same'][D[Dp[j]:Dp[j + 1]]] += w; ks = list(m); propose(L['wrong'], j, dict(zip(ks, rng.permutation([m[k] for k in ks]).tolist())) if ks else m, w, i)
        for k in out: out[k] += [place(L[k], Cc, l) for l in D[Dp[i]:Dp[i + 1]]]
        ids.append(i); v, _ = grp[SK[i]]; ex.append(np.searchsorted(v, i) > 0); na.append((L['M'] > 0).sum()); exo.append(bool((has[v[:np.searchsorted(v, i)]] & (fam[v[:np.searchsorted(v, i)]] != g)).any()))
    d = D[Dp[i]:Dp[i + 1]]; cnt[d] += 1; last[d] = i
np.savez_compressed(f'{sys.argv[2]}_{g}_{wk}.npz', ids=np.array(ids), exact=np.array(ex), proposed=np.array(na), exo=np.array(exo), **{k: np.array(v) for k, v in out.items()}); print(g, wk, len(ids), 'problems')

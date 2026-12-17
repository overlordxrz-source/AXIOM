"""Pilot 3 (practice seed 6690, body 5500): discrete trial routing with true symbols. python results/X6/proper/pilot3.py"""
import itertools, json, numpy as np, torch
from pilot import Routed, body
from experiments import x2_groups as G, x2_run as X, x4a_run as A, x6_switch as W
N = 48; I = np.arange(N); torch.set_num_threads(1); s = 6690; q, m, R, err = body(5500)
gx, gy = torch.tensor(I).repeat_interleave(N), torch.tensor(I).repeat(N); SUBS = list(itertools.product((0, 1), repeat=3))   # undo on (x, y, answer)
CH = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]])                                                              # a symbol's choice: none, x, y, answer
def direct(a, b): i = np.arange(len(a)*len(b)); u, v = i//len(b), i % len(b); return a[u[:, None], u[None]]*len(b)+b[v[:, None], v[None]]
def relabel(raw): p = np.random.default_rng(s).permutation(N); U = np.empty((N, N), int); U[np.ix_(p, p)] = p[raw]; return U, p
pos = 2*(I % 24)+I//24; rs = np.isin(I, np.random.default_rng(1).permutation(N)[:24])
TAB = dict(add=((I[:, None]+I) % N, I), sub=((I[:, None]-I) % N, I), D24=(X.dihedral(24), pos), switch=(np.where(rs[:, None], I[:, None]-I, I[:, None]+I) % N, I), Dic12=(W.apply(W.state(I, *W.TRUE['Dic12'])), I), Z4xZ12=(direct(G.cyclic(4), G.cyclic(12)), None))
f, val, te, un = A.parts(s); L = W.lib(); out = open('results/X6/proper/pilot3.jsonl', 'x')
for name, (raw, P0) in TAB.items():
    T, p = relabel(raw)
    if P0 is None:
        g = np.arange(N*N); x, y, z = (v.astype(np.int32).copy() for v in (g[f]//N, g[f] % N, T.reshape(-1)[f])); o = np.zeros(152, np.int32); info = np.zeros(3)
        L.search(len(x), x.ctypes.data, y.ctypes.data, z.ctypes.data, s, W.STARTS, W.KICKS, o.ctypes.data, info.ctypes.data); U = o[:48]/N
    else: U = np.empty(N); U[p] = P0/N
    E0 = q.table(torch.tensor(U, dtype=torch.float32)).detach()
    with torch.no_grad(): Y = np.stack([Routed(m, R, told=torch.tensor(sub, dtype=torch.float32).expand(N, 3))(gx, gy, E0).argmax(1).numpy() for sub in SUBS])   # answers under each set of places
    ok = Y == T.ravel(); code = lambda r, c: (CH[r] ^ CH[c]) @ np.array([4, 2, 1])            # index into SUBS
    best = None
    for order in range(10):
        rng = np.random.default_rng(order); rc, cc = np.zeros(N, int), np.zeros(N, int); hits = lambda: ok[code(rc[f//N], cc[f % N]), f].sum()
        for sweep in range(20):
            moved = False
            for role, w in [(r, w) for r in (0, 1) for w in rng.permutation(N)]:
                ch = rc if role == 0 else cc; old = ch[w]; sc = []
                for k in range(4): ch[w] = k; sc.append(hits())
                ch[w] = int(np.argmax(sc)) if max(sc) > sc[old] else old; moved |= ch[w] != old
            if not moved: break
        h = hits()
        if best is None or h > best[0]: best = (h, rc.copy(), cc.copy())
    h, rc, cc = best; rate = lambda idx: float(ok[code(rc[idx//N], cc[idx % N]), idx].mean())
    r = dict(table=name, fit=h/len(f), val=rate(val), unseen=rate(te), row_choices=np.bincount(rc, minlength=4).tolist(), col_choices=np.bincount(cc, minlength=4).tolist(), plain_adder=float(ok[0].mean()))
    print(json.dumps(r), file=out, flush=True); print(r, flush=True)

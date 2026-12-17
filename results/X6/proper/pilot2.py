"""Pilot 2 (practice seed 6690, body 5500). python results/X6/proper/pilot2.py OUT.jsonl control|router"""
import json, sys, time, ctypes, numpy as np, torch
from torch.nn import functional as F
sys.path.insert(0, 'results/X6/proper')
from pilot import Routed, fit, body
from experiments import x2_groups as G, x2_run as X, x4a_run as A, x4b_run as B, x5_pilot as P, x6_switch as W
N = 48; I = np.arange(N); torch.set_num_threads(1); s = 6690


def direct(A, B):
    a, b = len(A), len(B); i = np.arange(a*b); p, q = i//b, i % b; return A[p[:, None], p[None]]*b+B[q[:, None], q[None]]


def relabel(raw):
    p = np.random.default_rng(s).permutation(N); U = np.empty((N, N), int); U[np.ix_(p, p)] = p[raw]; return U, p


if __name__ == '__main__':
    out = open(sys.argv[1], 'x'); t0 = time.time(); say = lambda **r: print(json.dumps(dict(r, t=round(time.time()-t0))), file=out, flush=True)
    q, m, R, err = body(5500); gx, gy = torch.tensor(I).repeat_interleave(N), torch.tensor(I).repeat(N)
    if sys.argv[2] == 'control':
        T, _ = relabel((I[:, None]-I) % N)
        for j in range(6):
            a, E = B.align(P.Composed(m, R, (1,)), T, s, j, 2000); say(arm='X5 align + Composed, undo on y', start=j, **{k: a[k] for k in ('val', 'fit', 'held', 'step', 'ran')})
            r, E = fit(Routed(m, R, fixed=torch.tensor([0., 1., 0.])), T, s, j, 2000); say(arm='new Routed(fixed) + fit', start=j, **r)
    else:
        L = W.lib()
        def finder_positions(T):
            f, val, te, un = A.parts(s); g = np.arange(N*N); x, y, z = (v.astype(np.int32).copy() for v in (g[f]//N, g[f] % N, T.reshape(-1)[f])); o = np.zeros(152, np.int32); info = np.zeros(3)
            L.search(len(x), x.ctypes.data, y.ctypes.data, z.ctypes.data, s, W.STARTS, W.KICKS, o.ctypes.data, info.ctypes.data); return o[:48], info[0]/len(x)
        pos = 2*(I % 24)+I//24; rows_true = {}
        Td, p = relabel(X.dihedral(24)); U = np.empty(N, int); U[p] = pos; rows_true['D24'] = (Td, U, (pos % 2)[np.argsort(p)])
        rs = np.isin(I, np.random.default_rng(1).permutation(N)[:24]).astype(int); raw = np.where(rs[:, None] == 1, I[:, None]-I, I[:, None]+I) % N; Ts, p = relabel(raw); U = np.empty(N, int); U[p] = I; rows_true['switch'] = (Ts, U, rs[np.argsort(p)])
        Tz, _ = relabel(direct(G.cyclic(4), G.cyclic(12))); fz, ex = finder_positions(Tz); say(arm='finder on Z4xZ12', explained=ex, injective=bool(len(set(fz.tolist())) == N)); rows_true['Z4xZ12'] = (Tz, fz, None)
        for name, (T, U, truth) in rows_true.items():
            E0 = q.table(torch.tensor(U/N, dtype=torch.float32)).detach()
            for j in range(3):
                M = Routed(m, R); torch.manual_seed(j); M.W.data = torch.randn(256, 3)*.01; f_, val, te, un = A.parts(s); x, y, z = torch.tensor(f_//N), torch.tensor(f_ % N), torch.tensor(T.reshape(-1)[f_])
                opt = torch.optim.Adam([M.W, M.b], lr=1e-2); best = None
                for k in range(1, 1501):
                    loss = F.cross_entropy(M(x, y, E0), z); opt.zero_grad(); loss.backward(); opt.step()
                    if k % 100 == 0:
                        v = X.acc(M, T, val, E0)
                        if best is None or v > best['val']: best = dict(val=v, fit=X.acc(M, T, f_, E0), held=X.acc(M, T, te, E0), step=k); keep = (M.W.detach().clone(), M.b.detach().clone())
                M.W.data, M.b.data = keep
                with torch.no_grad(): g = M.gate(gx, gy, E0).reshape(N, N, 3).mean(1).numpy()
                agree = None if truth is None else float(max(((g[:, 1] > .5) == truth).mean(), ((g[:, 1] > .5) != truth).mean()))
                say(arm=f'router only, symbols fixed, {name}', start=j, **best, gate_mean=g.mean(0).round(3).tolist(), rows_agree=agree)

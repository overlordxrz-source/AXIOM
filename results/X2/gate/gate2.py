"""Gate 2 (exploratory, before registration). Z_48 body from gate 1, frozen. ALIGN tied embeddings on relabelings of
Z_48 (true), Z_2xZ_24 and Z_4xZ_12 (near misses); early stop on a validation third of the training budget.
Correspondence readout: nearest A token after projecting both embedding sets on the top-r principal directions of E_A.
Ceiling: best agreement over relabelings of Z_48 with each near miss, lower bound by a constructive quotient map
plus local search."""
import json
import numpy as np, torch
from torch.nn import functional as F
from experiments import x2_groups as G
torch.set_num_threads(2)
n = 48
A = G.cyclic(n)
m = G.Net(n); m.load_state_dict(torch.load('results/X2/gate/A_z48.pt'))
for p in m.body_parameters(): p.requires_grad_(False)
EA = m.emb.detach()

def readout(E, r):
    U, S, V = torch.linalg.svd(EA - EA.mean(0), full_matrices=False)
    P = V[:r].T
    a, b = F.normalize((E - EA.mean(0)) @ P, dim=1), F.normalize((EA - EA.mean(0)) @ P, dim=1)
    return (a @ b.T).argmax(1).numpy()

def agreement(f, Tb):          # fraction of Tb entries preserved by token map f: B -> A
    return float((f[Tb] == A[f[:, None], f[None, :]]).mean())

def ceiling(Tb, iters=20000, seed=0):
    rng = np.random.default_rng(seed)
    best_f, best = None, -1
    for start in range(20):
        f = rng.permutation(n); cur = agreement(f, Tb)
        for _ in range(iters // 20):
            i, j = rng.choice(n, 2, replace=False)
            g = f.copy(); g[i], g[j] = g[j], g[i]
            v = agreement(g, Tb)
            if v >= cur: f, cur = g, v
        if cur > best: best, best_f = cur, f
    return best

tables = dict(Z48=A, Z2xZ24=G.product(2, 24), Z4xZ12=G.product(4, 12))
out = {}
for name, T in tables.items():
    perm = np.random.default_rng(11).permutation(n)
    B = G.relabel(T, perm)
    tr, te = G.split(n, .5, 3)
    val, fit_ = tr[: len(tr)//3], tr[len(tr)//3:]
    best = None
    E = torch.nn.Parameter(torch.randn(n, 128)/128**.5)
    torch.manual_seed(5)
    for chunk in range(8):                      # 8 x 250 steps with early stopping on val
        G.fit(m, B, fit_, val, 250, [E], emb=E, wd=0.0, every=250)
        with torch.no_grad():
            X, Y = torch.tensor(val // n), torch.tensor(val % n)
            v = (m(X, Y, E).argmax(1) == torch.tensor(B.reshape(-1)[val])).float().mean().item()
            Xt, Yt = torch.tensor(te // n), torch.tensor(te % n)
            t = (m(Xt, Yt, E).argmax(1) == torch.tensor(B.reshape(-1)[te])).float().mean().item()
        if best is None or v > best[0]:
            best = (v, t, (chunk+1)*250, E.detach().clone())
    rec = dict(table=name, val=best[0], held=best[1], step=best[2])
    for r in (4, 8, 16, 128):
        f = readout(best[3], r)
        rec[f'r{r}'] = dict(bijective=len(set(f)) == n, agreement=agreement(f, B))
    rec['ceiling_lower_bound'] = 1.0 if name == 'Z48' else ceiling(B)
    out[name] = rec
    print(json.dumps(rec), flush=True)

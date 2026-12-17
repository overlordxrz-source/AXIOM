"""Gate 3 (exploratory, before registration): which tables can a frozen Z_48 body fit through new tied embeddings?
Tables (all order 48, relabeled): Z_48, Z_2xZ_24 (abelian), D_24 dihedral (non-abelian group),
isotope x o y = s(p1(x)+p2(y)) of Z_48 (Latin square, not a group, not commutative), and a commutative
isotope s(p(x)+p(y)). Bodies: trained (gate 1) and random untrained. Early stop on a validation third."""
import json
import numpy as np, torch
from experiments import x2_groups as G
torch.set_num_threads(2)
n = 48
def dihedral(k):
    idx = np.arange(2*k); i, j = idx % k, idx // k
    sgn = np.where(j[:, None] == 0, 1, -1)
    return ((i[:, None] + sgn*i[None, :]) % k) + k*((j[:, None] + j[None, :]) % 2)
def isotope(T, rng, comm):
    p1 = rng.permutation(n); p2 = p1 if comm else rng.permutation(n); s = rng.permutation(n)
    return s[T[p1][:, p2]]
rng = np.random.default_rng(21)
Z = G.cyclic(n)
tables = dict(Z48=Z, Z2xZ24=G.product(2, 24), D24=dihedral(24), isotope=isotope(Z, rng, False),
              comm_isotope=isotope(Z, rng, True))
for name, T in tables.items():
    assert all(len(set(r)) == n for r in T) and all(len(set(c)) == n for c in T.T), name   # Latin square
trained = G.Net(n); trained.load_state_dict(torch.load('results/X2/gate/A_z48.pt'))
torch.manual_seed(99); rand = G.Net(n)
for net in (trained, rand):
    for p in net.body_parameters(): p.requires_grad_(False)
for name, T in tables.items():
    B = G.relabel(T, np.random.default_rng(11).permutation(n))
    tr, te = G.split(n, .5, 3)
    val, fit_ = tr[: len(tr)//3], tr[len(tr)//3:]
    for body, net in (('trained', trained), ('random', rand)):
        torch.manual_seed(5)
        E = torch.nn.Parameter(torch.randn(n, 128)/128**.5)
        best = None
        for chunk in range(8):
            G.fit(net, B, fit_, val, 250, [E], emb=E, wd=0.0, every=250)
            with torch.no_grad():
                acc = lambda idx: (net(torch.tensor(idx // n), torch.tensor(idx % n), E).argmax(1) == torch.tensor(B.reshape(-1)[idx])).float().mean().item()
                v, t, f = acc(val), acc(te), acc(fit_)
            if best is None or v > best[0]:
                best = (v, t, f, (chunk+1)*250)
        print(json.dumps(dict(table=name, body=body, val=best[0], held=best[1], fit=best[2], step=best[3])), flush=True)

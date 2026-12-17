"""Practice diagnostics (seed 6690, body 5500): why does the router fail even with true symbols? Accuracy on D24 for fixed gates."""
import numpy as np, torch
from pilot import Routed, body
from experiments import x2_run as X
N = 48; I = np.arange(N); torch.set_num_threads(1); s = 6690
q, m, R, err = body(5500); p = np.random.default_rng(s).permutation(N); T = np.empty((N, N), int); T[np.ix_(p, p)] = p[X.dihedral(24)]
pos = 2*(I % 24)+I//24; U = np.empty(N); U[p] = pos/N; E0 = q.table(torch.tensor(U, dtype=torch.float32)).detach(); truth = torch.zeros(N); truth[p] = torch.tensor(pos % 2, dtype=torch.float32)
gx, gy = torch.tensor(I).repeat_interleave(N), torch.tensor(I).repeat(N); acc = lambda M: float((M(gx, gy, E0).argmax(1).numpy() == T.ravel()).mean())
print('code norm', float(E0.norm(dim=1).mean()), 'per-dim std', float(E0.std(0).mean()))
with torch.no_grad():
    for c in (0., .12, .25, .5, .75, 1.):
        rows = torch.zeros(N, 3); rows[:, 1] = truth*1.+(1-truth)*0.; rows[:, 1] = truth*c    # undo on y at strength c, true rows only
        print(f'true rows, undo strength {c:.2f}: acc {acc(Routed(m, R, told=rows)):.3f}', end=' | ')
        g = torch.full((N, 3), c*0); g[:, 0] = c; g[:, 2] = 0; print(f'undo on x everywhere at {c:.2f}: {acc(Routed(m, R, told=g)):.3f}', end=' | ')
        g = torch.zeros(N, 3); g[:, 2] = c; print(f'undo on answer at {c:.2f}: {acc(Routed(m, R, told=g)):.3f}')
    M = Routed(m, R); print('router at its initial state (all gates .12):', acc(M))

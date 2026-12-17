"""Practice checks (body 5500, seed 6690). (1) Are the eight learned tables on wheel positions just exact +-x+-y arithmetic? (2) Does a probability mixture over the eight place-sets, trained by gradient with true symbols, find D24's routing?"""
import itertools, numpy as np, torch
from torch.nn import functional as F
from pilot import Routed, body
from experiments import x2_run as X, x4a_run as A, x5_pilot as P
N = 48; I = np.arange(N); torch.set_num_threads(1); s = 6690; q, m, R, err = body(5500); Rh, eh = P.relation(q, 'half', 'mlp', 5500)
gx, gy = torch.tensor(I).repeat_interleave(N), torch.tensor(I).repeat(N); SUBS = list(itertools.product((0, 1), repeat=3)); E = q.table(torch.tensor(I/N, dtype=torch.float32)).detach()
with torch.no_grad():
    for name, rel in (('undo', R), ('half', Rh)):
        for sub in SUBS:
            Y = Routed(m, rel, told=torch.tensor(sub, dtype=torch.float32).expand(N, 3))(gx, gy, E).argmax(1).numpy().reshape(N, N)
            sx, sy, sz = (-1 if v else 1 for v in sub); ex = (sz*(sx*I[:, None]+sy*I[None])) % N
            print(f'{name} at {sub}: agrees with exact {sz:+d}*({sx:+d}x{sy:+d}y): {(Y == ex).mean():.4f}', flush=True)
# (2) probability mixture, gate per entry from codes, true symbols, D24
p = np.random.default_rng(s).permutation(N); T = np.empty((N, N), int); T[np.ix_(p, p)] = p[X.dihedral(24)]; pos = 2*(I % 24)+I//24; U = np.empty(N); U[p] = pos/N; E0 = q.table(torch.tensor(U, dtype=torch.float32)).detach()
truth = np.zeros(N); truth[p] = pos % 2; f, val, te, un = A.parts(s)
with torch.no_grad(): LP = torch.stack([F.log_softmax(Routed(m, R, told=torch.tensor(sub, dtype=torch.float32).expand(N, 3))(gx, gy, E0), 1) for sub in SUBS], 1)   # 2304 x 8 x 48
Z = (E0-E0.mean(0))/E0.std(0); tgt = torch.tensor(T.ravel())
for j in range(3):
    torch.manual_seed(j); W = torch.nn.Parameter(torch.randn(256, 8)*.01); b = torch.nn.Parameter(torch.zeros(8)); opt = torch.optim.Adam([W, b], lr=1e-2); idx = torch.tensor(f)
    for k in range(1500):
        g = F.log_softmax(torch.cat([Z[gx[idx]], Z[gy[idx]]], 1)@W+b, 1); lp = torch.logsumexp(g[:, :, None]+LP[idx], 1); loss = F.nll_loss(lp, tgt[idx]); opt.zero_grad(); loss.backward(); opt.step()
    with torch.no_grad():
        g = F.log_softmax(torch.cat([Z[gx], Z[gy]], 1)@W+b, 1); pred = torch.logsumexp(g[:, :, None]+LP, 1).argmax(1).numpy(); top = g.argmax(1).numpy().reshape(N, N)
    ry = (np.array([SUBS[t][1] for t in top.ravel()]).reshape(N, N).mean(1) > .5); agree = max((ry == truth).mean(), (ry != truth).mean())
    print(f'mixture start {j}: val {(pred[val] == T.ravel()[val]).mean():.3f} unseen {(pred[te] == T.ravel()[te]).mean():.3f} rows follow truth {agree:.3f} top place-sets {np.bincount(top.ravel(), minlength=8).tolist()}', flush=True)

"""X7 gate G0 (practice seeds only). 3-D rotations seen through 16 sensor readings of the rotation MATRIX (no double cover).
python -m experiments.x7_g0 OUT SEED"""
import json, math, sys, time
import numpy as np, torch
from torch import nn
from torch.nn import functional as F
from experiments import x2_groups as G


def rotations(n, g):
    q = torch.randn(n, 4, generator=g); q = q/q.norm(dim=1, keepdim=True); return quat_to_matrix(q)


def quat_to_matrix(q):
    w, x, y, z = q.unbind(-1)
    return torch.stack([1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w), 2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w), 2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)], -1).reshape(*q.shape[:-1], 3, 3)


def axis_angle(axis, a):
    axis = axis/axis.norm(dim=-1, keepdim=True); h = a/2; return quat_to_matrix(torch.cat([torch.cos(h)[..., None], torch.sin(h)[..., None]*axis], -1))


class Sensors(nn.Module):
    """Fixed random smooth map from the 9 matrix entries to 16 readings. Never trained."""
    def __init__(self, seed):
        super().__init__(); g = torch.Generator().manual_seed(seed); self.A, self.b, self.C = 1.5*torch.randn(9, 64, generator=g)/3**.5, torch.randn(64, generator=g), torch.randn(64, 16, generator=g)/8
    def forward(self, R): return torch.tanh(R.reshape(-1, 9) @ self.A+self.b) @ self.C


class Source(nn.Module):
    def __init__(self, seed):
        super().__init__(); torch.manual_seed(seed); self.net, self.sense = G.Net(1), Sensors(seed+9000); self.enc = nn.Sequential(nn.Linear(16, 256), nn.ReLU(), nn.Linear(256, 128))
    def table(self, R): return self.enc(self.sense(R))
    def answer(self, E, x, y):
        h = torch.stack([E[x], E[y], self.net.eq.expand(len(x), -1)], 1)+self.net.pos; h = h+self.net.attn(h, h, h, need_weights=False)[0]; return (h+self.net.mlp(h))[:, 2]


@torch.no_grad()
def competence(m, seed, K=48, n=2000):
    """Fresh pairs; choose u·v among K candidates u·v·R(2πk/K about a random axis), k = 0 is right."""
    g = torch.Generator().manual_seed(seed+2); u, v = rotations(n, g), rotations(n, g); w = u@v; ax = torch.randn(n, 3, generator=g)
    C = w[:, None]@axis_angle(ax[:, None].expand(n, K, 3), 2*math.pi*torch.arange(K)/K*torch.ones(n, 1)); E = m.table(torch.cat([u, v])); h = m.answer(E, torch.arange(n), torch.arange(n, 2*n))
    s = (m.table(C.reshape(-1, 3, 3)).reshape(n, K, -1)@h[:, :, None])[..., 0]; p = s.argmax(1); d = torch.minimum(p, K-p)
    return round(float((p == 0).float().mean()), 3), round(float(d.float().mean()), 2)


def train(seed, steps=10000, batch=256, stop=.95):
    m = Source(seed); g = torch.Generator().manual_seed(seed+1); i = torch.arange(batch); ps = list(m.enc.parameters())+m.net.body_parameters(); opt = torch.optim.AdamW(ps, lr=1e-3, weight_decay=1., betas=(.9, .98)); curve = []
    for s in range(1, steps+1):
        u, v = rotations(batch, g), rotations(batch, g); E = m.table(torch.cat([u, v, u@v])); loss = F.cross_entropy(m.answer(E, i, i+batch)@E[2*batch:].T, i); opt.zero_grad(); loss.backward(); opt.step()
        if s % 500 == 0:
            c = competence(m, seed); curve.append([s, round(float(loss), 3), *c])
            if s >= 2000 and c[0] >= stop: break
    m.ran = s; return m, curve


def cube():
    """the 24 rotations of a cube, by closure of quarter turns about x and y; table T[i,j] = index of R_i R_j"""
    X = torch.tensor([[1., 0, 0], [0, 0, -1], [0, 1, 0]]); Y = torch.tensor([[0., 0, 1], [0, 1, 0], [-1, 0, 0]]); S = [torch.eye(3)]; key = lambda R: tuple(R.round().int().flatten().tolist())
    seen = {key(S[0])}; k = 0
    while k < len(S):
        for g_ in (X, Y):
            R = S[k]@g_
            if key(R) not in seen: seen.add(key(R)); S.append(R)
        k += 1
    idx = {key(R): i for i, R in enumerate(S)}; T = np.array([[idx[key(a@b)] for b in S] for a in S]); return torch.stack(S), T


@torch.no_grad()
def built(m, Rs, T):
    E = m.table(Rs); n = len(Rs); x, y = torch.arange(n).repeat_interleave(n), torch.arange(n).repeat(n); return float(((m.answer(E, x, y)@E.T).argmax(1).numpy() == T.ravel()).mean())


def align(m, T, s, j, cap=3000, frac=.4):
    """X5's align for an n x n table: free token codes, frozen body; 40% given, a third of it validation"""
    n = len(T); idx = np.random.default_rng(s).permutation(n*n); k = int(frac*n*n); val, fit, test = idx[:k//3], idx[k//3:k], idx[k:]
    torch.manual_seed(s+5+1000*j); E = nn.Parameter(torch.randn(n, 128)/128**.5); opt = torch.optim.AdamW([E], lr=1e-3, weight_decay=0., betas=(.9, .98)); X = lambda ix: (torch.tensor(ix//n), torch.tensor(ix % n), torch.tensor(T.reshape(-1)[ix]))
    acc = lambda ix: float(((m.answer(E, *X(ix)[:2])@E.T).argmax(1) == X(ix)[2]).float().mean()); best = dict(val=-1.)
    for t in range(1, cap+1):
        x, y, z = X(fit); loss = F.cross_entropy(m.answer(E, x, y)@E.T, z); opt.zero_grad(); loss.backward(); opt.step()
        if t % 250 == 0:
            with torch.no_grad(): v = acc(val)
            if v > best['val']:
                with torch.no_grad(): best = dict(val=v, fit=acc(fit), test=acc(test), step=t)
            if v >= .95: break
    return best


if __name__ == '__main__':
    torch.set_num_threads(1); out = open(sys.argv[1], 'x'); seed = int(sys.argv[2]); t0 = time.time(); say = lambda **r: print(json.dumps(dict(r, t=round(time.time()-t0))), file=out, flush=True)
    g = torch.Generator().manual_seed(0); q = torch.randn(1000, 4, generator=g); q = q/q.norm(dim=1, keepdim=True); se = Sensors(1)
    say(check='double cover: readings of q and -q identical', max_abs_diff=float((se(quat_to_matrix(q))-se(quat_to_matrix(-q))).abs().max()))
    Rs, T = cube(); assert len(Rs) == 24 and all(sorted(r) == list(range(24)) for r in T); say(check='cube group', order=24)
    U = Source(seed+50); say(arm='untrained body', built=built(U, Rs, T), competence=competence(U, seed))
    m, curve = train(seed); [p.requires_grad_(False) for p in m.parameters()]; say(arm='SO(3) body', ran=m.ran, curve=curve, competence=competence(m, seed), built=built(m, Rs, T))
    p = np.random.default_rng(seed).permutation(24); Tr = np.empty_like(T); Tr[np.ix_(p, p)] = p[T]
    for j in range(6): say(arm='align on relabelled O', start=j, **align(m, Tr, seed, j))

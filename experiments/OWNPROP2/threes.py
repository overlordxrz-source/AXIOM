"""A learner that looks at every group of three things: how often each of the 8 yes/no combinations occurred in the examples.
For each hole it weighs all pairs of other things. A short code z of the whole field (4 numbers) can steer the weighing:
Also given for each group: how often the pair, and each of the two alone, fails to settle the third in the examples.
Yes and no are swapped by lot for each thing of an arrangement.
none: z = 0 | plain: made from how often each single thing is yes | own: made by the net from all groups of three | told: the sort, given by us."""
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F
N = 20; Z = 4
I, K = np.triu_indices(N, 1); J = np.arange(N)
ij, kj, jj = [], [], []
for j in J:
    m = (I != j) & (K != j); ij.append(I[m]); kj.append(K[m]); jj.append(np.full(m.sum(), j))
ij, kj, jj = (torch.tensor(np.stack(a)) for a in (ij, kj, jj))  # N x 171


def tables(ex):
    """B,N,171,8: share of examples with (i,k,j) = (a,b,c)"""
    x = ex.float(); o = torch.stack([1 - x, x], 3); B, M, _, _ = o.shape; a = o.reshape(B, M, 2 * N); p = (a[:, :, :, None] * a[:, :, None]).reshape(B, M, -1)
    c = torch.bmm(p.transpose(1, 2), a).reshape(B, N, 2, N, 2, N, 2) / M
    t = c.permute(0, 1, 3, 5, 2, 4, 6)[:, ij, kj, jj]; miss = lambda u: u.amin(-1).flatten(3).sum(-1)
    return torch.cat([t.reshape(B, N, -1, 8), torch.stack([miss(t), miss(t.sum(3, keepdim=True)), miss(t.sum(4, keepdim=True))], 3)], 3)


class Net(nn.Module):
    def __init__(s, arm, h=48):
        super().__init__(); s.arm = arm; s.p = nn.Sequential(nn.Linear(11 + 4 + 3 + Z, h), nn.GELU(), nn.Linear(h, h), nn.GELU()); s.w = nn.Linear(h, 4); s.o = nn.Sequential(nn.Linear(5 * h + 1 + Z, h), nn.GELU(), nn.Linear(h, 1))
        s.c = nn.Sequential(nn.Linear({"own": 11, "plain": 3}.get(arm, 3), 32), nn.GELU(), nn.Linear(32, 32), nn.GELU()); s.d = nn.Sequential(nn.Linear(32, 32), nn.GELU(), nn.Linear(32, Z), nn.Tanh()); s.t = nn.Linear(3, Z)

    def code(s, ex, T, sort=None):
        if s.arm == "none": return torch.zeros(len(ex), Z)
        if s.arm == "told": return torch.tanh(s.t(F.one_hot(sort, 3).float()))
        if s.arm == "own": return s.d(s.c(T).mean((1, 2)))
        f = ex.float().mean(1); return s.d(s.c(torch.stack([f, f * f, (f - .5).abs()], 2)).mean(1))

    def forward(s, ex, st, sort=None, z=None):
        T = tables(ex); M = ex.shape[1]; z = s.code(ex, T, sort) if z is None else z
        a, b = st[:, ij], st[:, kj]; A = F.one_hot(a, 3).float(); A = A[..., :2] + A[..., 2:]; C = F.one_hot(b, 3).float(); C = C[..., :2] + C[..., 2:]
        fit = (T[..., :8].reshape(*T.shape[:3], 2, 2, 2) * (A[..., :, None] * C[..., None, :])[..., None]).sum((3, 4)); l = torch.log((fit[..., 1:] * M + .5) / (fit[..., :1] * M + .5))
        x = torch.cat([T, (a < 2)[..., None], (b < 2)[..., None], a[..., None] == 1, b[..., None] == 1, fit, l / 3, z[:, None, None].expand(-1, N, T.shape[2], -1)], 3)
        v = s.p(x); w = torch.softmax(s.w(v), 2); y = torch.cat([torch.einsum("bjph,bjpq->bjqh", v, w).flatten(2), v.mean(2), torch.logit(ex.float().mean(1).clamp(.03, .97))[..., None], z[:, None].expand(-1, N, -1)], 2)
        return s.o(y)[..., 0]


def draw(f, r, k): return f(r, k) ^ (r.random((1, N)) < .5)


def batch(fields, r, B, M):
    k = r.integers(len(fields), size=B); X = np.stack([draw(fields[i][0], r, M + 1) for i in k]); st = X[:, 0].copy(); st[r.random(st.shape) < r.random((B, 1))] = 2
    return (torch.tensor(a.astype(np.int64)) for a in (X[:, 1:], st, X[:, 0], np.array([fields[i][1] for i in k])))


def train(fields, arm, M, seed, steps, B=32):
    """fields: list of (field, number of its sort); the number is used by 'told' only"""
    torch.manual_seed(seed); r = np.random.default_rng(seed + 100); n = Net(arm); opt = torch.optim.AdamW(n.parameters(), 3e-3, weight_decay=1e-3); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 3e-3, total_steps=steps, pct_start=.1)
    for _ in range(steps):
        ex, st, y, so = batch(fields, r, B, M); h = st == 2; l = F.binary_cross_entropy_with_logits(n(ex, st, so)[h], y[h].float()); opt.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(n.parameters(), 1.); opt.step(); sch.step()
    return n.eval()


def ask(n, sort=None, z=None):
    def f(EX, st):
        with torch.no_grad(): return torch.sigmoid(n(torch.tensor(EX.astype(np.int64)), torch.tensor(st.astype(np.int64)), None if sort is None else torch.full((len(st),), sort), z)).numpy()
    return f


def ask_on(n, sort=None, z=None, sure=.97, rounds=4):
    """as ask, but things the net is sure of are taken as known and it looks again (same for every arm)"""
    f = ask(n, sort, z)

    def g(EX, st):
        st = st.copy(); hole = st == 2; P = np.zeros(st.shape)
        for _ in range(rounds):
            p = f(EX, st); P = np.where(st == 2, p, P); new = (st == 2) & (np.maximum(p, 1 - p) > sure)
            if not new.any(): break
            st[new] = p[new] > .5
        return np.where(hole, P, .5)
    return g

"""One net for all fields: sees M example states of an instance and a state with holes, says how likely each hole is a yes. Order of things and examples cannot matter."""
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F
M = 8


class Block(nn.Module):
    def __init__(s, d, h):
        super().__init__(); s.a, s.b = (nn.MultiheadAttention(d, h, batch_first=True) for _ in "ab"); s.n = nn.ModuleList(nn.LayerNorm(d) for _ in range(3)); s.f = nn.Sequential(nn.Linear(d, 2 * d), nn.GELU(), nn.Linear(2 * d, d))

    def forward(s, x):  # batch, rows, things, d
        B, R, K, d = x.shape; y = s.n[0](x).reshape(B * R, K, d); x = x + s.a(y, y, y, need_weights=False)[0].reshape(B, R, K, d)
        y = s.n[1](x).transpose(1, 2).reshape(B * K, R, d); x = x + s.b(y, y, y, need_weights=False)[0].reshape(B, K, R, d).transpose(1, 2); return x + s.f(s.n[2](x))


class Net(nn.Module):
    def __init__(s, d=48, h=4, L=4):
        super().__init__(); s.e = nn.Embedding(3, d); s.q = nn.Parameter(torch.randn(d) * .1); s.l = nn.ModuleList(Block(d, h) for _ in range(L)); s.o = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, 1))

    def forward(s, ex, st):  # ex: B,M,N in {0,1}; st: B,N in {0,1,2 = hole}
        x = s.e(torch.cat([st[:, None], ex], 1)); x = x + F.pad(s.q[None, None, None], (0, 0, 0, 0, 0, x.shape[1] - 1))
        for b in s.l: x = b(x)
        return s.o(x[:, 0])[..., 0]


def batch(fields, r, B):
    X = np.stack([fields[r.integers(len(fields))](r, M + 1) for _ in range(B)]); st = X[:, 0].copy(); st[r.random(st.shape) < r.random((B, 1))] = 2
    return (torch.tensor(a.astype(np.int64)) for a in (X[:, 1:], st, X[:, 0]))


def train(fields, seed, steps, B=48):
    torch.manual_seed(seed); r = np.random.default_rng(seed + 100); N = Net(); opt = torch.optim.AdamW(N.parameters(), 2e-3, weight_decay=1e-3); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 2e-3, total_steps=steps, pct_start=.1)
    for _ in range(steps):
        ex, st, y = batch(fields, r, B); h = st == 2; l = F.binary_cross_entropy_with_logits(N(ex, st)[h], y[h].float()); opt.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(N.parameters(), 1.); opt.step(); sch.step()
    return N.eval()

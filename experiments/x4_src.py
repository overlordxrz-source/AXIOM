"""X4 stage 0 sources: continuous domains seen only through 16 sensor readings. No token, table or modulus appears."""
import math
import torch
from torch import nn
from torch.nn import functional as F
from experiments import x2_groups as G
ROTOR, LINE, MID, LEVEL = 'rotor', 'line', 'mid', 'level'
TOP = {ROTOR: 1., LINE: 2., MID: 1., LEVEL: 1.}                  # states fill [0, TOP); operands always come from [0, 1)


class Sensors(nn.Module):
    """Fixed random smooth map from a hidden state to 16 readings. Never trained, different for every seed."""
    def __init__(self, law, seed):
        super().__init__(); g = torch.Generator().manual_seed(seed); self.law = law
        d = 2 if law == ROTOR else 1
        self.A, self.b, self.C = 1.5*torch.randn(d, 64, generator=g), torch.randn(64, generator=g), torch.randn(64, 16, generator=g)/8

    def forward(self, u):                           # a turn fraction, or a length/level
        z = torch.stack([torch.cos(2*math.pi*u), torch.sin(2*math.pi*u)], -1) if self.law == ROTOR else (4*u/TOP[self.law]-2)[..., None]
        return torch.tanh(z @ self.A+self.b) @ self.C

    def compose(self, u, v): return {ROTOR: lambda: (u+v) % 1, LINE: lambda: u+v, MID: lambda: (u+v)/2, LEVEL: lambda: torch.maximum(u, v)}[self.law]()


class Source(nn.Module):
    def __init__(self, law, seed):
        super().__init__(); torch.manual_seed(seed); self.net, self.sense = G.Net(1), Sensors(law, seed+9000)
        self.enc = nn.Sequential(nn.Linear(16, 256), nn.ReLU(), nn.Linear(256, 128))

    def table(self, u): return self.enc(self.sense(u))


def train(law, seed, steps, batch=256, wd=1.0, lr=1e-3, log=None, stop=None):
    m = Source(law, seed); g = torch.Generator().manual_seed(seed+1); i = torch.arange(batch)
    ps = list(m.enc.parameters())+m.net.body_parameters(); opt = torch.optim.AdamW(ps, lr=lr, weight_decay=wd, betas=(.9, .98))
    for s in range(1, steps+1):
        u, v = torch.rand(batch, generator=g), torch.rand(batch, generator=g); w = m.sense.compose(u, v)
        E = m.table(torch.cat([u, v, w]))           # operands and candidate answers share one encoder
        loss = F.cross_entropy(m.net(i, i+batch, E)[:, 2*batch:], i); opt.zero_grad(); loss.backward(); opt.step()   # choose among the batch's 256 true answers
        if log and s % log == 0: print(law, seed, s, round(float(loss), 3), competence(m, seed), flush=True)
        if stop and s >= 2000 and s % 500 == 0 and competence(m, seed)[0] >= stop: break
    m.ran = s
    return m


@torch.no_grad()
def competence(m, seed, K=48, n=4000):
    """Fresh states; pick the answer among K evenly spaced candidates with a random offset. Returns accuracy and mean miss in steps."""
    g = torch.Generator().manual_seed(seed+2); u, v = torch.rand(n, generator=g), torch.rand(n, generator=g); w = m.sense.compose(u, v)
    k = torch.randint(K, (n,), generator=g); c = w[:, None]+(torch.arange(K)-k[:, None])*TOP[m.sense.law]/K
    if m.sense.law == ROTOR: c = c % 1; ok = torch.ones_like(c, dtype=torch.bool)
    else: ok = (c >= 0) & (c < TOP[m.sense.law])
    E = m.table(torch.cat([u, v])); h = torch.stack([E[:n], E[n:], m.net.eq.expand(n, -1)], 1)+m.net.pos
    h = h+m.net.attn(h, h, h, need_weights=False)[0]; h = (h+m.net.mlp(h))[:, 2]
    s = (m.table(c.reshape(-1)).reshape(n, K, -1) @ h[:, :, None])[..., 0].masked_fill(~ok, -1e9); p = s.argmax(1)
    d = (p-k).abs(); d = torch.minimum(d, K-d) if m.sense.law == ROTOR else d
    return round(float((p == k).float().mean()), 3), round(float(d.float().mean()), 2)

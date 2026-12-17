"""X2 gates: does a group mechanism learned on Z_n transfer to an opaque relabeling by learning only token embeddings?

Model: one-layer transformer on [x, y, =] with TIED token embeddings (the same matrix embeds operands and scores
outputs), so a frozen body plus new embeddings can fit a relabeled table only through a token map f with
f(x*y) = f(x)+f(y), i.e. an isomorphism.
Tables: cyclic Z_n; products Z_a x Z_b (near-miss false analogs); relabelings by random permutations.
"""
import json
import math
import sys
import time

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


def cyclic(n):
    a = np.arange(n)
    return (a[:, None]+a[None, :]) % n


def product(a, b):
    n, idx = a*b, np.arange(a*b)
    x1, x2 = idx // b, idx % b
    return ((x1[:, None]+x1[None, :]) % a)*b+(x2[:, None]+x2[None, :]) % b


def relabel(T, perm):
    """perm[old] = new label. Returns the table on new labels."""
    n = len(T)
    inv = np.argsort(perm)
    return perm[T[inv][:, inv]]


class Net(nn.Module):
    def __init__(self, n, d=128, heads=4, ff=512):
        super().__init__()
        self.n, self.d = n, d
        self.emb = nn.Parameter(torch.randn(n, d)/math.sqrt(d))       # tied: input and output tokens
        self.eq = nn.Parameter(torch.randn(d)/math.sqrt(d))
        self.pos = nn.Parameter(torch.randn(3, d)/math.sqrt(d))
        self.attn = nn.MultiheadAttention(d, heads, batch_first=True)
        self.mlp = nn.Sequential(nn.Linear(d, ff), nn.ReLU(), nn.Linear(ff, d))

    def body_parameters(self):
        return [self.eq, self.pos]+list(self.attn.parameters())+list(self.mlp.parameters())

    def forward(self, x, y, emb=None):
        E = self.emb if emb is None else emb
        h = torch.stack([E[x], E[y], self.eq.expand(len(x), -1)], 1)+self.pos
        h = h+self.attn(h, h, h, need_weights=False)[0]
        h = h+self.mlp(h)
        return h[:, 2] @ E.T


def split(n, frac, seed):
    idx = np.random.default_rng(seed).permutation(n*n)
    k = int(frac*n*n)
    return idx[:k], idx[k:]


def fit(model, T, train, test, steps, params, lr=1e-3, wd=1.0, emb=None, every=500, log=None):
    n = len(T)
    X, Y = torch.tensor(train // n), torch.tensor(train % n)
    Z = torch.tensor(T.reshape(-1)[train])
    Xt, Yt = torch.tensor(test // n), torch.tensor(test % n)
    Zt = torch.tensor(T.reshape(-1)[test])
    opt = torch.optim.AdamW(params, lr=lr, weight_decay=wd, betas=(.9, .98))
    curve = []
    for s in range(1, steps+1):
        loss = F.cross_entropy(model(X, Y, emb), Z)
        opt.zero_grad()
        loss.backward()
        opt.step()
        if s % every == 0 or s == steps:
            with torch.no_grad():
                tr = (model(X, Y, emb).argmax(1) == Z).float().mean().item()
                te = (model(Xt, Yt, emb).argmax(1) == Zt).float().mean().item() if len(test) else float('nan')
            curve.append([s, round(float(loss), 5), tr, te])
            if log:
                print(json.dumps(dict(log, step=s, loss=float(loss), train=tr, test=te)), flush=True)
    return curve


def match(emb_new, emb_ref, Tnew, Tref):
    """Nearest reference token for each new token (cosine); fraction of the new table that the map preserves."""
    a = F.normalize(emb_new, dim=1)
    b = F.normalize(emb_ref, dim=1)
    f = (a @ b.T).argmax(1).numpy()
    bij = len(set(f)) == len(f)
    hom = float((f[Tnew] == Tref[f[:, None], f[None, :]]).mean())
    return dict(bijective=bij, homomorphism_fraction=hom)

"""H2-E1: a token-MLP whose first hidden layer is split into modules, plus topology rules.

Network: Embedding(V,16) over 48 positions -> 768 -> hidden1 (Hd units, grouped into M modules of Hd/M units)
-> hidden2 (Hd2) -> 10 x 5 logits. A module is a group of hidden1 units: its rows of W1 (inputs) and columns of W2
(outputs). All arms read the same full token sequence.

Topology arms (H2-R baselines B0..B3 and the transfer-utility rule B5):
  B0     dense, Hd = 256
  B0L    dense, Hd = 512, Hd2 = 256 (larger capacity reference)
  B0mv   dense, Hd = 256, trained on train + metaval (the "use the meta-validation data directly" control)
  B1     magnitude pruning of W1, W2 to 50% (gradual, steps 500..1500), Hd = 512 (non-zeros matched to B0)
  B2     random prune and regrow 10% of active W1, W2 weights every P steps at fixed 50% density, Hd = 512
  B3     SET: prune the 10% smallest-magnitude active weights, regrow at random (zero init), 50% density, Hd = 512
  B5     dense modules (M = 8 x 32 units, Hd = 256). Every P steps each module's transfer utility is scored on a
         meta-validation batch: U_m = CE(module m ablated) - CE(full). The lowest-utility module is pruned and
         regrown (fresh input weights, zero output weights) if U_m < tau; the top-2 modules are consolidated
         (their learning rate x 0.1 until the next scoring), so they are reused rather than overwritten.
"""
from __future__ import annotations

import torch
import torch.nn as nn
import torch.nn.functional as F

N_OUT, N_CLS, L, E = 10, 5, 48, 16


class TokenMLP(nn.Module):
    def __init__(self, nv, Hd=256, Hd2=128, M=8):
        super().__init__()
        self.emb = nn.Embedding(nv, E)
        self.W1, self.W2, self.W3 = nn.Linear(L * E, Hd), nn.Linear(Hd, Hd2), nn.Linear(Hd2, N_OUT * N_CLS)
        self.M, self.Hd = M, Hd
        self.register_buffer("m1", torch.ones_like(self.W1.weight))
        self.register_buffer("m2", torch.ones_like(self.W2.weight))
        self.register_buffer("mod_on", torch.ones(M))

    def unit_mask(self):
        return self.mod_on.repeat_interleave(self.Hd // self.M)

    def forward(self, ids, mod_off=None):
        x = self.emb(ids).flatten(1)
        h = F.gelu(F.linear(x, self.W1.weight * self.m1, self.W1.bias))
        um = self.unit_mask()
        if mod_off is not None:
            um = um.clone()
            for m in mod_off:
                um[m * (self.Hd // self.M):(m + 1) * (self.Hd // self.M)] = 0
        h = h * um
        h = F.gelu(F.linear(h, self.W2.weight * self.m2, self.W2.bias))
        return self.W3(h).view(-1, N_OUT, N_CLS)

    def nonzero(self):
        n = sum(p.numel() for p in self.parameters())
        n -= int((self.m1 == 0).sum()) + int((self.m2 == 0).sum())
        return n


ARMS = {"B0": dict(Hd=256), "B0L": dict(Hd=512, Hd2=256), "B0mv": dict(Hd=256), "B1": dict(Hd=512), "B2": dict(Hd=512),
        "B3": dict(Hd=512), "B5": dict(Hd=256)}


def build(arm, nv):
    return TokenMLP(nv, **ARMS[arm])


def init_sparse(model, density, g):
    for m in (model.m1, model.m2):
        m.copy_((torch.rand(m.shape, generator=g) < density).float())


@torch.no_grad()
def magnitude_prune(model, target):
    for W, m in ((model.W1.weight, model.m1), (model.W2.weight, model.m2)):
        keep = int(round((1 - target) * m.numel()))  # keep the `keep` largest-magnitude currently active weights
        if keep >= int(m.sum()):
            continue
        score = torch.where(m > 0, W.abs(), torch.full_like(W, -1.0)).flatten()
        idx = score.topk(keep).indices
        new = torch.zeros_like(m).view(-1)
        new[idx] = 1
        m.copy_(new.view_as(m))


@torch.no_grad()
def prune_regrow(model, frac, g, by_magnitude):
    for W, m in ((model.W1.weight, model.m1), (model.W2.weight, model.m2)):
        act = m.flatten().nonzero().squeeze(1)
        k = int(frac * len(act))
        if k == 0:
            continue
        if by_magnitude:
            drop = act[W.flatten()[act].abs().argsort()[:k]]
        else:
            drop = act[torch.randperm(len(act), generator=g)[:k]]
        inact = (m.flatten() == 0).nonzero().squeeze(1)
        grow = inact[torch.randperm(len(inact), generator=g)[:k]]
        mf, Wf = m.view(-1), W.view(-1)
        mf[drop] = 0
        mf[grow] = 1
        Wf[grow] = 0.0


@torch.no_grad()
def module_utility(model, ids, ans):
    def ce(off):
        lg = model(ids, mod_off=off)
        return float(F.cross_entropy(lg.reshape(-1, N_CLS), ans.reshape(-1), ignore_index=-100))
    base = ce(None)
    return [ce([m]) - base for m in range(model.M)]


@torch.no_grad()
def regrow_module(model, m, g):
    w = model.Hd // model.M
    sl = slice(m * w, (m + 1) * w)
    fan_in = model.W1.weight.shape[1]
    model.W1.weight[sl] = (torch.rand(w, fan_in, generator=g) * 2 - 1) / fan_in ** 0.5
    model.W1.bias[sl] = 0
    model.W2.weight[:, sl] = 0  # zero output weights: the regrown module starts as a no-op

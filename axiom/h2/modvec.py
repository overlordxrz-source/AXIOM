"""H2-E1 v2 substrate: H3-E1's best arm (V-TP: vector latent, iterated op-indexed MLP transition, no TP loss) with
module-structured, maskable feed-forward (FF) units in its transformer ENCODER.

Why the encoder: the primary outcome is T_enc (an unseen surface encoding), and encoding transfer is decided in the
encoder; the meta-validation reserve (e2 encodings of quarter-3 states) is also an encoding-transfer set, so the rule's
locus, its scoring data and the primary outcome are aligned.

Encoder layer (pre-norm, as torch's TransformerEncoderLayer with norm_first=True, relu, no dropout):
    x = x + MHA(LN1(x));  x = x + W2( unitmask * relu( (W1 * m1) LN2(x) ) ) with W2 weights * m2.
Each layer's FF hidden units (ff) form `n_mod` modules of ff / n_mod units. A module is its W1 rows and W2 columns.

Arms (topology acts only on encoder FF W1/W2; everything else dense and identical):
  B0    ff = 128 dense (= H3-E1 V-TP)          B0L  ff = 256 dense          B0mv  B0 trained on train + metaval
  B1    ff = 256, magnitude-pruned to 50%      B2   ff = 256 random prune/regrow at 50%      B3  ff = 256 SET at 50%
  B5    ff = 128, 8 modules per layer (16 in all), transfer-utility prune/regrow/consolidate
"""
from __future__ import annotations

import torch
import torch.nn as nn
import torch.nn.functional as F

from axiom.hrlr.models import MAXLEN, N_CLS, N_OUT


class ModLayer(nn.Module):
    def __init__(self, d, ff, n_mod, heads=4):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.att = nn.MultiheadAttention(d, heads, batch_first=True)
        self.W1, self.W2 = nn.Linear(d, ff), nn.Linear(ff, d)
        self.ff, self.n_mod = ff, n_mod
        self.register_buffer("m1", torch.ones_like(self.W1.weight))
        self.register_buffer("m2", torch.ones_like(self.W2.weight))
        self.register_buffer("mod_on", torch.ones(n_mod))
        self.off = ()  # modules ablated at evaluation time (indices within this layer)

    def unit_mask(self):
        um = self.mod_on.repeat_interleave(self.ff // self.n_mod)
        if self.off:
            um = um.clone()
            w = self.ff // self.n_mod
            for m in self.off:
                um[m * w:(m + 1) * w] = 0
        return um

    def forward(self, x, pad):
        h = self.ln1(x)
        x = x + self.att(h, h, h, key_padding_mask=pad, need_weights=False)[0]
        u = F.relu(F.linear(self.ln2(x), self.W1.weight * self.m1, self.W1.bias)) * self.unit_mask()
        return x + F.linear(u, self.W2.weight * self.m2, self.W2.bias)


class ModVec(nn.Module):
    kind = "iter"

    def __init__(self, nv, n_ops, d=64, D=128, hid=192, enc_layers=2, ff=128, n_mod=8):
        super().__init__()
        self.emb, self.pos = nn.Embedding(nv, d), nn.Embedding(MAXLEN, d)
        self.layers = nn.ModuleList([ModLayer(d, ff, n_mod) for _ in range(enc_layers)])
        self.proj = nn.Linear(d, D)
        self.op = nn.Embedding(n_ops, d)
        self.trans = nn.Sequential(nn.LayerNorm(D + d), nn.Linear(D + d, hid), nn.GELU(), nn.Linear(hid, D))
        self.dec = nn.Sequential(nn.LayerNorm(D), nn.Linear(D, hid), nn.GELU(), nn.Linear(hid, N_OUT * N_CLS))

    # --- the iterated-arm interface used by experiments/h3e1_hrlr.py (logits_of, exact, val_ce) ---
    def encode(self, ids, pad):
        x = self.emb(ids) + self.pos(torch.arange(ids.shape[1], device=ids.device))
        for lay in self.layers:
            x = lay(x, pad)
        m = (~pad).float()[..., None]
        return self.proj((x * m).sum(1) / m.sum(1))

    def step(self, z, op):
        return z + self.trans(torch.cat([z, self.op(op)], -1))

    def decode(self, z):
        return self.dec(z).view(-1, N_OUT, N_CLS)

    @staticmethod
    def flat(z):
        return z

    # --- topology interface ---
    def masked(self):
        """(weight, mask) pairs the sparse rules act on: encoder FF W1 and W2 of every layer."""
        return [(w, m) for lay in self.layers for (w, m) in ((lay.W1.weight, lay.m1), (lay.W2.weight, lay.m2))]

    def mod_list(self):
        """All (layer index, module index) pairs."""
        return [(i, k) for i, lay in enumerate(self.layers) for k in range(lay.n_mod)]

    def set_off(self, mods):
        for i, lay in enumerate(self.layers):
            lay.off = tuple(k for (j, k) in mods if j == i)

    def nonzero(self):
        n = sum(p.numel() for p in self.parameters())
        return n - sum(int((m == 0).sum()) for _, m in self.masked())


ARMS = {"B0": dict(ff=128), "B0L": dict(ff=256), "B0mv": dict(ff=128), "B1": dict(ff=256), "B2": dict(ff=256),
        "B3": dict(ff=256), "B5": dict(ff=128)}


def build(arm, nv, n_ops, size):
    return ModVec(nv, n_ops, **{**size, **ARMS[arm]})


@torch.no_grad()
def init_sparse(model, density, g):
    for _, m in model.masked():
        m.copy_((torch.rand(m.shape, generator=g) < density).float())


@torch.no_grad()
def magnitude_prune(model, target):
    for W, m in model.masked():
        keep = int(round((1 - target) * m.numel()))
        if keep >= int(m.sum()):
            continue
        score = torch.where(m > 0, W.abs(), torch.full_like(W, -1.0)).flatten()
        new = torch.zeros_like(m).view(-1)
        new[score.topk(keep).indices] = 1
        m.copy_(new.view_as(m))


@torch.no_grad()
def prune_regrow(model, frac, g, by_magnitude, opt=None):
    for W, m in model.masked():
        act = m.flatten().nonzero().squeeze(1)
        k = int(frac * len(act))
        if k == 0:
            continue
        drop = act[W.flatten()[act].abs().argsort()[:k]] if by_magnitude else act[torch.randperm(len(act), generator=g)[:k]]
        inact = (m.flatten() == 0).nonzero().squeeze(1)
        grow = inact[torch.randperm(len(inact), generator=g)[:k]]
        mf, Wf = m.view(-1), W.view(-1)
        mf[drop] = 0
        mf[grow] = 1
        Wf[grow] = 0.0
        if opt is not None:
            zero_moments_at(opt, W, grow)


@torch.no_grad()
def module_utility(model, ce_fn):
    """U_(l,k) = CE(module ablated) - CE(full), with ce_fn(model) evaluating CE on a fixed meta-validation batch."""
    model.set_off([])
    base = ce_fn(model)
    U = {}
    for mod in model.mod_list():
        model.set_off([mod])
        U[mod] = ce_fn(model) - base
    model.set_off([])
    return U


@torch.no_grad()
def regrow_module(model, mod, g):
    i, k = mod
    lay = model.layers[i]
    w = lay.ff // lay.n_mod
    sl = slice(k * w, (k + 1) * w)
    fan_in = lay.W1.weight.shape[1]
    lay.W1.weight[sl] = (torch.rand(w, fan_in, generator=g) * 2 - 1) / fan_in ** 0.5
    lay.W1.bias[sl] = 0
    lay.W2.weight[:, sl] = 0  # zero output weights: the regrown module starts as an exact no-op


def scale_module_grads(model, mods, factor):
    for i, k in mods:
        lay = model.layers[i]
        w = lay.ff // lay.n_mod
        sl = slice(k * w, (k + 1) * w)
        lay.W1.weight.grad[sl] *= factor
        lay.W1.bias.grad[sl] *= factor
        lay.W2.weight.grad[:, sl] *= factor


# --- fixes after DESIGN_REVIEW_H2E1 (findings 2, 3, 11) ---

def module_slices(model, mod):
    """(parameter, index) pairs that make up module mod = (layer, k): W1 rows, W1 bias entries, W2 columns."""
    i, k = mod
    lay = model.layers[i]
    w = lay.ff // lay.n_mod
    sl = slice(k * w, (k + 1) * w)
    return [(lay.W1.weight, (sl,)), (lay.W1.bias, (sl,)), (lay.W2.weight, (slice(None), sl))]


@torch.no_grad()
def snapshot(model, mods):
    return [(p, ix, p[ix].clone()) for mod in mods for (p, ix) in module_slices(model, mod)]


@torch.no_grad()
def blend_update(snaps, factor):
    """Consolidation (finding 2): scale the UPDATE of consolidated slices, weight decay included:
    W = W_old + factor * (W_new - W_old). (Scaling the gradient is a no-op under Adam.)"""
    for p, ix, old in snaps:
        p[ix] = old + factor * (p[ix] - old)


@torch.no_grad()
def reset_module_moments(opt, model, mod):
    """Finding 3: on regrowth, zero Adam's moments only for the regrown module's slices; keep step counters."""
    for p, ix in module_slices(model, mod):
        st = opt.state.get(p)
        if st:
            for key in ("exp_avg", "exp_avg_sq"):
                if key in st:
                    st[key][ix] = 0


@torch.no_grad()
def zero_moments_at(opt, W, flat_idx):
    """Finding 11: zero Adam moments at regrown weight positions (B2, B3)."""
    st = opt.state.get(W)
    if st:
        for key in ("exp_avg", "exp_avg_sq"):
            if key in st:
                st[key].view(-1)[flat_idx] = 0

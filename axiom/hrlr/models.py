"""H3-E1 models. Every arm reads the same surface token sequence ([domain] [state tokens] | [op tokens]).

Arms:
  H      HRLR prototype: transformer encoder -> K continuous slots (workspace); per-op relational transition
         (a transformer block over the slots plus an op token); readout from the workspace only;
         transformation-prediction (TP) loss: T(W(x), o1) ~ stopgrad W(o1(x)).
  H-TP   H without the TP loss.
  V      vector latent: same encoder, mean-pooled to one vector z; per-op MLP transition; MLP readout; TP loss.
  V-TP   V without the TP loss.
  T      plain transformer over the whole sequence, learned-query readout (no iteration, no latent bottleneck).
Iterated arms split the sequence at the '|' token, which every arm sees.
"""
from __future__ import annotations

import torch
import torch.nn as nn
import torch.nn.functional as F

N_OUT, N_CLS, MAXLEN = 10, 5, 48


def _layer(d, ff):
    return nn.TransformerEncoderLayer(d, 4, ff, dropout=0.0, batch_first=True, norm_first=True)


class Encoder(nn.Module):
    def __init__(self, nv, d, layers, ff):
        super().__init__()
        self.emb, self.pos = nn.Embedding(nv, d), nn.Embedding(MAXLEN, d)
        self.tf = nn.TransformerEncoder(_layer(d, ff), layers, enable_nested_tensor=False)

    def forward(self, ids, pad):  # ids (B,L), pad (B,L) True = padding
        x = self.emb(ids) + self.pos(torch.arange(ids.shape[1], device=ids.device))
        return self.tf(x, src_key_padding_mask=pad)


class QueryReadout(nn.Module):
    """Learned queries cross-attend to a memory; returns (B, nq, d)."""
    def __init__(self, nq, d, ff):
        super().__init__()
        self.q = nn.Parameter(torch.randn(nq, d) * 0.02)
        self.att = nn.MultiheadAttention(d, 4, batch_first=True)
        self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.mlp = nn.Sequential(nn.Linear(d, ff), nn.GELU(), nn.Linear(ff, d))

    def forward(self, mem, pad=None):
        q = self.q.expand(mem.shape[0], -1, -1)
        h = q + self.att(self.ln1(q), mem, mem, key_padding_mask=pad, need_weights=False)[0]
        return h + self.mlp(self.ln2(h))


class HRLR(nn.Module):
    kind = "iter"

    def __init__(self, nv, n_ops, d=64, K=10, enc_layers=2, ff=128):
        super().__init__()
        self.enc = Encoder(nv, d, enc_layers, ff)
        self.slots = QueryReadout(K, d, ff)
        self.op = nn.Embedding(n_ops, d)
        self.trans = _layer(d, ff)
        self.out = QueryReadout(N_OUT, d, ff)
        self.head = nn.Linear(d, N_CLS)

    def encode(self, ids, pad):
        return self.slots(self.enc(ids, pad), pad)  # (B,K,d)

    def step(self, W, op):  # op (B,)
        return self.trans(torch.cat([self.op(op)[:, None], W], 1))[:, 1:]

    def decode(self, W):
        return self.head(self.out(W))

    @staticmethod
    def flat(W):
        return W.flatten(1)


class Vector(nn.Module):
    kind = "iter"

    def __init__(self, nv, n_ops, d=64, D=128, hid=256, enc_layers=2, ff=128):
        super().__init__()
        self.enc = Encoder(nv, d, enc_layers, ff)
        self.proj = nn.Linear(d, D)
        self.op = nn.Embedding(n_ops, d)
        self.trans = nn.Sequential(nn.LayerNorm(D + d), nn.Linear(D + d, hid), nn.GELU(), nn.Linear(hid, D))
        self.dec = nn.Sequential(nn.LayerNorm(D), nn.Linear(D, hid), nn.GELU(), nn.Linear(hid, N_OUT * N_CLS))

    def encode(self, ids, pad):
        h = self.enc(ids, pad)
        m = (~pad).float()[..., None]
        return self.proj((h * m).sum(1) / m.sum(1))

    def step(self, z, op):
        return z + self.trans(torch.cat([z, self.op(op)], -1))

    def decode(self, z):
        return self.dec(z).view(-1, N_OUT, N_CLS)

    @staticmethod
    def flat(z):
        return z


class Plain(nn.Module):
    kind = "seq"

    def __init__(self, nv, n_ops, d=64, layers=4, ff=128):
        super().__init__()
        self.enc = Encoder(nv, d, layers, ff)
        self.out = QueryReadout(N_OUT, d, ff)
        self.head = nn.Linear(d, N_CLS)

    def forward_seq(self, ids, pad):
        h = self.enc(ids, pad)
        return self.head(self.out(h, pad)), h

    def latent(self, ids, pad):  # mean of final states (used for the retrieval score with an empty op list)
        h = self.enc(ids, pad)
        m = (~pad).float()[..., None]
        return (h * m).sum(1) / m.sum(1)


ARMS = {"H": (HRLR, True), "H-TP": (HRLR, False), "V": (Vector, True), "V-TP": (Vector, False), "T": (Plain, False)}


def build(arm, nv, n_ops, size):
    cls, _ = ARMS[arm]
    return cls(nv, n_ops, **size.get(cls.__name__, {}))


def n_params(m):
    return sum(p.numel() for p in m.parameters())


def run_iter(model, st_ids, st_pad, ops, op_len):
    """Encode the state, apply the op transitions in order (sequences shorter than the step keep their latent)."""
    W = model.encode(st_ids, st_pad)
    for t in range(ops.shape[1]):
        act = t < op_len
        if not act.any():
            break
        Wn = model.step(W, ops[:, t].clamp(min=0))
        shape = (-1,) + (1,) * (W.dim() - 1)
        W = torch.where(act.view(shape), Wn, W)
    return W


def tp_loss(model, st_ids, st_pad, ops, op_len, tgt_ids, tgt_pad, tp_ok=None):
    """Scale-invariant latent prediction loss on items with at least one op. Amendment A2: only items whose TP target
    is in the SAME encoding as the input (tp_ok) count, so TP arms get no cross-encoding target the others lack.
    Normalisation: divided by the mean (over dimensions) of the target's per-dimension batch variance."""
    sel = op_len > 0
    if tp_ok is not None:
        sel = sel & tp_ok
    if not sel.any():
        return torch.zeros((), device=st_ids.device)
    W = model.encode(st_ids[sel], st_pad[sel])
    pred = model.step(W, ops[sel, 0])
    with torch.no_grad():
        tgt = model.encode(tgt_ids[sel], tgt_pad[sel])
    p, t = model.flat(pred), model.flat(tgt)
    return F.mse_loss(p, t) / (t.var(0).mean() + 1e-6)

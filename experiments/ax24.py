"""AX24: one-round Feistel recodings with common wiring. Cells differ only in the mixing function h."""
from itertools import combinations
import json
from pathlib import Path
import signal
import subprocess
import sys
import time

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F
from axiom.hrlr import models as M
from experiments.ax23 import macs
from experiments.h3e2_fit import check, digest, h as H3, sha

V, E, K, D, BATCH, EVERY = 6, 15, 16, 32, 64, 250
EDGES = list(combinations(range(V), 2))
OPS = [[(i+1) % V for i in range(V)], [1, 0]+list(range(2, V))]
PERM = np.array([[EDGES.index(tuple(sorted((g[i], g[j])))) for i, j in EDGES] for g in OPS])   # edge e goes to PERM[op,e]
SEEDS = (2401, 2402, 2403, 2404, 2405)
maj = lambda a, b, c: (a & b) | (a & c) | (b & c)
CELLS = dict(
    I=lambda b, c, d, e: 0*b,                 # output bit depends on 1 presented bit
    A=lambda b, c, d, e: b & c,               # 3 bits, leap 1
    C=lambda b, c, d, e: b & maj(c, d, e),    # 5 bits, leap 1
    D=lambda b, c, d, e: b & (c ^ d ^ e),     # 5 bits, first clue at order 1, leap 3
    G=lambda b, c, d, e: b ^ c ^ (d & e),     # 5 bits, first clue at order 3, leap 3
    E=lambda b, c, d, e: b ^ c,               # 3 bits, pure parity, leap 3
    F=lambda b, c, d, e: b ^ c ^ d ^ e)       # 5 bits, pure parity, leap 5


def wiring(seed):
    rng = np.random.default_rng(seed+500)
    p = rng.permutation(E)
    L, R = np.sort(p[:7]), np.sort(p[7:])
    return L, R, np.stack([rng.permutation(L)[:4] for _ in R])


def encode(x, cell, wire):
    """Involution: physical <-> presented. R bits are XORed with h of four L bits; L bits are unchanged."""
    if cell == 'X':                            # negative control: fixed random bijection of the whole cube
        table = np.random.default_rng(99).permutation(2**E)
        return bits(table[x @ (2**np.arange(E))])
    _, R, src = wire
    y = x.copy()
    for j, s in zip(R, src):
        y[:, j] ^= CELLS[cell](*(x[:, k] for k in s))
    return y


def bits(i):
    return ((np.asarray(i)[:, None] >> np.arange(E)) & 1).astype(np.int8)


# ---------- exact structure of one mixed output bit ----------
def spectrum(cell):
    """Walsh coefficients of a^h(b,c,d,e) over 5 uniform bits: {subset: value}."""
    t = bits(np.arange(32))[:, :5]
    s = 1-2.*(t[:, 0] ^ CELLS[cell](*t[:, 1:].T))
    out = {}
    for m in range(32):
        S = tuple(i for i in range(5) if m >> i & 1)
        c = float((s*(1-2.*(t[:, list(S)].sum(1) % 2))).mean())
        if abs(c) > 1e-12:
            out[S] = c
    return out


def structure(cell):
    sp = spectrum(cell)
    need, seen, leap = set(map(frozenset, sp)), frozenset(), 0
    used = frozenset().union(*need)
    while seen != used:                        # leap: smallest largest set of new variables, greedy closure
        s = min((x-seen for x in need if x-seen), key=len)
        leap, seen = max(leap, len(s)), seen | s
    t = bits(np.arange(32))[:, :5]
    y = t[:, 0] ^ CELLS[cell](*t[:, 1:].T)
    def reads(rows, free):                     # exact worst-case decision-tree depth
        if len(set(y[rows])) == 1:
            return 0
        return 1+min(max(reads([r for r in rows if t[r, i] == v], free-{i}) for v in (0, 1)) for i in free)
    ceil = 0.
    for drop in used:                          # best accuracy of any predictor that ignores one needed bit
        keep, acc = sorted(used-{drop}), {}
        for r in range(32):
            acc.setdefault(tuple(t[r, keep]), []).append(y[r])
        ceil = max(ceil, sum(max(v.count(0), v.count(1)) for v in acc.values())/32)
    o = min(map(len, sp))
    return dict(depends=len(used), first_order=o, first_coefficient=max(abs(v) for k, v in sp.items() if len(k) == o),
                leap=leap, reads=reads(list(range(32)), frozenset(range(5))), ceiling_missing_one=ceil)


# ---------- models ----------
class Iter(nn.Module):
    def __init__(self, ff=64):
        super().__init__()
        self.m = M.HRLR(nv=2, n_ops=2, d=D, K=K, enc_layers=1, ff=ff)
        self.m.out, self.m.head = M.QueryReadout(E, D, ff), nn.Linear(D, 2)

    def forward(self, z, op):
        return self.m.decode(self.m.step(self.m.encode(z, None), op))


class Seq(nn.Module):
    def __init__(self, ff=63, last=64):
        super().__init__()
        self.m = M.Plain(nv=4, n_ops=2, d=D, layers=3, ff=ff)
        self.m.out, self.m.head = M.QueryReadout(E, D, last), nn.Linear(D, 2)

    def forward(self, z, op):
        return self.m.head(self.m.out(self.m.enc(torch.cat([z, op[:, None]+2], 1), None)))


MODELS = dict(H=Iter, T=Seq)


def budget():
    import experiments.ax23 as old
    keep, old.E = old.E, E                     # ax23.macs builds its probe input from its own E
    try:
        out = {k: dict(macs=macs(c()), params=M.n_params(c())) for k, c in MODELS.items()}
    finally:
        old.E = keep
    a, b = (out[k]['macs'][0] for k in 'HT')
    out['relative_gap'] = abs(a-b)/min(a, b)
    check(out['relative_gap'] < .01, 'MAC gap')
    return out


# ---------- data ----------
def split():
    order = np.random.default_rng(2400).permutation(2**E)
    return order[4096:], order[:4096]


def targets(x):
    y = np.empty((2, *x.shape), dtype=np.int8)
    for o in (0, 1):
        y[o][:, PERM[o]] = x
    return y


def batches(seed, steps, n):
    rng = np.random.default_rng(seed+1000)
    return rng.integers(0, n, (steps, BATCH)), rng.integers(0, 2, (steps, BATCH))


def score(pred, x, wire):
    """pred (2,n,15) in output positions. Accuracy on mixed (R) and untouched (L) bits, and whole answers."""
    good = np.stack([pred[o][:, PERM[o]] == x for o in (0, 1)])
    return dict(mixed=float(good[:, :, wire[1]].mean()), plain=float(good[:, :, wire[0]].mean()),
                exact=float(good.all(2).mean()))


@torch.no_grad()
def predict(model, z):
    model.eval()
    out = np.stack([torch.cat([model(p, torch.full((len(p),), o)).argmax(-1) for p in z.split(1024)]).numpy() for o in (0, 1)])
    model.train()
    return out.astype(np.int8)


def train(arch, cell, seed, steps, twin=False):
    wire = wiring(seed)
    tr, te = split()
    ztr, zte = bits(tr), bits(te)              # identical presented inputs in every cell
    xtr, xte = encode(ztr, cell, wire), encode(zte, cell, wire)
    y, z, zt = torch.tensor(targets(xtr)).long(), torch.tensor(ztr).long(), torch.tensor(zte).long()
    rows, ops = batches(seed, steps, len(tr))
    if twin:                                   # same batches, different order inside each: equal up to rounding
        q = np.random.default_rng(seed+7).permutation(BATCH)
        rows, ops = rows[:, q], ops[:, q]
    torch.manual_seed(seed)
    model = MODELS[arch]()
    rec = dict(arch=arch, cell=cell, seed=seed, twin=twin, steps=steps, initial=digest(model),
               rows=sha(np.ascontiguousarray(rows).tobytes()), curve=[], loss=[])
    rows, ops = torch.tensor(rows), torch.tensor(ops)
    opt = torch.optim.AdamW(model.parameters(), lr=.001, weight_decay=.01)
    start, total = time.process_time(), 0.
    for s in range(1, steps+1):
        opt.param_groups[0]['lr'] = .001*min(s/100, 1)
        r, o = rows[s-1], ops[s-1]
        loss = F.cross_entropy(model(z[r], o).flatten(0, 1), y[o, r].flatten())
        check(torch.isfinite(loss), 'loss')
        opt.zero_grad(set_to_none=True)
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 1., error_if_nonfinite=True)
        opt.step()
        total += float(loss.detach())
        if s % EVERY == 0:
            c = score(predict(model, zt[:1024]), xte[:1024], wire)
            rec['curve'].append([s, c['mixed'], c['plain'], c['exact']])
            rec['loss'].append(total/EVERY)
            total = 0.
    pred = predict(model, zt)
    packed = np.packbits(pred, axis=2).tobytes()
    rec.update(final=digest(model), held=score(pred, xte, wire), cpu=time.process_time()-start,
               train_fit=score(predict(model, z[:4096]), xtr[:4096], wire),
               T95=next((s for s, m, *_ in rec['curve'] if m >= .95), None), predictions_sha256=sha(packed))
    return rec, packed


def preflight():
    out = dict(budget=budget(), structure={c: structure(c) for c in CELLS}, spectra={})
    for c in CELLS:
        out['spectra'][c] = {''.join('abcde'[i] for i in k): v for k, v in spectrum(c).items()}
    want = dict(I=(1, 1, 1., 1, 1), A=(3, 1, .5, 1, 3), C=(5, 1, .5, 1, 5), D=(5, 1, .5, 3, 5),
                G=(5, 3, .5, 3, 5), E=(3, 3, 1., 3, 3), F=(5, 5, 1., 5, 5))
    for c, w in want.items():
        s = out['structure'][c]
        check((s['depends'], s['first_order'], s['first_coefficient'], s['leap'], s['reads']) == w, 'structure '+c)
        check(s['ceiling_missing_one'] <= .875, 'ceiling '+c)
    cube = bits(np.arange(2**E))
    pw = 2**np.arange(E)
    out['cube_single_bit_max_correlation'] = {}
    for s in SEEDS:
        wire = wiring(s)
        check(sorted([*wire[0], *wire[1]]) == list(range(E)) and all(len(set(q)) == 4 and set(q) <= set(wire[0]) for q in wire[2]), 'wiring')
        for c in CELLS:
            x = encode(cube, c, wire)
            check(len(np.unique(x @ pw)) == 2**E and np.array_equal(encode(x, c, wire), cube), 'bijection')
            check(np.array_equal(x[:, wire[0]], cube[:, wire[0]]), 'plain half')
            if s == SEEDS[0]:
                m = ((1-2.*cube).T @ (1-2.*x[:, wire[1]]))/2**E if False else np.einsum('ni,nj->ij', 1-2.*cube, 1-2.*x[:, wire[1]])/2**E
                out['cube_single_bit_max_correlation'][c] = float(abs(m).max())
    x = encode(cube, 'X', None)
    check(len(np.unique(x @ pw)) == 2**E, 'random bijection')
    for o in (0, 1):                           # direct edge oracle for the operation
        for v in cube[[5, 777, 31000]]:
            on = {tuple(sorted((OPS[o][i], OPS[o][j]))) for (i, j), b in zip(EDGES, v) if b}
            check(targets(v[None])[o][0].tolist() == [int(e in on) for e in EDGES], 'operation')
    tr, te = split()
    check(len(te) == 4096 and len(tr) == 28672 and not set(tr) & set(te), 'split')
    xt, wire = encode(bits(te), 'C', wiring(2401)), wiring(2401)
    y = targets(xt)
    check(score(y, xt, wire) == dict(mixed=1., plain=1., exact=1.), 'oracle')
    check(score(1-y, xt, wire) == dict(mixed=0., plain=0., exact=0.), 'inverted')
    raw = score(targets(bits(te)), xt, wire)   # copying the presented bits
    check(raw['plain'] == 1 and abs(raw['mixed']-.75) < .02, 'copy baseline')
    out['copy_baseline_C'] = raw
    return out


def grid():
    jobs = [(c, s, False) for s in SEEDS for c in CELLS]+[(c, s, True) for s in SEEDS for c in 'CDE']+[('X', SEEDS[0], False)]
    return jobs


def main(arch, steps, folder):
    """One architecture per process. Appends one JSON line per finished run."""
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    subprocess.run(['sh', 'results/AX24/verify.sh'], check=True)
    root = H3.ROOT/'research'
    head = dict(kind='header', arch=arch, steps=steps, source=sha(Path(__file__).read_bytes()),
                registration=sha((root/'preregistrations/AX24.md').read_bytes()),
                digicert_tsr_sha256=sha((root/'stamps/AX24/digicert.tsr').read_bytes()),
                torch=torch.__version__, numpy=np.__version__, preflight=preflight())
    with (folder/f'{arch}.jsonl').open('x') as f, (folder/f'{arch}.pred').open('xb') as g:
        print(json.dumps(head), file=f, flush=True)
        for c, s, twin in grid():
            rec, packed = train(arch, c, s, steps, twin)
            g.write(packed)
            g.flush()
            print(json.dumps(rec), file=f, flush=True)
            print(arch, c, s, 'twin' if twin else '', 'T95', rec['T95'], rec['held'], round(rec['cpu'], 1), flush=True)
        print(json.dumps(dict(kind='end', runs=len(grid()))), file=f, flush=True)


if __name__ == '__main__':
    signal.alarm(int(sys.argv[4]))
    main(sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]))
    signal.alarm(0)

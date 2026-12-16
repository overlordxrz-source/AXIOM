"""AX23: eight-vertex structural shift. HRLR and a plain transformer, same inputs, matched dense forward MACs."""
from itertools import combinations
import json
from pathlib import Path
import resource
import signal
import subprocess
import sys
import time

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F
from axiom.hrlr import models as M
from experiments.h3e2_fit import check, digest, h, sha

V, E, D_MODEL, STEPS = 8, 28, 32, 1000
EDGES = list(combinations(range(V), 2))
OPS = dict(cycle=[(i+1) % V for i in range(V)], swap=[1, 0]+list(range(2, V)))
SEEDS, VIEWS, TARGET_D = (2302, 2303), ('native', 'wiring', 'dense'), 1153792


# ---------- data ----------
def twin(x):
    """x (B,28) -> bool: some pair i,j has equal adjacency to every other vertex (edge ij ignored)."""
    a = np.zeros((len(x), V, V), dtype=np.int8)
    for k, (i, j) in enumerate(EDGES):
        a[:, i, j] = a[:, j, i] = x[:, k]
    out = np.zeros(len(x), dtype=bool)
    for i, j in EDGES:
        rest = [v for v in range(V) if v not in (i, j)]
        out |= (a[:, i, rest] == a[:, j, rest]).all(1)
    return out


def act(x, op):
    g, y = OPS[op], np.empty_like(x)
    for k, (i, j) in enumerate(EDGES):
        y[:, EDGES.index(tuple(sorted((g[i], g[j]))))] = x[:, k]
    return y


def sample():
    """One rejection stream. Each new complement class fills its (twin, parity) bucket until full."""
    rng = np.random.default_rng(2300)
    want = {(t, p): (256 if t else 2048) for t in (0, 1) for p in (0, 1)}
    got, seen = {k: [] for k in want}, set()
    while any(len(got[k]) < want[k] for k in want):
        block = rng.integers(0, 2, (4096, E), dtype=np.int8)
        for x, t in zip(block, twin(block)):
            key = min(x.tobytes(), (1-x).tobytes())
            k = (int(t), int(x.sum()) % 2)
            if key in seen or len(got[k]) == want[k]:
                continue
            seen.add(key)
            got[k].append(x)
    # both orientations adjacent: rows 2i and 2i+1 are complements; even-parity block first
    return [np.concatenate([np.stack([v for x in got[t, p] for v in (x, 1-x)]) for p in (0, 1)]) for t in (0, 1)]


def audit(train, held):
    check((len(train), len(held)) == (8192, 1024), 'split size')
    for x, flag in ((train, False), (held, True)):
        check((twin(x) == flag).all(), 'invariant')
        check(np.array_equal(x[::2], 1-x[1::2]) and len(np.unique(x, axis=0)) == len(x), 'complements')
        half = len(x)//2
        check((x[:half].sum(1) % 2 == 0).all() and (x[half:].sum(1) % 2 == 1).all(), 'parity blocks')
        for op in OPS:
            y = act(x, op)
            check(np.array_equal(twin(y), twin(x)) and np.array_equal(act(1-x, op), 1-y), 'op invariance')
            inv = x
            for _ in range({'cycle': V, 'swap': 2}[op]):
                inv = act(inv, op)
            check(np.array_equal(inv, x) and not np.array_equal(y, x), 'op order')
            adj = {tuple(sorted((OPS[op][i], OPS[op][j]))) for (i, j), b in zip(EDGES, x[5]) if b}
            check([int(e in adj) for e in EDGES] == y[5].tolist(), 'direct oracle')
    check(not set(map(bytes, train)) & set(map(bytes, held)), 'overlap')


def view(x, name):
    if name == 'native':
        return x.copy()
    if name == 'wiring':
        return x[:, np.random.default_rng(2301).permutation(E)]
    return x ^ (x.sum(1, keepdims=True) % 2).astype(x.dtype)


def undo(z, name):
    if name == 'wiring':
        out = np.empty_like(z)
        out[:, np.random.default_rng(2301).permutation(E)] = z
        return out
    return view(z, name)          # native identity; dense is an involution in even length


def schedule(seed):
    """(1000,4,8) state positions inside a parity block; cells = even/cycle, even/swap, odd/cycle, odd/swap."""
    pos = np.random.default_rng(seed+1000).integers(0, 4096, (STEPS, 4, 8))
    rows = pos + np.array([0, 0, 4096, 4096])[None, :, None]
    ops = np.broadcast_to(np.array([0, 1, 0, 1])[None, :, None], rows.shape)
    return rows.reshape(STEPS, 32), ops.reshape(STEPS, 32).copy()


# ---------- models ----------
class H(nn.Module):
    def __init__(self, ff=64):
        super().__init__()
        self.m = M.HRLR(nv=2, n_ops=2, d=D_MODEL, K=29, enc_layers=1, ff=ff)
        self.m.out, self.m.head = M.QueryReadout(E, D_MODEL, ff), nn.Linear(D_MODEL, 2)

    def latent(self, z, op):
        return self.m.encode(z, None)          # before the operation

    def forward(self, z, op):
        return self.m.decode(self.m.step(self.m.encode(z, None), op))


class T(nn.Module):
    def __init__(self, ff=63):
        super().__init__()
        self.m = M.Plain(nv=4, n_ops=2, d=D_MODEL, layers=3, ff=ff)
        self.m.out, self.m.head = M.QueryReadout(E, D_MODEL, 65), nn.Linear(D_MODEL, 2)

    def latent(self, z, op):
        return self.m.enc(torch.cat([z, op[:, None]+2], 1), None)

    def forward(self, z, op):
        return self.m.head(self.m.out(self.latent(z, op)))


def macs(model):
    """Measured on live module shapes for one row: attention (2q+2k)d^2+2qkd, every Linear tokens*in*out."""
    total, head, hooks = [0], [0], []
    def att(m, a, o):
        q, k, d = a[0].shape[1], a[1].shape[1], m.embed_dim
        total[0] += (2*q+2*k)*d*d + 2*q*k*d
    def lin(m, a, o):
        n = a[0].shape[1]*m.in_features*m.out_features
        (head if m is model.m.head else total)[0] += n
    for m in model.modules():
        if isinstance(m, nn.MultiheadAttention):
            hooks.append(m.register_forward_hook(att))
        elif type(m) is nn.Linear:
            hooks.append(m.register_forward_hook(lin))
    model.train()
    with torch.no_grad():
        model(torch.zeros(1, E, dtype=torch.long), torch.zeros(1, dtype=torch.long))
    for x in hooks:
        x.remove()
    return total[0], head[0]


def budget():
    a, b = H(), T()
    ma, mb, bad = macs(a), macs(b), macs(T(ff=64))
    pa, pb = M.n_params(a), M.n_params(b)
    check(ma == mb and ma[0] == TARGET_D, f'MACs {ma} {mb}')
    check(bad != ma, 'MAC negative control')
    check(abs(pa-pb) < .06*min(pa, pb), 'parameters')
    return dict(H=dict(macs=ma, params=pa), T=dict(macs=mb, params=pb), wrong_ff64_T=bad)


def train(model, z, y, rows, ops):
    opt = torch.optim.AdamW(model.parameters(), lr=.001, weight_decay=.01)
    model.train()
    start, trace = time.process_time(), []
    for step in range(1, len(rows)+1):
        opt.param_groups[0]['lr'] = .001*min(step/100, 1)
        r, o = rows[step-1], ops[step-1]
        loss = F.cross_entropy(model(z[r], o).flatten(0, 1), y[o, r].flatten())
        check(torch.isfinite(loss), 'loss')
        opt.zero_grad(set_to_none=True)
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 1., error_if_nonfinite=True)
        opt.step()
        if step % 100 == 0:
            trace.append(round(float(loss.detach()), 5))
    check(all(torch.isfinite(p).all() for p in model.parameters()), 'parameters')
    return dict(cpu=time.process_time()-start, loss_every_100=trace)


# ---------- evaluation ----------
@torch.no_grad()
def predict(model, z):
    model.eval()
    out = []
    for op in (0, 1):
        for part in z.split(512):
            logits = model(part, torch.full((len(part),), op))
            check(torch.isfinite(logits).all(), 'logits')
            out.append(logits.argmax(-1))
    return torch.cat(out).numpy().astype(np.int8)       # all cycle rows, then all swap rows


def score(pred, truth):
    """Rows: cycle block then swap block; inside each, even states then odd, complements adjacent."""
    check(pred.shape == truth.shape and len(pred) % 4 == 0, 'score shape')
    good, n = (pred == truth).all(1), len(pred)
    q = good.reshape(2, 2, n//4).mean(2)
    return dict(exact=float(good.mean()), bits=float((pred == truth).mean()),
                even=float(q[:, 0].mean()), odd=float(q[:, 1].mean()),
                cycle=float(q[0].mean()), swap=float(q[1].mean()),
                both_correct_pairs=float((good[::2] & good[1::2]).mean()))


def score_controls(truth):
    s = score(truth, truth)
    check(all(v == 1 for v in s.values()), 'held oracle')
    flip = score(1-truth, truth)
    check(flip['exact'] == flip['bits'] == 0, 'inverted')
    one = truth.copy()
    one[::2, 0] ^= 1
    s1 = score(one, truth)
    check(s1['exact'] == .5 and s1['both_correct_pairs'] == 0, 'one side')
    return dict(oracle=s, inverted=flip, one_side=s1, constant=score(np.zeros_like(truth), truth))


@torch.no_grad()
def latent(model, z):
    model.eval()
    return torch.cat([model.latent(p, torch.zeros(len(p), dtype=torch.long)).flatten(1)
                      for p in z.split(512)]).double().numpy()


def ridge(xtr, ytr, xte, yte, full=False):
    """min mean row SSE + .001 ||W||^2 on centred data, float64. Torch products: numpy matmul raises
    spurious floating-point flags with Accelerate on this machine (checked against a BLAS-free solve in test.py)."""
    xtr, xte, ytr = (torch.as_tensor(np.asarray(v, dtype=np.float64)) for v in (xtr, xte, ytr))
    mx, my = xtr.mean(0), ytr.mean(0)
    a = xtr-mx
    w = torch.linalg.solve(a.T @ a/len(a) + .001*torch.eye(a.shape[1], dtype=torch.float64), a.T @ (ytr-my)/len(a))
    check(torch.isfinite(w).all(), 'ridge')
    acc = float((((xte-mx) @ w + my > .5).numpy() == yte).mean())
    return (acc, w.numpy()) if full else acc


def gates(r):
    """r[seed][view][arm] -> dict(exact, trained, untrained, shuffled)."""
    def every(f):
        return all(f(r[s]) for s in r)
    return dict(
        P1=any(every(lambda x: x['native'][a]['exact'] >= .70) for a in 'HT'),
        P2=every(lambda x: x['wiring']['H']['exact'] >= .70 and x['wiring']['H']['trained'] >= .95),
        P3=every(lambda x: x['dense']['H']['exact'] >= .70 and x['dense']['H']['trained'] >= .95
                 and x['dense']['H']['trained']-x['dense']['H']['untrained'] >= .10
                 and x['dense']['H']['trained']-x['dense']['H']['shuffled'] >= .20),
        P4=every(lambda x: x['dense']['H']['exact']-x['dense']['T']['exact'] >= .05),
        P5=every(lambda x: all(x['native'][a]['exact']-x['dense'][a]['exact'] >= .20 for a in 'HT')))


def gate_controls():
    good = dict(exact=1., trained=1., untrained=.5, shuffled=.5)
    r = {s: {v: {a: dict(good) for a in 'HT'} for v in VIEWS} for s in SEEDS}
    check(gates(r) == dict(P1=True, P2=True, P3=True, P4=False, P5=False), 'gate A')
    for s in r:
        for a in 'HT':
            r[s]['dense'][a]['exact'] = .1
    check(gates(r) == dict(P1=True, P2=True, P3=False, P4=False, P5=True), 'gate B')
    r[2303]['native']['H']['exact'] = r[2302]['native']['T']['exact'] = .69
    check(gates(r)['P1'] is False, 'same architecture on both seeds')


def setup():
    train_x, held_x = sample()
    audit(train_x, held_x)
    try:
        audit(np.concatenate([held_x]*8), train_x[:1024])
    except ValueError as e:
        check(str(e) == 'invariant', 'swap rejection')
    else:
        raise ValueError('swapped split accepted')
    for x in (train_x, held_x):
        for v in VIEWS:
            z = view(x, v)
            check(np.array_equal(undo(z, v), x) and (v == 'native') == np.array_equal(z, x), 'inversion '+v)
    return train_x, held_x


def run(out, folder):
    start = time.monotonic()
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    subprocess.run(['sh', 'results/AX23/verify.sh'], check=True)
    research = h.ROOT/'research'
    out.update(registration=sha((research/'preregistrations/AX23.md').read_bytes()),
               digicert_tsr_sha256=sha((research/'stamps/AX23/digicert.tsr').read_bytes()),
               sectigo_tsr_sha256=sha((research/'stamps/AX23/sectigo.tsr').read_bytes()),
               source=sha(Path(__file__).read_bytes()), torch=torch.__version__, numpy=np.__version__)
    gate_controls()
    out['budget'] = budget()
    train_x, held_x = setup()
    out['data'] = dict(train=sha(train_x.tobytes()), held=sha(held_x.tobytes()), swapped_rejected=True,
                       train_weights=np.bincount(train_x.sum(1), minlength=E+1).tolist(),
                       held_weights=np.bincount(held_x.sum(1), minlength=E+1).tolist())
    y = torch.tensor(np.stack([act(train_x, op) for op in OPS])).long()
    ztr = {v: torch.tensor(view(train_x, v)).long() for v in VIEWS}
    print('controls passed', out['budget'], out['data'], flush=True)
    # ---- phase 1: train every model, freeze, hash. No held tensor is built for any model here.
    runs, states, initial = {}, {}, {}
    for s in SEEDS:
        rows, ops = map(torch.tensor, schedule(s))
        cell = (rows >= 4096).long()*2 + ops
        check(all((cell == c).sum(1).eq(8).all() for c in range(4)), 'schedule balance')
        for v in VIEWS:
            for a, cls in (('H', H), ('T', T)):
                torch.manual_seed(s)
                model = cls()
                key = f'{s}/{v}/{a}'
                initial[key] = {k: t.clone() for k, t in model.state_dict().items()}
                rec = dict(initial=digest(model), schedule=sha(rows.numpy().tobytes()+ops.numpy().tobytes()))
                rec.update(train(model, ztr[v], y, rows, ops), final=digest(model))
                runs[key], states[key] = rec, {k: t.clone() for k, t in model.state_dict().items()}
                print(key, rec['loss_every_100'], round(rec['cpu'], 1), flush=True)
    for s in SEEDS:
        for a in 'HT':
            check(len({runs[f'{s}/{v}/{a}']['initial'] for v in VIEWS}) == 1, 'paired initialization')
        check(len({runs[f'{s}/{v}/{a}']['schedule'] for v in VIEWS for a in 'HT'}) == 1, 'paired schedule')
    torch.save(states, folder/'endpoints.pt')
    out['endpoints'] = sha((folder/'endpoints.pt').read_bytes())
    (folder/'endpoints.sha256').write_text(out['endpoints']+'  endpoints.pt\n'
                                           + ''.join(f'{r["final"]}  {k}\n' for k, r in runs.items()))
    out.update(runs=runs, frozen_at=time.monotonic()-start)
    print('all models frozen', out['endpoints'], flush=True)
    # ---- phase 2: held evaluation and frozen linear diagnostics
    truth = np.concatenate([act(held_x, op) for op in OPS])
    ttr = np.concatenate([act(train_x, op) for op in OPS])
    out['controls'] = score_controls(truth)
    raw = {v: ridge(view(train_x, v), train_x, view(held_x, v), held_x) for v in VIEWS}
    check(raw['native'] == 1, 'raw native recovery')
    out['raw_linear'] = raw
    print('raw linear', raw, flush=True)
    table = {s: {v: {} for v in VIEWS} for s in SEEDS}
    for key, rec in runs.items():
        s, v, a = key.split('/')
        model = dict(H=H, T=T)[a]()
        zte = torch.tensor(view(held_x, v)).long()
        model.load_state_dict(initial[key])
        check(digest(model) == rec['initial'], 'initial reload')
        u = ridge(latent(model, ztr[v]), train_x, latent(model, zte), held_x)
        model.load_state_dict(states[key])
        check(digest(model) == rec['final'], 'endpoint reload')
        pred = predict(model, zte)
        packed = np.packbits(pred, axis=1).tobytes()
        ltr, lte = latent(model, ztr[v]), latent(model, zte)
        rec.update(held=score(pred, truth), predictions=packed.hex(), predictions_sha256=sha(packed),
                   probe=dict(trained=ridge(ltr, train_x, lte, held_x), untrained=u,
                              shuffled=ridge(ltr, np.roll(train_x, 137, 0), lte, held_x)),
                   unregistered_training_fit=score(predict(model, ztr[v]), ttr))
        check(digest(model) == rec['final'], 'evaluation changed model')
        table[int(s)][v][a] = dict(exact=rec['held']['exact'], **rec['probe'])
        print(key, 'held', rec['held'], 'probe', rec['probe'],
              'train exact', rec['unregistered_training_fit']['exact'], flush=True)
    out['hits'] = gates(table)
    out['native_floor_failed'] = {a: any(table[s]['native'][a]['exact'] < .10 for s in SEEDS) for a in 'HT'}
    out.update(elapsed=time.monotonic()-start, maxrss_mac_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    print(out['hits'], out['native_floor_failed'], round(out['elapsed'], 1), flush=True)


if __name__ == '__main__':
    signal.alarm(540)
    target = Path(sys.argv[1])
    with target.open('x') as f:
        evidence = {}
        try:
            run(evidence, target.parent)
        finally:
            print(json.dumps(evidence, indent=2, allow_nan=False), file=f)
    signal.alarm(0)

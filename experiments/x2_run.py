"""X2 confirmatory runner. Fresh seeds; gate scripts in results/X2/gate were exploratory.

Per seed s: train a Z_48 body (A) on 50% of the table, 3000 steps. For each target table (order 48, freshly
relabeled per seed) and data budget f, arms:
  ALIGN     frozen trained body, learn only tied token embeddings (2000 steps, early stop on a validation third)
  RANDOM    frozen untrained body (seeded), same procedure (control)
  FT        trained body as initialization, new tied embeddings, all weights trained (4000 steps, early stop)
  SCRATCH   fresh network, all weights (4000 steps, early stop)
FT and SCRATCH run only on Z48 and Z2xZ24. Accept rule (registered): validation accuracy >= 0.9.
Cost recorded: target examples used (= training budget) and gradient steps to the selected checkpoint.
"""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import torch

from experiments import x2_groups as G

N, SEEDS, FRACS = 48, (3101, 3102, 3103), (0.1, 0.3)


def dihedral(k):
    idx = np.arange(2*k)
    i, j = idx % k, idx // k
    sgn = np.where(j[:, None] == 0, 1, -1)
    return ((i[:, None]+sgn*i[None, :]) % k)+k*((j[:, None]+j[None, :]) % 2)


def isotope(T, rng, comm):
    p1 = rng.permutation(N)
    p2 = p1 if comm else rng.permutation(N)
    return rng.permutation(N)[T[p1][:, p2]]


def tables(seed):
    rng = np.random.default_rng(seed+77)
    Z = G.cyclic(N)
    t = dict(Z48=Z, Z2xZ24=G.product(2, 24), Z4xZ12=G.product(4, 12), D24=dihedral(24),
             comm_isotope=isotope(Z, rng, True), isotope=isotope(Z, rng, False))
    return {k: G.relabel(v, np.random.default_rng(seed*10+i).permutation(N)) for i, (k, v) in enumerate(t.items())}


def digest(m):
    return hashlib.sha256(b''.join(p.detach().numpy().tobytes() for p in m.parameters())).hexdigest()[:12]


def acc(net, T, idx, E=None):
    with torch.no_grad():
        return (net(torch.tensor(idx // N), torch.tensor(idx % N), E).argmax(1) == torch.tensor(T.reshape(-1)[idx])).float().mean().item()


def train_select(net, T, fit_, val, te, chunks, params, E=None, wd=0.0):
    best, step = None, 0
    for c in range(chunks):
        G.fit(net, T, fit_, val, 250, params, emb=E, wd=wd, every=250)
        step += 250
        v = acc(net, T, val, E)
        if best is None or v > best['val']:
            best = dict(val=v, held=acc(net, T, te, E), fit=acc(net, T, fit_, E), step=step)
    return best


def body(seed, folder):
    path = folder/f'A_{seed}.pt'
    torch.manual_seed(seed)
    m = G.Net(N)
    if path.exists():
        m.load_state_dict(torch.load(path))
        return m, None
    tr, te = G.split(N, .5, seed)
    curve = G.fit(m, G.cyclic(N), tr, te, 3000, m.parameters(), wd=1.0, every=500)
    torch.save(m.state_dict(), path)
    return m, curve


def jobs():
    out = []
    for s in SEEDS:
        for name in ('Z48', 'Z2xZ24', 'Z4xZ12', 'D24', 'comm_isotope', 'isotope'):
            for f in FRACS:
                for arm in ('ALIGN', 'RANDOM')+(('FT', 'SCRATCH') if name in ('Z48', 'Z2xZ24') else ()):
                    out.append((s, name, f, arm))
    return out


def run(job, folder):
    s, name, f, arm = job
    torch.set_num_threads(1)
    A, _ = body(s, folder)
    T = tables(s)[name]
    tr, te = G.split(N, f, s+1)
    val, fit_ = tr[:len(tr)//3], tr[len(tr)//3:]
    t0 = time.process_time()
    torch.manual_seed(s+5)
    if arm in ('ALIGN', 'RANDOM'):
        if arm == 'RANDOM':
            torch.manual_seed(s+999)
            A = G.Net(N)
            torch.manual_seed(s+5)
        for p in A.body_parameters():
            p.requires_grad_(False)
        E = torch.nn.Parameter(torch.randn(N, 128)/128**.5)
        rec = train_select(A, T, fit_, val, te, 8, [E], E=E)
    else:
        net = G.Net(N)
        if arm == 'FT':
            net.load_state_dict(A.state_dict())
            with torch.no_grad():
                net.emb.copy_(torch.randn(N, 128)/128**.5)
        rec = train_select(net, T, fit_, val, te, 16, list(net.parameters()), wd=1.0)
    rec.update(seed=s, table=name, frac=f, arm=arm, body=digest(A), examples=len(tr), accept=rec['val'] >= .9,
               cpu=time.process_time()-t0)
    return rec


def main(part, parts, folder):
    folder.mkdir(parents=True, exist_ok=True)
    with (folder/f'part{part}.jsonl').open('x') as out:
        for s in SEEDS:                                  # bodies first (deterministic; both parts may train them)
            m, curve = body(s, folder) if part == 0 else (None, None)
            if curve:
                print(json.dumps(dict(kind='body', seed=s, curve=curve, digest=digest(m))), file=out, flush=True)
        if part != 0:
            while not all((folder/f'A_{s}.pt').exists() for s in SEEDS):
                time.sleep(5)
        for i, job in enumerate(jobs()):
            if i % parts == part:
                print(json.dumps(run(job, folder)), file=out, flush=True)
        print(json.dumps(dict(kind='end', part=part)), file=out, flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3]))

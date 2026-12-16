"""Preflight: budget, split, scorer and gate controls, plus timing on RANDOM labels only. No registered training."""
import json, time
import numpy as np, torch
from experiments import ax23 as a
torch.set_num_threads(1); torch.use_deterministic_algorithms(True)
a.gate_controls()
print(json.dumps(a.budget()))
tr, te = a.setup()
print('split ok', tr.shape, te.shape, 'weights held', np.bincount(te.sum(1), minlength=29).tolist())
truth = np.concatenate([a.act(te, o) for o in a.OPS])
print(json.dumps(a.score_controls(truth)))
print('raw native', a.ridge(tr, tr, te, te))
g = torch.Generator().manual_seed(0)
z = torch.randint(2, (8192, 28), generator=g); y = torch.randint(2, (2, 8192, 28), generator=g)
rows, ops = (torch.tensor(v[:30]) for v in a.schedule(1))
for c in (a.H, a.T):
    m = c(); t = time.monotonic(); a.train(m, z, y, rows, ops); print(c.__name__, 'sec/step', (time.monotonic()-t)/30)
    t = time.monotonic(); a.latent(m, z); a.predict(m, z); print('eval s', time.monotonic()-t)
t = time.monotonic(); a.ridge(torch.randn(8192, 928).numpy(), tr, torch.randn(1024, 928).numpy(), te); print('ridge s', time.monotonic()-t)

# BLAS-free check of the ridge solver: einsum normal equations and einsum prediction, small shape.
r = np.random.default_rng(0); x, xt = r.normal(size=(8192, 60)), r.normal(size=(1024, 60))
lab = (x[:, :28] + .7*r.normal(size=(8192, 28)) > 0).astype(np.int8); lt = (xt[:, :28] > 0).astype(np.int8)
acc, w = a.ridge(x, lab, xt, lt, full=True)
c = x-x.mean(0); cov = np.einsum('ni,nj->ij', c, c, optimize=False)/8192
res = np.abs(np.einsum('ij,jk->ik', cov, w, optimize=False)+.001*w-np.einsum('ni,nk->ik', c, lab-lab.mean(0), optimize=False)/8192).max()
acc2 = ((np.einsum('ni,ik->nk', xt-x.mean(0), w, optimize=False)+lab.mean(0) > .5) == lt).mean()
assert res < 1e-12 and acc == acc2 and acc > .9, (res, acc, acc2)
assert a.ridge(x, np.roll(lab, 137, 0), xt, lt) < .6
print('ridge residual', res, 'accuracy', acc, 'shifted rejected')

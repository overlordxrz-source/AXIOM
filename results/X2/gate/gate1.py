"""Gate 1 (exploratory, before registration): time to learn Z_48 to >=99% held; then ALIGN a random relabeling of Z_48
with the body frozen (positive control) and with a random untrained body (control)."""
import json, time, sys
import numpy as np, torch
from experiments import x2_groups as G
torch.manual_seed(0); torch.set_num_threads(2)
n = 48
T = G.cyclic(n)
tr, te = G.split(n, .5, 1)
m = G.Net(n)
t0 = time.time()
cA = G.fit(m, T, tr, te, 6000, m.parameters(), log=dict(phase='A'))
print(json.dumps(dict(phase='A_done', sec=time.time()-t0, final=cA[-1])), flush=True)
torch.save(m.state_dict(), 'results/X2/gate/A_z48.pt')
perm = np.random.default_rng(7).permutation(n)
B = G.relabel(T, perm)
for body in ('trained', 'random'):
    net = m if body == 'trained' else G.Net(n)
    for p in net.body_parameters(): p.requires_grad_(False)
    E = torch.nn.Parameter(torch.randn(n, 128)/128**.5)
    t0 = time.time()
    c = G.fit(net, B, tr, te, 4000, [E], emb=E, wd=0.0, log=dict(phase='align', body=body))
    ref = m.emb.detach()
    print(json.dumps(dict(phase='align_done', body=body, sec=time.time()-t0, final=c[-1],
                          match=G.match(E.detach(), ref, B, T) if body == 'trained' else None)), flush=True)

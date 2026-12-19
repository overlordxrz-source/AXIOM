"""Which key in the 90,150-form universe agrees best with Johnson's rule? 200,000 pairs; then exact pairwise test."""
import sys, numpy as np, torch
sys.path.insert(0,'experiments/x9')
import amortise as A, repr_pilot as P
rng=np.random.default_rng(5); a,b=A.items(rng,3000),A.items(rng,3000); k=P.HELD['johnson']; y=torch.tensor(k(a.numpy().astype(float))<k(b.numpy().astype(float)))
m=(A.allsign(a,b)==y).float().mean(1); m2=torch.maximum(m,1-m); L='uvwUVW'; O='+-*/'
sh=lambda s: L[s[0]] if s[1]<0 else f'({L[s[0]]}{O[s[1]]}{L[s[2]]})'; top=torch.argsort(m2,descending=True)[:8]
a,b=A.items(rng,200000),A.items(rng,200000); y=torch.tensor(k(a.numpy().astype(float))<k(b.numpy().astype(float)))
for i in top.tolist():
    f=A.FORMS[i]; v=lambda x: A.keyval(torch.tensor([i]),x[None])[0]; acc=((v(a)<v(b))==y).float().mean().item(); print(sh(A.SUB[f[0]])+(O[f[1]]+sh(A.SUB[f[2]]) if f[1]>=0 else ''), 'agreement', round(max(acc,1-acc),6))

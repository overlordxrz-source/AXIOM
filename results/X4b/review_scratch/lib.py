"""Reviewer code for X4b. Own forward pass, own tables and splits, own fitting loop (tied or three separate embeddings)."""
import json, sys, time, numpy as np, torch
from torch.nn import functional as F
from experiments import x2_groups as G
torch.set_num_threads(1); N=48; I=np.arange(N); ROOT='/Users/overlord/Projects/AXIOM/results/'
def iso_maps(s):
    r=np.random.default_rng(s+77); p1=r.permutation(N); p2=r.permutation(N); return p1,p2,r.permutation(N)
def raw(t,s):
    if t=='add': return np.add.outer(I,I)%N
    if t=='neg': return -np.add.outer(I,I)%N
    if t=='sub': return np.subtract.outer(I,I)%N
    if t=='isotope':
        p1,p2,q=iso_maps(s); return q[np.add.outer(p1,p2)%N]
    if t=='D24':
        i,j=I%24,I//24; return (i[:,None]+np.where(j[:,None]==0,1,-1)*i)%24+24*(j[:,None]^j)
IDX=dict(add=0,neg=1,sub=2,isotope=3,D24=4)
def perm(t,s): return np.random.default_rng(s*10+IDX[t]).permutation(N)
def table(t,s):
    p=perm(t,s); T=np.zeros((N,N),int); T[np.ix_(p,p)]=p[raw(t,s)]; return T
def parts(s):
    o=np.random.default_rng(s+1).permutation(N*N); k=int(.4*N*N); g=np.zeros(N*N,bool); g[o[:k]]=True; te=o[k:]
    return o[k//3:k],o[:k//3],te,te[~g[(te%N)*N+te//N]],g.reshape(N,N)
def load(path):
    m=G.Net(N); m.load_state_dict(torch.load(path)); m.eval(); [p.requires_grad_(False) for p in m.parameters()]; return m
def fwd(m,Ex,Ey,Eo,x,y):
    h=torch.stack([Ex[x],Ey[y],m.eq.expand(len(x),-1)],1)+m.pos; h=h+m.attn(h,h,h,need_weights=False)[0]; return (h+m.mlp(h))[:,2]@Eo.T
def whole(m,Es):
    a=torch.arange(N*N)
    with torch.no_grad(): return fwd(m,*Es,a//N,a%N).argmax(1).numpy()
def fit(m,T,s,j,untied,cap=2000):
    f,val,te,un,g=parts(s); t=T.reshape(-1); torch.manual_seed(s+5+1000*j)
    P=[torch.nn.Parameter(torch.randn(N,128)/128**.5) for _ in range(3 if untied else 1)]; Es=P if untied else P*3     # first matrix equals the registered start
    opt=torch.optim.AdamW(P,lr=1e-3,weight_decay=0.,betas=(.9,.98)); x,y,z=torch.tensor(f//N),torch.tensor(f%N),torch.tensor(t[f]); best=None; curve=[]
    for k in range(1,cap+1):
        loss=F.cross_entropy(fwd(m,*Es,x,y),z); opt.zero_grad(); loss.backward(); opt.step()
        if k%250==0:
            ok=whole(m,Es)==t; v=float(ok[val].mean()); curve.append([k,round(v,4),round(float(ok[un].mean()),4)])
            if best is None or v>best['val']: best=dict(val=v,fit=float(ok[f].mean()),held=float(ok[te].mean()),un=float(ok[un].mean()),step=k); keep=[p.detach().numpy().copy() for p in P]
            if v>=.95: break
    return dict(best,ran=k,curve=curve),keep
def B4(l,s): return ROOT+f'X4b/main/body_{l}_{s}.pt'
def B4a(a,s): return ROOT+f'X4a/main/body_{a}_{s}.pt'

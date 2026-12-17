import json,sys,time,math,numpy as np,torch
from torch.nn import functional as F
from experiments import x2_groups as G,x2_run as X,x4_src as S,x4a_run as A
torch.set_num_threads(1); CAP=2000; N=48; I=np.arange(N)
OUT=sys.argv[1]
def say(**r): print(json.dumps(r),file=open(OUT,'a'),flush=True)
RAW=dict(add=(I[:,None]+I)%N, sub=(I[:,None]-I)%N, neg=-(I[:,None]+I)%N, floormid=(I[:,None]+I)//2)
def perm(s): return np.random.default_rng(s*10).permutation(N)
def tab(k,s):
    p=perm(s); T=np.empty((N,N),int); T[np.ix_(p,p)]=p[RAW[k]]; return T
for s in (4501,4502): assert (tab('add',s)==X.tables(s)['Z48']).all()
LAW=dict(rotor=lambda u,v:(u+v)%1, diff=lambda u,v:(u-v)%1, neg=lambda u,v:(-(u+v))%1)
def source(law,seed):
    old=S.Sensors.compose; S.Sensors.compose=lambda self,u,v:LAW[law](u,v)
    try: q=S.train('rotor',seed,5000,stop=.98); c=S.competence(q,seed)[0]
    finally: S.Sensors.compose=old
    m=G.Net(N)
    with torch.no_grad():
        for a,b in zip(m.body_parameters(),q.net.body_parameters()): a.copy_(b)
    for p in m.parameters(): p.requires_grad_(False)
    return m,c,q.ran
def load(a,b):
    m=G.Net(N); m.load_state_dict(torch.load(f'/Users/overlord/Projects/AXIOM/results/X4a/main/body_{a}_{b}.pt'))
    for p in m.parameters(): p.requires_grad_(False)
    return m
def masks(s):
    i=np.random.default_rng(s+1).permutation(N*N); k=int(.4*N*N); tr=i[:k]; g=np.zeros((N,N),bool); g.flat[tr]=True
    return tr[k//3:],tr[:k//3],(~g&~g.T)
def align(m,T,s,init=None,cells=None):
    fi,va,un=masks(s)
    if cells is not None: fi,va,un=fi[cells.flat[fi]],va[cells.flat[va]],un&cells
    torch.manual_seed(s+5 if init is None else init); E=torch.nn.Parameter(torch.randn(N,128)/128**.5)
    o=torch.optim.AdamW([E],lr=1e-3,weight_decay=0.,betas=(.9,.98)); t=torch.tensor(T); x,y=torch.tensor(fi//N),torch.tensor(fi%N); z=t[x,y]; best=-1
    gx,gy=torch.arange(N*N)//N,torch.arange(N*N)%N
    for k in range(1,CAP+1):
        l=F.cross_entropy(m(x,y,E),z); o.zero_grad(); l.backward(); o.step()
        if k%250==0:
            with torch.no_grad(): P=m(gx,gy,E).argmax(1).numpy().reshape(N,N)
            ok=P==T; v=ok.flat[va].mean()
            if v>best: best=v; r=dict(val=float(v),unm=float(ok[un].mean()),fit=float(ok.flat[fi].mean()),step=k); K=E.detach().numpy().copy()
            if v>=.95: break
    e=K[perm(s)].astype(float); e=e-e.mean(0); p=(abs(np.fft.fft(e,axis=0))**2).sum(1); p/=p[1:].sum()
    f=np.array([p[k]+(p[N-k] if k!=24 else 0) for k in range(1,25)]); j=np.argsort(-f)[:3]
    r['freq']=[(int(a)+1,round(float(f[a]),2)) for a in j]; return r

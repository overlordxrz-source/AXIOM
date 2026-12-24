import torch,sys,time
from hist_copy import Net,P,D
torch.manual_seed(5)
R=[]
for z in torch.load('nets.pt'):
    n=Net(); n.load_state_dict(z['sd']); n.eval(); z['n']=n; R.append(z)
p=torch.arange(P); L=3; g=torch.Generator().manual_seed(9); perm=torch.randperm(P,generator=g)
def state(z,L=3,order=None):
    with torch.no_grad():
        x=z['n'].x(z['cyc'] if order is None else z['cyc'][order])
        return x if L==0 else z['n'].go(x,L)[1][-1]
# native place u: symbol cyc[mu*u]; donor and receiver both read in native places, so the "right renaming" is u -> u
def nat(z,L=3): return state(z,L,(z['mu']*p)%P)
def fitmap(X,Y,kind,lamf=1e-2):
    if kind[0]=='rot':
        U,S,V=torch.linalg.svd(X.T@Y); Q=U@V; return Q*((X@Q*Y).sum()/((X@Q)**2).sum())
    lam=lamf*(X**2).sum()/len(X); G=torch.linalg.solve(X.T@X+lam*torch.eye(X.shape[1]),X.T@Y)
    if kind[0]=='rank':
        U,S,V=torch.linalg.svd(X@G,full_matrices=False); V=V[:kind[1]]; G=G@V.T@V
    return G
def score(H,B,folds=6,kind=('full',),r=1,c=0,lamf=1e-2,detail=False):
    """H: donor states by native place u; stands for receiver native place r*u+c"""
    q=(r*p+c)%P; T=nat(B)[q]; tot=torch.zeros(6); off=[]
    for f in range(folds):
        te=perm[f::folds]; m=torch.ones(P,dtype=torch.bool); m[te]=False
        ma,mb=H[m].mean(0),T[m].mean(0); h=(H[te]-ma)@fitmap(H[m]-ma,T[m]-mb,kind,lamf)+mb
        with torch.no_grad(): o=[B['n'].out(h)]+B['n'].go(h,5)[0]
        inv=torch.empty(P,dtype=torch.long); inv[B['cyc'][(B['mu']*p)%P]]=p
        for i in range(6):
            d=(inv[o[i].argmax(-1)]-(q[te]+L+i))%P; d=torch.where(d>29,d-P,d); tot[i]+=(d==0).sum()/P
            if i: off.append(d)
    a=tot[1:].mean().item()
    return (a,tot,torch.cat(off)) if detail else a
def waves(fs,amp=None):
    F=torch.tensor(fs)[:,None]*p*2*torch.pi/P; X=torch.cat([torch.cos(F),torch.sin(F)]).T
    if amp is not None: a=torch.tensor(amp); X=X*torch.cat([a,a])
    return X
def pad(X): Q=torch.linalg.qr(torch.randn(D,D))[0]; return X@Q[:X.shape[1]]
def mean(l): l=list(l); return sum(l)/len(l)

"""Reviewer's own evaluation. Uses from the project only: network class, kind makers, blind makers, grammar evaluation (kmany)."""
import sys,numpy as np,torch; from scipy import stats
sys.path[:0]=['experiments/x12','experiments/x11','experiments/x14/blind']
from x12 import E,KINDS; import blind; torch.set_num_threads(1)
NAMES=list(KINDS)
G=np.linspace(0,1,200001)
CDF=[stats.beta(1,3.5).cdf(G),stats.beta(6,2).cdf(G),.7*stats.beta(8,22).cdf(G)+.3*stats.beta(30,5).cdf(G)]
def pop(r,n):  # own sampler, through the inverse distribution functions
    return np.stack([.05+.9*np.interp(r.random(n),CDF[j],G) for j in range(3)],1)
def cdf(x): return np.stack([np.interp((x[:,j]-.05)/.9,G,CDF[j]) for j in range(3)],1)
def icdf(u): return np.stack([.05+.9*np.interp(u[:,j],CDF[j],G) for j in range(3)],1)
def tw(x,p,s): u=cdf(x)[:,list(p)]; return icdf(np.where(np.array(s)>0,u,1-u))
def orient(r): return r.permutation(3),r.choice([-1,1],3)
class Sur:
    def __init__(s,f,r,o=None,law=pop):
        s.f,s.o=f,o; R=s.raw(law(r,128)); s.m,s.s=R.mean(0),R.std(0)+1e-6; s.U=s.z(R)
    def raw(s,x):
        if s.o is not None: x=.5+(x[:,s.o[0]]-.5)*s.o[1]
        return s.f(x)
    def z(s,R): return np.clip((R-s.m)/s.s,-5,5).astype(np.float32)
    def __call__(s,x): return s.z(s.raw(x))
def rank(A,B):  # percentile of B[i] among B for A[i]
    d=((A[:,None]-B[None])**2).sum(-1); t=np.diag(d)[:,None]; n=len(A); return 100*((d>t).sum(1)+.5*((d==t).sum(1)-1))/(n-1)
def load(path,cls=E.Phi):
    q=torch.load(path); q=q[0] if isinstance(q,tuple) else q; n=cls(); n.load_state_dict(q); return n.eval()
def phi(net,z,U,k=None):
    with torch.no_grad(): a=[torch.tensor(np.asarray(z,np.float32))[None],torch.tensor(U[:64])[None]]; return net(*a,*([torch.tensor([k])] if k is not None else []))[0].numpy().astype(float)
def ci(v): v=np.asarray(v,float); h=stats.t.ppf(.975,len(v)-1)*stats.sem(v); return f'{v.mean():+.2f} [{v.mean()-h:+.2f},{v.mean()+h:+.2f}] {(v>0).sum()}/{len(v)}'

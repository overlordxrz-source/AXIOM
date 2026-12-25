"""Checker's own program. Right/wrong answers are drawn in two steps (chance per problem and arm, then coin throws), not by the agents' one hidden sum.
world: D shared difficulty, T text fit, su = kinds differ in difficulty (points), spread = SD of a true lead between kinds, dev = which arms carry it."""
import numpy as np, time
from scipy.special import ndtr, ndtri
from scipy.stats import t as T_, wishart
NAMES=['nothing','random','false','far','package','unpaired','dictionary','near']
no,ra,fa,FAR,PA,UN,DI,NE=range(8)
CASE=dict(A=(7,3,0,3,10),B=(7,3,3,3,10),C=(5,2,2,2,10),D=(10,5,5,5,10),E=(0,0,0,0,10),F=(0,0,0,0,5))
def L(c):
    if not isinstance(c,str): return np.array(c,float)/100
    p,f,u,d,n=CASE[c]; return np.array([0,0,0,f,p,u,d,n])/100.
want=lambda c:'stop' if c in('E','F') else 'pass'
W1=dict(D=.6,T=.1,su=0.); W2=dict(D=.7,T=.1,su=.10); WO=dict(D=.63,T=.185,su=0.)       # agent 1, agent 2, size reviewer's split of chance
def dev(kind,s,z):
    """true deviations of 8 arms in each kind, z: (...,9) normals. points/100"""
    if kind=='all': return z[...,:8]*s/2**.5                                    # every pair spreads by s
    if kind=='old': d=np.zeros(z.shape[:-1]+(8,)); d[...,[FAR,PA,DI]]=(s*z[...,8])[...,None]; return d   # old table: three forms move as one block, the rest not at all
    if kind=='block': d=z[...,:8]*s*np.array([.5,.5,.5,.1,.1,.1,.1,.1])**.5; d[...,3:]+=(s*.4**.5*z[...,8])[...,None]; return d
def kindmeans(rng,shape,c,P,A,D,T,su,s=.10,kind='all',near_share=0.):
    z=rng.standard_normal(shape+(9,)); q=.45+L(c)+dev(kind,s,z)+su*rng.standard_normal(shape+(1,)); h=ndtri(np.clip(q,.004,.996))[...,None,:]
    u=rng.standard_normal(shape+(P,8))
    if near_share: u[...,NE]=near_share**.5*rng.standard_normal(shape+(1,))+(1-near_share)**.5*u[...,NE]
    p=ndtr((h+D**.5*rng.standard_normal(shape+(P,1))+T**.5*u)/(1-D-T)**.5)
    return sum((rng.random(p.shape)<p) for _ in range(A)).sum(-2)/(P*A)
def rule(m,V,K,which='new',best='run'):
    """m (R,8) arm means, V (R,8,8) sample covariance over kinds -> 0 pass 1 open 2 stop 3 undecided"""
    cr=T_.ppf(.975,K-1)
    def iv(a,b): d=m[:,a]-m[:,b]; h=cr*np.sqrt(np.maximum(V[:,a,a]+V[:,b,b]-2*V[:,a,b],0)/K); return d-h,d+h
    ab=lambda a,b: iv(a,b)[0]>0
    pk=ab(PA,no)&ab(PA,ra)&ab(PA,fa); fr=ab(FAR,no)&ab(FAR,ra)&ab(FAR,fa)
    if which=='new': ps=fr|(pk&ab(PA,UN)); op=pk&~ps
    if which=='old': ps=pk; op=np.zeros_like(pk)
    B=m[:,:3].argmax(1); ok=np.ones(len(m),bool)
    for a in(PA,FAR,DI):
        bl=np.stack([(iv(a,b)[0]<=0)&(iv(a,b)[1]<.05) for b in(no,ra,fa)],1)
        ok&= bl.all(1) if best=='all' else bl[np.arange(len(m)),B]
    st=~ps&~op&ab(NE,ra)&ok
    return np.where(ps,0,np.where(op,1,np.where(st,2,3)))
V4=['pass','open','stop','undecided']
def direct(seed,R,K,c,P,A,W,which='new',best='run',**k):
    rng=np.random.default_rng(seed); n=np.zeros(4); done=0; b=max(1,int(4e6/(K*P*8)))
    while done<R:
        r=min(b,R-done); Y=kindmeans(rng,(r,K),c,P,A,**W,**k); m=Y.mean(1); X=Y-m[:,None]; V=np.einsum('rka,rkb->rab',X,X)/(K-1)
        n+=np.bincount(rule(m,V,K,which,best),minlength=4); done+=r
    return n/R
def moments(c,P,A,W,N=150000,seed=1,**k):
    rng=np.random.default_rng(seed); S=np.zeros((8,8)); M=np.zeros(8); q=5
    for _ in range(q): Y=kindmeans(rng,(N//q,),c,P,A,**W,**k); M+=Y.mean(0)/q; S+=np.cov(Y.T)/q
    return M,S
def bell(mu,S,K,R=8000,seed=2,**k):
    rng=np.random.default_rng([seed,K]); m=rng.multivariate_normal(mu,S/K,R,method='cholesky'); V=wishart.rvs(K-1,S/(K-1),size=R,random_state=rng)
    return np.bincount(rule(m,V,K,**k),minlength=4)/R
def need(c,P,A,W,target=.8,w=None,R=8000,mom=None,rk={},**k):
    mu,S=mom or moments(c,P,A,W,**k); mu=.45+L(c) if mom is None else mu; i=V4.index(w or want(c)); lo,hi=10,30000
    while hi/lo>1.02 and hi-lo>1:
        mid=int((lo*hi)**.5+.5); mid=min(max(mid,lo+1),hi-1)
        if bell(mu,S,mid,R,**rk)[i]>=target: hi=mid
        else: lo=mid
    ks=np.unique((hi*np.exp(np.linspace(-.2,.2,9))).astype(int)); p=np.array([bell(mu,S,int(x),R,seed=3,**rk)[i] for x in ks]); f=np.polyfit(np.log(ks/hi),ndtri(np.clip(p,.01,.99)),1)
    return int(np.ceil(hi*np.exp((ndtri(target)-f[1])/f[0])))

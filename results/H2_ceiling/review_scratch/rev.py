"""Reviewer's own posterior, scoring, rivals. Only the episode generator and law list are imported from the repo."""
import itertools, numpy as np
from math import comb
from experiments.ax14_h2 import generate
def ev(d): return (d['z']+d['u'])/2, d['sigma'][:,0]**2/2      # y, s
def logk(y,s,m):   # log of sign-averaged likelihood ratio vs beta=0
    q=np.abs(y*m)/s[:,None]; return q+np.log1p(np.exp(-2*q))-np.log(2)-m*m/(2*s[:,None])
def told(d,law):
    """DP over subsets of slots: law item i is assigned to a slot. Log domain. Returns mean, log evidence."""
    y,s=ev(d); n=len(y); lk=np.stack([logk(y,s,m) for m in law],2); E=np.stack([m*np.tanh(y*m/s[:,None]) for m in law],2)
    F=np.full((256,n),-np.inf); F[0]=0; B=np.full((256,n),-np.inf); B[0]=0   # B: items from the end
    for S in range(1,256):
        i=bin(S).count('1')
        sl=[j for j in range(8) if S>>j&1]
        F[S]=np.logaddexp.reduce([F[S^(1<<j)]+lk[:,j,i-1] for j in sl]); B[S]=np.logaddexp.reduce([B[S^(1<<j)]+lk[:,j,8-i] for j in sl])
    Z=F[255]; mean=np.zeros_like(y)
    for S in range(255):
        i=bin(S).count('1')
        for j in range(8):
            if not S>>j&1: mean[:,j]+=np.exp(F[S]+lk[:,j,i]+B[255^S^(1<<j)]-Z)*E[:,j,i]
    from math import factorial
    return mean,Z-np.log(factorial(8))
LV=[round(.1*i,1) for i in range(16)]
def broad(d,mems=(0,16,64),levels=LV):
    """856 laws, via elementary symmetric polynomials; returns dict m->posterior mean."""
    y,s=ev(d); n=len(y); lk={a:logk(y,s,a) for a in levels}; E={a:a*np.tanh(y*a/s[:,None]) for a in levels}; items=[]
    for a,b in itertools.combinations(levels,2):
        c=np.maximum(lk[a],lk[b]); A=np.exp(lk[a]-c); B=np.exp(lk[b]-c)
        P=[np.eye(1,9)[0][:,None]*np.ones(n)]
        def mulp(p,j): q=p*B[:,j]; q[1:]+=p[:-1]*A[:,j]; return q
        for j in range(8): P.append(mulp(P[-1],j))
        R=[None]*9; R[8]=P[0]
        for j in range(7,-1,-1): R[j]=mulp(R[j+1],j)
        Z=np.maximum(P[8],1e-290)   # floor: only hopeless laws get here (checked: told/broad recount on the 16 laws never did)
        wa=np.zeros((9,8,n))  # P(slot j = a | k of a)
        for j in range(8):
            for k in range(1,8): wa[k,j]=A[:,j]*sum(P[j][t]*R[j+1][k-1-t] for t in range(k))/Z[k]
        for k in range(1,8):
            w=wa[k].T; items.append((np.log(Z[k])+c.sum(1)-np.log(comb(8,k)), (w*E[a]+(1-w)*E[b]).astype(np.float32)))
    for a in levels: items.append((lk[a].sum(1),E[a].astype(np.float32)))
    L=np.array([x[0] for x in items]); out={}
    for m in mems:
        w=win_sum(L,m); w=np.exp(w-w.max(0)); w/=w.sum(0); o=np.zeros_like(y)
        for a,x in zip(w,items): o+=a[:,None]*x[1]
        out[m]=o
    return out
def win_sum(x,m):  # sum over episode and the m before, circular, last axis
    if m==0: return x.copy()
    c=np.cumsum(np.concatenate([x[...,-m:],x],-1),-1); r=c[...,m:].copy(); r[...,1:]-=c[...,:-m-1]; return r
def act(z,beta,mean):
    s=z*z-2*z*mean; a=s.argmax(1); i=np.arange(len(z)); ok=s[i,a]>0; t=z[i,a]**2-2*z[i,a]*beta[i,a]; return np.where(ok,t,0.)
def scale(d,m): y,s=ev(d); t=np.maximum(win_sum((d['z']*d['u']).mean(1),m)/(m+1),0)[:,None]; return t/(t+s[:,None])*y
def scaleML(d,m):
    """one number (Gaussian variance t), same 17 episodes, sufficient stat y, maximum likelihood on a 40-point grid -> posterior average"""
    y,s=ev(d); g=np.linspace(0,2.5,51)**1.0; L=np.array([(-.5*np.log(t+s)*8-.5*(y*y).sum(1)/(t+s)) for t in g]); w=win_sum(L,m); w=np.exp(w-w.max(0)); w/=w.sum(0)
    return sum(a[:,None]*(t/(t+s[:,None])) for a,t in zip(w,g))*y
def twonum(d,m,stat='y'):
    """two averages -> size a and share p of filled slots; closed-form posterior mean p-spike/(+-a). stat zu: same raw ingredients as scale"""
    y,s=ev(d); S=s[:,None]
    if stat=='y': e2=(y*y-S).mean(1); e4=(y**4-6*S*y*y+3*S*S).mean(1)
    else: zu=d['z']*d['u']; v=2*S; e2=zu.mean(1); e4=(zu**2-2*v*zu-v*v).mean(1)
    m2=np.maximum(win_sum(e2,m)/(m+1),1e-6); m4=np.maximum(win_sum(e4,m)/(m+1),1e-9); a2=np.clip(m4/m2,m2,4.); p=np.clip(m2/a2,1e-6,1-1e-6); a=np.sqrt(a2)[:,None]; p=p[:,None]
    lo=np.abs(y)*a/S; lk=lo+np.log1p(np.exp(-2*lo))-np.log(2)-a*a/(2*S); po=1/(1+(1-p)/p*np.exp(-lk)); return po*a*np.tanh(y*a/S)
def gridEB(d,m,top=2.0,step=.1,iters=40,alpha=.0):
    """free-shape prior on |beta| (iid slots), EM on the window's slots. alpha = extra pseudo-count per grid point"""
    y,s=ev(d); g=np.arange(0,top+1e-9,step); n=len(y); lk=np.stack([logk(y,s,a) for a in g],2); K=np.exp(lk-lk.max(2,keepdims=True)); w=np.full((n,len(g)),1/len(g))
    idx=(np.arange(n)[:,None]-np.arange(m+1))%n; KK=K[idx].reshape(n,-1,len(g)).astype(np.float32); w=w.astype(np.float32)
    for _ in range(iters):
        den=np.einsum('nik,nk->ni',KK,w); w=w*np.einsum('nik,ni->nk',KK,1/den)+alpha; w/=w.sum(1,keepdims=True)
    r=K*w[:,None,:]; r/=r.sum(2,keepdims=True); return sum(r[:,:,i]*(a*np.tanh(y*a/s[:,None])) for i,a in enumerate(g))
def st(x): m=x.mean(); e=x.std(ddof=1)/len(x)**.5; return m,m-1.96*e
def stb(x,b=128): q=x[:len(x)//b*b].reshape(-1,b).mean(1); m=x.mean(); return m,m-2.04*q.std(ddof=1)/len(q)**.5
def win(x,t=.01): m,l=st(x); return m>=t and l>0

def spikegrid(d,m,slab='point'):
    """two numbers (size a, filled share p), iid slots, Bayes average over a small grid using the window; slab 'gauss': filled slots N(0,a^2)"""
    y,s=ev(d); S=s[:,None]; L=[];M=[]
    for a in (np.arange(1,16)*.1 if slab=='point' else np.arange(1,11)*.2):
        if slab=='point': lk=logk(y,s,a); mu=a*np.tanh(y*a/S)
        else: t=a*a; lk=-.5*np.log((t+S)/S)+.5*y*y*(1/S-1/(t+S)); mu=t/(t+S)*y
        for p in np.arange(1,9)/8-1e-9:
            x=np.logaddexp(np.log(1-p),np.log(p)+lk); L.append(x.sum(1)); M.append(p*np.exp(lk-x)*mu)
    w=win_sum(np.array(L),m); w=np.exp(w-w.max(0)); w/=w.sum(0); return sum(a[:,None]*b for a,b in zip(w,M))

# own solver: arrays indexed by the grid positions of the read values. No import from the repo.
import numpy as np, itertools as it
from math import comb
EPS=1e-11
def tri(S,g):  # validity (sorted) mask
    m=len(g); ok=np.ones((m,)*len(S),bool); ix=np.indices(ok.shape,sparse=True)
    for a in range(len(S)-1): ok&= ix[a]<=ix[a+1]
    return ok
def runs(S,n):
    """unread runs as (positions, index in S of left neighbour or None, right)"""
    out=[];p=[-1]+list(S)+[n]
    for a in range(len(p)-1):
        r=list(range(p[a]+1,p[a+1]))
        if r: out.append((r,a-1 if a>0 else None,a if a<len(S) else None))
    return out
def ends(S,g,l,r):
    k=len(S);sh=lambda a:g.reshape([-1 if b==a else 1 for b in range(k)])
    return (sh(l) if l is not None else np.zeros((1,)*k)),(sh(r) if r is not None else np.ones((1,)*k))
def cval(w):  # no-information value of a run of weights w on [0,1], by dense+crossing sup over t
    P=np.concatenate([[0],np.cumsum(w)]);T=P[-1]
    t=np.array([p/(p+T-q) for p in P for q in P if p+T-q>0]+list(np.linspace(0,1,2001)))
    return np.max(np.min(np.maximum(P[:,None]*(1-t),(T-P[:,None])*t),0))
def leaf(kind,lam,S,g,tau=None):
    n=len(lam);m=len(g);A=np.zeros((m,)*len(S))
    for r,l,h in runs(S,n):
        w=np.array([lam[i] for i in r]);lo,hi=ends(S,g,l,h);d=hi-lo
        if kind=='ins': A=np.maximum(A,cval(w)*d)
        elif kind=='rec': A=np.maximum(A,w.max()*d/2)
        elif kind=='sum': A=A+w.sum()*d/2
        elif kind=='mix': A=np.maximum(A,w.sum()*d/4)
        elif kind=='tau':
            P=np.concatenate([[0],np.cumsum(w)]);T=P[-1]
            c=np.min([np.maximum(p*(hi-tau),(T-p)*(tau-lo)) for p in P],0); A=np.maximum(A,np.where((lo<tau)&(tau<hi),c,0))
    return np.where(tri(S,g),A,-np.inf)
class Game:
    def __init__(s,kind,lam,K,g,tau=None):
        s.n,s.K,s.g=len(lam),K,np.array(g,float);s.V={};s.Q={}
        for S in it.combinations(range(s.n),K): s.V[S]=leaf(kind,lam,S,s.g,tau)
        for k in range(K-1,-1,-1):
            for S in it.combinations(range(s.n),k):
                for i in set(range(s.n))-set(S):
                    U=tuple(sorted(S+(i,)));s.Q[S,i]=s.V[U].max(axis=U.index(i))
                s.V[S]=np.min([s.Q[S,i] for i in range(s.n) if i not in S],0)
        s.v=float(s.V[()])
    def first(s): return [i+1 for i in range(s.n) if s.Q[(),i]<=s.v+EPS]
def copy(old,new,pick,strict=False):
    """strict: only methods that are best in EVERY state of the old game"""
    C={S:new.V[S] for S in it.combinations(range(old.n),old.K)}
    for k in range(old.K-1,-1,-1):
        for S in it.combinations(range(old.n),k):
            L=[]
            for i in set(range(old.n))-set(S):
                U=tuple(sorted(S+(i,)));q=C[U].max(axis=U.index(i))
                ok=old.Q[S,i]<=((old.V[S] if strict else old.v)+EPS)
                L.append(np.where(ok,q,np.inf if pick is np.min else -np.inf))
            C[S]=pick(L,0)
    return float(C[()])/new.v
def opening(old,new): 
    r=[float(new.Q[(),i-1])/new.v for i in old.first()];return min(r),max(r)
half=lambda n:[2.0**-(i+2) for i in range(n)]
geo=lambda n,q:[.25*q**i for i in range(n)]

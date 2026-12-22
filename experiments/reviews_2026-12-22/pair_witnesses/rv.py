"""Reviewer's own evaluator. Exact in t: between neighbouring price levels every loss is linear in t, so sup_t min_j max is attained at an end or a crossing."""
import numpy as np, itertools
def grid(n,g): return np.array([x for x in itertools.product(range(g),repeat=n) if all(x[i]<=x[i+1] for i in range(n-1))])
def cost(a,lam,t):  # paper's definition, literally
    n=len(a); return np.array([sum(lam[i]*max(a[i]-t,0) for i in range(j))+sum(lam[i]*max(t-a[i],0) for i in range(j,n)) for j in range(n+1)])
def costs(X,lam,t): # X lists x n, t scalar
    p=np.maximum(X-t,0)*lam; q=np.maximum(t-X,0)*lam; z=np.zeros((len(X),1))
    return np.concatenate([z,p.cumsum(1)],1)+q.sum(1,keepdims=True)-np.concatenate([z,q.cumsum(1)],1)
def pairs(N): return np.triu_indices(N)
def dpairs(X,lam,levels):
    """exact d(a,b) for all i<=j; X real prices, levels sorted breakpoints incl. 0 and 1"""
    I,J=pairs(len(X)); C=np.stack([costs(X,lam,t) for t in levels],1) # N x T x (n+1)
    s=C.shape[2]; best=np.zeros(len(I)); ii,jj=np.triu_indices(2*s,1)
    for k in range(len(levels)-1):
        v0=np.concatenate([C[I,k],C[J,k]],1); v1=np.concatenate([C[I,k+1],C[J,k+1]],1); sl=v1-v0
        num=v0[:,jj]-v0[:,ii]; den=sl[:,ii]-sl[:,jj]
        with np.errstate(all='ignore'): u=np.where(np.abs(den)>1e-14,num/den,0.)
        u=np.clip(np.concatenate([u,np.ones((len(I),1))],1),0,1)
        V=v0[:,None,:]+u[:,:,None]*sl[:,None,:]; best=np.maximum(best,np.maximum(V[...,:s],V[...,s:]).min(2).max(1))
    return best
def policies(n,g): return [(q,p) for q in range(n) for p in itertools.product([k for k in range(n) if k!=q],repeat=g)]
def surv(G,g,POL):
    """policy x pair: same transcript?"""
    I,J=pairs(len(G)); out=np.zeros((len(POL),len(I)),bool); eq=G[I]==G[J]
    for z,(q,p) in enumerate(POL): k=np.array(p)[G[I,q]]; out[z]=eq[:,q]&eq[np.arange(len(I)),k]
    return out
def codes(G,g):
    I,J=pairs(len(G)); n=G.shape[1]; s=np.where(G[I]==G[J],G[I],g); return s,(s*(g+1)**np.arange(n)).sum(1)

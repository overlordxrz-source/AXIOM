from own import *; from itertools import combinations_with_replacement as cwr, combinations
# average yardstick by plain enumeration of all lists; unnormalised sums
def avggame(n,K,m,lam,thr=None):
    L=np.array(list(cwr(range(m+1),n)));A=L/m;lam=np.array(lam);T=np.array([(2*q+1)/(2*m) for q in range(m)]) if thr is None else np.array(thr)
    up=np.maximum(0,A[:,None,:]-T[None,:,None])*lam;dn=np.maximum(0,T[None,:,None]-A[:,None,:])*lam
    cost=np.stack([up[:,:,:j].sum(2)+dn[:,:,j:].sum(2) for j in range(n+1)],2) # list,t,j
    N=len(L);leafs={}
    for S in combinations(range(n),K):
        key=np.zeros(N,int)
        for i in S:key=key*(m+1)+L[:,i]
        acc=np.zeros(((m+1)**K,len(T),n+1));np.add.at(acc,key,cost);leafs[S]=acc
    return leafs,N*len(T)
def solve(n,K,m,leafV):
    V=dict(leafV);Q={}
    for k in range(K-1,-1,-1):
        for S in combinations(range(n),k):
            for i in set(range(n))-set(S):
                U=tuple(sorted(S+(i,)));Q[S,i]=V[U].sum(axis=U.index(i))
            V[S]=np.min([Q[S,i] for i in range(n) if i not in S],0)
    return V,Q
def carryavg(old,V1,n,K,pick):
    C={S:V1[S] for S in combinations(range(n),K)}
    for k in range(K-1,-1,-1):
        for S in combinations(range(n),k):
            R=[]
            for i in set(range(n))-set(S):
                U=tuple(sorted(S+(i,)));q=C[U].sum(axis=U.index(i));R.append(np.where(old.Q[S,i]<=old.v+EPS,q,np.inf if pick is np.min else -np.inf))
            C[S]=pick(R,0)
    return float(C[()])
def oldslot(n,S,g,T,lam):
    """slot the worst-case-best insertion method names, for every state and threshold (lowest best slot)"""
    m=len(g);sh=(m,)*len(S);out=np.zeros(sh+(len(T),),int);G=np.meshgrid(*[g]*len(S),indexing='ij')
    lo=np.stack([G[max([a for a in range(len(S)) if S[a]<i],default=-1)] if any(s<i for s in S) else np.zeros(sh) for i in range(n)]);hi=np.stack([G[min(a for a in range(len(S)) if S[a]>i)] if any(s>i for s in S) else np.ones(sh) for i in range(n)])
    for a,s in enumerate(S): lo[s]=hi[s]=G[a]
    for ti,t in enumerate(T):
        # worst case of slot j over sorted completions: step vectors run by run -> brute over break point r (first r entries low, rest high)
        c=[]
        for j in range(n+1):
            w=np.zeros(sh)
            for r in range(n+1):
                a=np.where((np.arange(n)<r).reshape((n,)+(1,)*len(S)),lo,hi); lw=np.array(lam).reshape((n,)+(1,)*len(S))
                w=np.maximum(w,(lw[:j]*np.maximum(0,a[:j]-t)).sum(0)+(lw[j:]*np.maximum(0,t-a[j:])).sum(0))
            c.append(w)
        c=np.array(c);out[...,ti]=np.argmax(c<=c.min(0)+1e-12,0)
    return out
if __name__=='__main__':
    for n,K,m in ((4,2,8),(4,2,13),(4,2,16),(4,2,20),(4,1,12),(4,3,8),(4,3,12),(5,2,10),(5,3,8),(3,1,16)):
        lam=half(n);lf,cnt=avggame(n,K,m,lam);T=np.array([(2*q+1)/(2*m) for q in range(m)])
        V,Q=solve(n,K,m,{S:a.min(2).sum(1).reshape((m+1,)*K) for S,a in lf.items()});g=np.linspace(0,1,m+1);old=Game('ins',lam,K,g);v=float(V[()])
        s=f'average n={n} K={K} grid {m+1}: base first {old.first()} | avg first {[i+1 for i in range(n) if Q[(),i]<=v+1e-9]} v={v/cnt:.6f} by first query {["%.4f"%(float(Q[(),i])/v) for i in range(n)]} copy {carryavg(old,V,n,K,np.min)/v:.4f}-{carryavg(old,V,n,K,np.max)/v:.4f}'
        if n==4 and K==2:
            V2={}
            for S,a in lf.items():
                sl=oldslot(n,S,g,T,lam).reshape(-1,len(T));V2[S]=np.take_along_axis(a,sl[:,:,None],2)[:,:,0].sum(1).reshape((m+1,)*K)
            s+=f' | also OLD SLOT RULE kept: {carryavg(old,V2,n,K,np.min)/v:.4f}-{carryavg(old,V2,n,K,np.max)/v:.4f}'
        print(s,flush=True)

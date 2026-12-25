"""How many numbers does a map with k winners show?  Counted by linear algebra: which changes of the cost table leave every VISIBLE border where it is?
Numbers shown = 3k - (free directions) - 2 (units).  Claim of SAME_MAP: 3(k-2).  Reviewer's formula: 3(k-2) + 1 - c, c = pieces of the border net."""
import numpy as np, itertools, collections
R=np.random.default_rng(5); G=np.array([(a,b,60-a-b) for a in range(1,59) for b in range(1,60-a)])/60.; P=np.exp(9*(G-1/3)); 
def net(C):
    k=len(C); E=set(); Tr=set()
    for i,j in itertools.combinations(range(k),2):
        d=C[i]-C[j]; pts=[]
        for s in range(3):
            t=(s+1)%3
            if d[s]*d[t]<0: p=np.zeros(3); p[s],p[t]=abs(d[t]),abs(d[s]); pts.append(p/p.sum())
        if len(pts)!=2: continue
        lo,hi=0.,1.                                      # part of the border line i=j on which no third method is cheaper
        for m in range(k):
            if m in(i,j): continue
            x,y=pts[0]@(C[m]-C[i]),pts[1]@(C[m]-C[i])
            if x<0 and y<0: lo,hi=1.,0.; break
            if x<0: lo=max(lo,x/(x-y))
            elif y<0: hi=min(hi,x/(x-y))
        if hi-lo>1e-9: E.add((i,j))
    for t in itertools.combinations(range(k),3):
        i,j,m=t; p=np.cross(C[i]-C[j],C[j]-C[m])
        if (p>0).all() or (p<0).all():
            p=np.abs(p); b=C@p
            if b[i]<=b.min()+1e-9*abs(b[i]): Tr.add(t)
    par={e:e for e in E}
    def f(e):
        while par[e]!=e: e=par[e]
        return e
    for t in Tr:
        e=[x for x in itertools.combinations(t,2) if x in par]
        for x in e[1:]: par[f(x)]=f(e[0])
    return E,Tr,len({f(e) for e in E})
def winners(C): return len(set((P@C.T).argmin(1)))==len(C)
for k in (2,3,4,5):
    seen=collections.Counter(); bad=0; tries=0
    while sum(seen.values())<100:
        C=np.exp(R.normal(size=(k,3))); tries+=1
        if not winners(C): continue
        E,Tr,c=net(C); rows=[]
        for i,j in E:
            d=C[i]-C[j]; X=np.array([[0,-d[2],d[1]],[d[2],0,-d[0]],[-d[1],d[0],0]])
            r=np.zeros((3,3*k)); r[:,3*i:3*i+3]=X; r[:,3*j:3*j+3]=-X; rows.append(r/np.linalg.norm(d))
        free=3*k-np.linalg.matrix_rank(np.vstack(rows),tol=1e-7); shown=3*k-free-2
        seen[(c,shown)]+=1; bad+= shown!=3*(k-2)+1-c
    print(k,'winners | claim 3(k-2) =',3*(k-2),'| (pieces of the net, numbers shown): how many of 100 random tables',dict(sorted(seen.items())),'| formula 3(k-2)+1-c wrong in',bad)

"""BORDERS: how often do maps of cheapest strategies agree by chance?  Rules: research/designs/BORDERS.md.  python3 experiments/borders.py"""
import numpy as np, itertools as I, collections
E=1e-9
def seg(C,a,b):
    """winners along the price segment a -> b, exactly: walk from border to border"""
    x,y=C@a,C@b; t=0.; cur=min(range(len(C)),key=lambda i:(x[i],y[i])); out=[cur]
    while True:
        best=None
        for j in range(len(C)):
            d=(y[cur]-x[cur])-(y[j]-x[j])
            if j!=cur and d>E:
                s=(x[j]-x[cur])/d
                if s>=t-E and s<1-E and (best is None or (s,y[j])<best[:2]): best=(s,y[j],j)
        if best is None: return out
        t,_,cur=best; out.append(cur)
def touch(C,i,j):
    """do regions i and j share a border of positive length?"""
    d=C[i]-C[j]; pts=[]
    for a,b in I.combinations(range(3),2):
        if d[a]*d[b]<0: p=np.zeros(3); p[a]=-d[b]/(d[a]-d[b]); p[b]=1-p[a]; pts.append(p)
    if len(pts)<2: return False
    lo,hi=0.,1.; u,v=(C-C[i])@pts[0],(C-C[i])@pts[1]
    for k in range(len(C)):
        if k in(i,j): continue
        s=v[k]-u[k]
        if abs(s)<1e-15:
            if u[k]<0: return False
        elif s>0: lo=max(lo,-u[k]/s)
        else: hi=min(hi,-u[k]/s)
    return hi-lo>E
def shape(C):
    n=len(C); ed=[(i,j) for i,j in I.combinations(range(n),2) if touch(C,i,j)]; e=np.eye(3); side={(a,b):seg(C,e[a],e[b]) for a,b in I.permutations(range(3),2)}
    W=sorted({x for q in ed for x in q}|{x for s in side.values() for x in s}); best=None
    for r in I.permutations(range(3)):
        S=[side[r[0],r[1]],side[r[1],r[2]],side[r[2],r[0]]]; name={}
        for s in S:
            for x in s: name.setdefault(x,len(name))
        inner=[w for w in W if w not in name]
        for q in I.permutations(inner):
            m=dict(name); [m.setdefault(x,len(m)) for x in q]
            k=(tuple(tuple(m[x] for x in s) for s in S),tuple(sorted(tuple(sorted((m[a],m[b]))) for a,b in ed)))
            if best is None or k<best: best=k
    return len(W),best
if __name__=='__main__':
    r=np.random.default_rng(1)
    # positive control: renamed and rescaled tables must agree; negative: a grid must show the same winners
    ok=0; g=np.array([(a,b,300-a-b) for a in range(301) for b in range(301-a)])/300; miss=extra=0
    for _ in range(300):
        C=np.exp(r.normal(size=(6,3))); n,s=shape(C); D=C[r.permutation(6)][:,r.permutation(3)]*np.exp(r.normal(size=3)); ok+=shape(D)==(n,s); w=len(set((g@C.T).argmin(1))); miss+=w>n; extra+=w<n
    print('control: same table renamed and in other units has the same shape: %d of 300 | grid of 45,451 prices finds more winners than the exact method: %d, fewer (tiny regions): %d'%(ok,miss,extra))
    T=collections.defaultdict(collections.Counter)
    for k in (2,3,4,6,9,14,25):
        for _ in range(4000): n,s=shape(np.exp(r.normal(size=(k,3)))); T[n][s]+=1
    for n in sorted(T):
        c=np.array(list(T[n].values())); N=c.sum()
        if N>200: print('%d winners: tables %5d, different shapes %4d, commonest %.3f, two unrelated tables agree %.4f'%(n,N,len(c),c.max()/N,(c*(c-1)).sum()/(N*(N-1))))

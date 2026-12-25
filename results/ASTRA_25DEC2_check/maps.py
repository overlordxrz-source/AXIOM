"""Own exact method for maps of cheapest methods (section C).  Not clipping (author) and not half-plane vertices per method (Astra):
all crossing points of all border lines and sides are listed once, in whole numbers; at each one the set of cheapest methods is read off.  Every corner of every region is such a point.
python3 maps.py theorem | compare N | astra"""
import sys,math,random,itertools as it
from fractions import Fraction as F
from functools import reduce
def ints(M):   # one common factor for the whole table: changes neither winners nor relative losses
    M=[[F(x) for x in r] for r in M]; m=reduce(lambda a,b:a*b//math.gcd(a,b),[x.denominator for r in M for x in r],1); return [tuple(int(x*m) for x in r) for r in M]
def prim(v): g=math.gcd(*v); return tuple(x//g for x in v) if g else tuple(v)
dot=lambda a,b:a[0]*b[0]+a[1]*b[1]+a[2]*b[2]; cross=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def points(M,extra=()):
    L={prim(tuple(a-b for a,b in zip(x,y))) for x,y in it.combinations(M,2)}|{(1,0,0),(0,1,0),(0,0,1)}|set(map(prim,extra)); L.discard((0,0,0)); P=set()
    for a,b in it.combinations(L,2):
        p=prim(cross(a,b))
        if p==(0,0,0): continue
        if max(p)<=0: p=tuple(-x for x in p)
        if min(p)>=0 and all(dot(e,p)<=0 for e in extra): P.add(p)
    return P
def win(M,p): c=[dot(r,p) for r in M]; m=min(c); return frozenset(i for i,x in enumerate(c) if x==m)
def table(M,extra=()): return {p:win(M,p) for p in points(M,extra)}
def same(A,B):
    a,b=table(A),table(B); return all(w<=win(B,p) for p,w in a.items()) and all(w<=win(A,p) for p,w in b.items())
def loss(A,B,extra=()):
    best=(F(-1),None,None)
    for p,w in table(B,extra).items():
        c=[dot(r,p) for r in A]; m=min(c)
        for i in w:
            v=F(c[i],m)-1
            if v>best[0]: best=(v,i,p)
    return best
def hexa(m): m=F(m); r=[]; [r.append(tuple(ints([[1 if k==i else -m if k==j else 0 for k in range(3)]])[0])) for i in range(3) for j in range(3) if i!=j]; return r
def signature(M,t):   # neighbours along a stretch (two different common points) and the direction of their cost difference
    s={}
    for i,j in it.combinations(range(len(M)),2):
        if sum(i in w and j in w for w in t.values())>=2: s[i,j]=prim(tuple(a-b for a,b in zip(M[i],M[j])))
    return tuple(sorted(s.items()))
def extreme(M,t):   # region of each method as its set of listed points is not canonical (points inside sides), so keep only corners
    out=[]
    for i in range(len(M)):
        P=[p for p,w in t.items() if i in w]; Q=[(F(p[0],sum(p)),F(p[1],sum(p))) for p in P]; keep=[]
        for a in Q:
            o=[b for b in Q if b!=a]; inner=any((b[0]-a[0])*(c[1]-a[1])==(b[1]-a[1])*(c[0]-a[0]) and (b[0]-a[0])*(c[0]-a[0])+(b[1]-a[1])*(c[1]-a[1])<0 for b,c in it.combinations(o,2))
            if not inner: keep.append(a)
        out.append(tuple(sorted(keep)))
    return tuple(out)
def dim(P): return -1 if not P else 0 if len(P)==1 else 1 if len(P)==2 else 2
if __name__=='__main__':
    if sys.argv[1]=='theorem':
        from collections import defaultdict
        rng=random.Random(3)
        def run(name,tabs):
            cl={'every method wins on an open region':[],'every method wins at least on a stretch':[],'every method wins somewhere (single points allowed)':[],'no condition':[]}
            for M in tabs:
                t=table(M); e=extreme(M,t); d=min(map(dim,e)); r=(e,signature(M,t))
                for k,b in zip(cl,(d==2,d>=1,d>=0,True)):
                    if b: cl[k].append(r)
            for k,v in cl.items():
                a=defaultdict(set); b=defaultdict(set)
                for e,s in v: a[e].add(s); b[s].add(e)
                print('%s | %-52s tables %6d, maps %6d | same map but criterion says no: %d | criterion says yes but another map: %d'%(name,k,len(v),len(a),sum(len(x)>1 for x in a.values()),sum(len(x)>1 for x in b.values())))
        rows=list(it.product(range(3),repeat=3)); run('all 3 x 3 tables with costs 0 to 2',it.product(rows,repeat=3))
        run('40,000 random 4 x 3 tables, costs 0 to 3',[tuple(tuple(rng.randint(0,3) for _ in range(3)) for _ in range(4)) for _ in range(40000)])
        # planted: difference vectors along a chain of neighbours stretched freely; and four regions meeting in one point
        X=[(4,4,8),(8,4,4),(4,8,4),(6,6,6)]
        A=[(1,2,3),(3,2,1),(2,1,3),(2,3,1)]; print('four regions in one point:',{p:sorted(w) for p,w in table(A).items() if len(w)==4},'neighbours',[k for k,_ in signature(A,table(A))])
        d=lambda i,j:tuple(a-b for a,b in zip(A[i],A[j])); al,be=3,1      # 0-2 and 3-1 stretched by al, 2-1 and 0-3 by be
        B0=(20,20,20); B2=tuple(b-al*x for b,x in zip(B0,d(0,2))); B1=tuple(b-be*x for b,x in zip(B2,d(2,1))); B3=tuple(b-be*x for b,x in zip(B0,d(0,3))); B=[B0,B1,B2,B3]; print('  second table',B,'same map',same(A,B),'| opposite pair 0,1: difference',d(0,1),'against',tuple(a-b for a,b in zip(B0,B1)),'(not proportional, share only the point)')
    elif sys.argv[1]=='compare':
        import re,numpy as np
        src=open('experiments/astra_25dec2/exact_loss.py').read(); a=src.index('T0=['); b=src.index('def fit('); N={'F':F,'np':np}; exec(src[a:b],N)   # only the functions, nothing runs
        n=int(sys.argv[2]); rng=random.Random(11); R=np.random.default_rng(11); bad=[0,0,0]; cnt={}; ties=0
        def tab(kind,k):
            if kind=='small whole numbers': return [tuple(rng.randint(1,5) for _ in range(3)) for _ in range(k)]
            if kind=='with a double row and a method that only ties': x=[tuple(rng.randint(1,6) for _ in range(3)) for _ in range(k-2)]; y=x[0] if k<4 else x[1]; return x+[x[0],tuple(F(2*p+q,3) for p,q in zip(x[0],y))]
            Z=R.normal(size=(k,3)); Z=Z-Z.mean(1,keepdims=True) if kind=='trade' else Z; C=np.exp({'spread1':1,'spread3':3,'trade':2}[kind]*Z); return [tuple(F(float(v)) for v in r) for r in C/np.exp(np.log(C).mean(0))]
        for kind in('small whole numbers','with a double row and a method that only ties','spread1','spread3','trade'):
            for t in range(n):
                k=rng.choice((3,4,5)); A,B=tab(kind,k),tab(kind,k)
                if t%4==0: f=rng.randint(2,9); c=[rng.randint(0,3) for _ in range(3)]; B=[tuple(f*x+y for x,y in zip(r,c)) for r in A]     # planted: same map
                Ai,Bi=ints(A),ints(B); m=loss(Ai,Bi); v=N['loss'](A,B); bad[0]+=m[0]!=v[0]; s=same(Ai,Bi); bad[1]+=s!=N['same'](A,B); cnt[kind,s]=cnt.get((kind,s),0)+1
                W=rng.choice((8,12,16)); q=F(float(np.exp(W/2))); bad[2]+=loss(Ai,Bi,hexa(q))[0]!=N['loss'](A,B,N['inside'](W))[0]
        print('pairs',5*n,'| exact_loss.py against own method, different results: largest loss',bad[0],', same map yes/no',bad[1],', loss inside the hexagon',bad[2]); print(' pairs by kind and same map:',cnt)
        A=[(0,4,4),(1,2,3),(5,0,5)]; B=[(0,8,8),(3,2,5),(7,0,7)]
        try: print(N['loss'](A,B))
        except Exception as e: print("exact_loss.loss on Astra's first pair (costs of zero):",type(e).__name__)

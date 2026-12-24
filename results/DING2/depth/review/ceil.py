# own code: groups built from matrices/own composition, multisets enumerated with multiplicities (not sorting all 60^k)
import itertools,math,random
from collections import Counter,defaultdict
def par(p): 
    s=0;seen=set()
    for i in range(len(p)):
        if i not in seen:
            j=i;l=0
            while j not in seen: seen.add(j);j=p[j];l+=1
            s+=l-1
    return s%2
def A(n): return [p for p in itertools.permutations(range(n)) if par(p)==0]
def grp(name):
    if name=='A5':
        G=A(5); mul=lambda a,b:tuple(b[a[i]] for i in range(5))   # opposite convention
    else:
        G=[(p,z) for p in A(4) for z in range(5)]; mul=lambda a,b:(tuple(b[0][a[0][i]] for i in range(4)),(a[1]+b[1])%5)
    ix={g:i for i,g in enumerate(G)}
    return [[ix[mul(a,b)] for b in G] for a in G]
def ceiling(T,k):
    tot=0; eq=0; dist=0; f=math.factorial(k)
    for m in itertools.combinations_with_replacement(range(60),k):
        c=Counter()
        for p in itertools.permutations(m):
            y=p[0]
            for z in p[1:]: y=T[y][z]
            c[y]+=1
        rep=1
        for v in Counter(m).values(): rep*=math.factorial(v)
        n=f//rep                       # number of different ordered questions with this multiset
        tot+=max(c.values())*n//f if (max(c.values())*n)%f==0 else 1/0
        eq+=sum(v*v for v in c.values())*n/f/f   # two random orders of the same multiset agree
        dist+=len(c)*n
    return tot,60**k,eq/60**k,dist/60**k
import sys
for g in ('A5','A4xZ5'):
    T=grp(g)
    assert all(T[T[a][b]][c]==T[a][T[b][c]] for a,b,c in [[random.randrange(60) for _ in range(3)] for _ in range(3000)])
    print(g,'commuting pairs',sum(T[a][b]==T[b][a] for a in range(60) for b in range(60)))
    for k in (2,3,4):
        t,n,e,d=ceiling(T,k); print(g,k,t,n,round(t/n,5),'| two random orders (identity allowed) agree %.4f | distinct answers %.2f'%(e,d),flush=True)

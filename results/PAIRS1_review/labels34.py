# Loops labelled 3 (no listed pair) and 4 (grows): is a label wrong in a way that matters?
import random,math,own_check as o
from collections import Counter
T=o.pooled(); R=random.Random(1); C={a:o.prog(s) for a,s in o.companions().items()}
G=[[int(x) for x in l.split()[1:]] for l in open('../PAIRS1_recount/lists_wide.txt') if l[:2]=='G ']
four=sorted(i for i in T if T[i][0]==4); kind=Counter(); odd=[]; f3=0
for i in four:
    p=o.prog(T[i][2]); best=None
    for w in G:
        v,h=p.s; first=None; at={}
        for k,x in enumerate(w,1):
            v,h=p.f(v,h,x)
            if k in(128,256): at[k]=v
            if v is not None and abs(v)>10**12 and first is None: first=k
            if h is not None and abs(h)>10**4000 or v is not None and abs(v)>10**4000: at.setdefault(128,v); at[256]=None; break
        if first is None: continue
        a,b=at.get(128),at.get(256)
        if b is None and first is not None and k<256: best=9; break
        l=lambda z:math.log2(abs(z)) if z else 0.
        best=max(best or 0,l(b)-l(a) if a is not None else 0)
    if best is None: odd.append(('no growth list passes 10^12',i,T[i][2])); kind['passes only on another list']+=1
    elif best>20: kind['adds more than 20 doublings between item 128 and 256']+=1    # a power k would add k doublings
    else: kind['at most 20 doublings']+=1; odd.append((best,i,T[i][2]))
print('grows:',len(four),dict(kind)); [print('  ',x) for x in odd[:25]]
three=sorted(i for i in T if T[i][0]==3); K=sum(t[0]==2 for t in T.values()); rest=K+len(three)+len(four)+56
print('D: 10%% needs the total to stay at or under %d; it is %d. Even if all %d loops of label 0 and 1 were hopeless it would be %.1f%%'%(10*K,rest,sum(t[0]<2 for t in T.values()),100*K/(rest+sum(t[0]<2 for t in T.values()))))
# ten random loops with "no listed pair": nothing, every companion and every pair must fall to a contradiction of my own
import itertools as it
S=[list(w) for n in(3,4) for w in it.product((-1,0,1,2),repeat=n)]+[list(w) for w in it.product((-1,0,1,2),repeat=5)][::2]; E=[[-1,0,1],[2,2,2],[0,0,0],[1,1,1],[1,2,-1],[0,2,1],[-1,-1,-1],[2,-1,0]]; L=o.lists(random.Random(9),6000)
ALL=S+L
def cols(p,lists): return [p(u) for u in lists],[tuple(p(u+e) for e in E)+tuple(p(e+u) for e in E) for u in lists]
CS={a:cols(p,ALL) for a,p in C.items()}
def ok(Z):
    d={}
    for k,q in enumerate(zip(*[z[0] for z in Z])):
        j=d.setdefault(q,k)
        if j!=k and any(z[1][j]!=z[1][k] for z in Z): return False
    return True
for i in R.sample(three,10):
    A=cols(o.prog(T[i][2]),ALL); left=[(a,b) for a in range(147) for b in range(a+1,147) if ok([A,CS[a],CS[b]])]
    print('no listed pair',i,T[i][2],'| pairs my lists do not refute',len(left),left[:5],flush=True)

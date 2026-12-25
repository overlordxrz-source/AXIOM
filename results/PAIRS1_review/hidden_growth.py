# no rule: loops labelled 0 to 3 whose answer passes 10^12 on a start of 0 to 2 items followed by 256 equal items (or 256 of a pattern of two)
import itertools as it,own_check as o
from collections import Counter
T=o.pooled(); n=Counter(); who={}
pre=[list(w) for k in(0,1,2) for w in it.product((-1,0,1,2),repeat=k)]
for i,(l,x,t) in sorted(T.items()):
    if l==4: continue
    p=o.prog(t); f=p.f
    for w in pre:
        s=p.s
        for a in w: s=f(*s,a)
        hit=False
        for pat in((2,),(1,),(-1,),(1,2)):
            v,h=s
            for k in range(128 if len(pat)==2 else 256):
                for a in pat: v,h=f(v,h,a)
                if v is not None and abs(v)>10**12: hit=True; break
                if h is not None and abs(h)>10**40: h=10**40 if h>0 else -10**40
            if hit: break
        if hit: n[l]+=1; who.setdefault(l,[]).append(i); break
print('labels 0 to 3 that grow on such a list',dict(n)); print({l:w[:12] for l,w in who.items()}); [print(i,T[i][2]) for l in who for i in who[l][:4]]

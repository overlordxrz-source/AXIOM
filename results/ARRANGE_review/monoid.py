"""finite tables: all effects a piece can have, for the listed items and for a wider item list; and mss accidental companion on longer halves"""
import sys; sys.argv=['x','../ARRANGE/arm0.txt']
from check_rules import *
def monoid(n,items,cap=3000):
    M,_,vs=loops[n]; nm=[a for a,_,_ in vs]
    def st(s,x):
        env=dict(zip(nm,s)); env['x']=x[0]
        if len(x)>1: env['y']=x[1]
        return tuple(ev(e,env,M) for _,_,e in vs)
    s0=tuple(i for _,i,_ in vs); Q=[s0]; ix={s0:0}
    for s in Q:
        for x in items:
            t=st(s,x)
            if t not in ix: ix[t]=len(Q); Q.append(t)
        if len(Q)>cap: return None,None
    G=[tuple(ix[st(s,x)] for s in Q) for x in items]; seen=set(G); F=list(seen)
    for f in F:
        for g in G:
            h=tuple(g[i] for i in f)
            if h not in seen: seen.add(h); F.append(h)
        if len(F)>cap: return len(Q),None
    return len(Q),len(F)
for n in loops:
    if n in('cube','sumsquared','quad','maxmod'): continue
    a=monoid(n,loops[n][1],400); w=[(i,) for i in range(1,6)] if n in('is-sorted','line-sight') else [(i,) for i in range(-2,4)] if n in('min','max','2nd-min') else None
    b=monoid(n,w) if w else ('','')
    print('%-11s states reached %s, different effects of all non-empty pieces %s | wider items %s: %s, %s'%(n,a[0],a[1],[x[0] for x in w] if w else '-',b[0],b[1]))
print('mss with the single companion that passed (first item + sum): search for two cuts with the same values and a different whole')
import itertools
def tb(p):
    t=b=0
    for x in p: b=max(b,t+x); t=max(0,t+x)
    return t,b,p[0]+sum(p)
for h in (3,4,5):
    L=[p for k in range(1,h+1) for p in itertools.product((-2,1,3),repeat=k)]; rep={}
    for p in L: rep.setdefault(tb(p),[]).append(p)
    # the whole depends on left (t,b) and right (t,b,best prefix,sum)
    bad=None
    for c,g in rep.items():
        for q in g[1:]:
            for l in L[:120]:
                if tb(l+g[0])[:2]!=tb(l+q)[:2]: bad=(l,g[0],q,tb(l+g[0])[:2],tb(l+q)[:2]); break
            if bad: break
        if bad: break
    print('   halves up to',h,':',bad)

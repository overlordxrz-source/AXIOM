"""Own check of the logged facts, puzzles with 12 things: every puzzle rebuilt from its seed, 'follows' from the list of all 4,096 settings, 'seen by following', 'seen by probing' and 'seen by sums' by own plain code; then chooser variants."""
import sys, random, itertools as I, numpy as np, collections as K
sys.path.insert(0,"results/SKIP1_review"); from a_score import *
def net(R,n,m,r):
    x=[r.randint(0,1) for _ in range(n)]; S=set(R); q=[]; k=0
    while len(q)<m:
        t=tuple(r.sample(range(n),3)); k+=1
        if tuple(x[v] for v in t) in S: q.append(t)
        elif k>200*m+2000: return None
    return x,q
def close(R,cs,d):
    """plain repeat-until-nothing-changes; d: thing -> set of values left"""
    go=True
    while go:
        go=False
        for t in cs:
            ok=[r for r in R if all(r[i] in d[t[i]] for i in range(3))]
            if not ok: return None
            for i in range(3):
                w={r[i] for r in ok}
                if w!=d[t[i]]: d[t[i]]=w; go=True
    return d
def rank2(rows):
    b={}
    for x in rows:
        while x:
            h=x.bit_length()-1
            if h not in b: b[h]=x;break
            x^=b[h]
    return b
A=np.array(list(I.product((0,1),repeat=12)),dtype=np.int8); bad=K.Counter(); N=K.Counter()
for g in D:
    if g["n"]!=12: continue
    i=g["rule"]; R=O[i]; got=net(R,12,int(g["d"]*12),random.Random(f"{i} 12 {g['d']} {g['z']}")); x,cs=got
    tab=np.zeros((2,2,2),bool)
    for t in R: tab[t]=True
    ok=np.ones(len(A),bool)
    for t in cs: ok&=tab[A[:,t[0]],A[:,t[1]],A[:,t[2]]]
    sol=A[ok]; eqs=[m for m in range(1,8) if len({sum(t[j] for j in range(3) if m>>j&1)%2 for t in R})==1]
    led=rank2([sum(1<<t[j] for j in range(3) if m>>j&1) for t in cs for m in eqs]); d=close(R,cs,{v:{0,1} for v in range(12)})
    for q in range(12):
        L=g["log"][q]; col=sol[:,q]; true=int(col.min()==col.max()); N["questions"]+=1; N["skips"]+=true
        bad["follows"]+=true!=L[0]; seen=len(d[q])==1; bad["by following"]+=seen!=(L[1]=="follow")
        if not seen:
            p=any(close(R,cs,{**{v:set(s) for v,s in d.items()},q:{w}}) is None for w in (0,1)); bad["by probing"]+=p!=(L[1]=="probe"); N["probed"]+=1
        bad["by sums"]+=(q in led)!=bool(L[5]); sol=sol[col==x[q]]; d[q]={x[q]}; d=close(R,cs,d)
print("puzzles with 12 things, all rebuilt:",dict(N),"| disagreements with the logs",dict(bad))
# variants of the choosers
def table(ways,key):
    out=[]
    for p in P:
        v=[]
        for i in ids:
            s=[]
            for c in C:
                o=[j for j in ids if j!=i and key(j)==key(i)] or [j for j in ids if j!=i]; w=min(ways,key=lambda w:sum(rat(j,c,p,w) for j in o)/len(o)); s.append(rat(i,c,p,w))
            v.append(mean(s))
        out.append(round(mean(v),3))
    return out
print("prices",P); print("blind, all ways          ",table(W,KEY["blind"])); print("build, all ways          ",table(W,KEY["build4"]))
nq=["ask","follow","probe","search"]; print("blind, no equations       ",table(nq,KEY["blind"])); print("blind, only ask/follow/probe",table(nq[:3],KEY["blind"])); print("build, only ask/follow/probe",table(nq[:3],KEY["build4"]))
par=[i for i in ids if S4[i]=="sums only"]; print("the two kinds kept by sums only:",[["".join(map(str,t)) for t in O[i]] for i in par])
def wo(ways,key,skip):
    J=[i for i in ids if i not in skip]; out=[]
    for p in P:
        v=[]
        for i in J:
            s=[]
            for c in C:
                o=[j for j in J if j!=i and key(j)==key(i)] or [j for j in J if j!=i]; w=min(ways,key=lambda w:sum(rat(j,c,p,w) for j in o)/len(o)); s.append(rat(i,c,p,w))
            v.append(mean(s))
        out.append(round(mean(v),3))
    return out
print("without those two: blind",wo(W,KEY["blind"],par),"build",wo(W,KEY["build4"],par))
# the largest bills of 'budget'
for p in P:
    q=sorted(((bill(g,p)["budget"]/bill(g,p)["ALL"],k) for k,g in enumerate(D)),reverse=True)[0]; g=D[q[1]]; b=bill(g,p); keep=3*g["pre"]+3*sum(x[2] for x in g["log"]); op=[x for x in g["log"] if x[1]!="follow"]
    print(f"budget at price {p}: worst {q[0]:.2f}, kind {S4[g['rule']]}, n {g['n']}, d {g['d']}; question {3*p}, following {keep}, equations {g['ecost']}, open {len(op)}, truly open {sum(1-x[0] for x in op)}, seen by sums {sum(x[5] for x in op)}, budget {b['budget']}, all-knowing {b['ALL']}; puzzles above 3: {sum(bill(h,p)['budget']>3*bill(h,p)['ALL'] for h in D)}")

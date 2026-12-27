"""Own check of the cheap test on rules on three things.  Every miss is verified by listing all settings.  Also: following alone (no assumed opposite) for rules kept by smaller."""
import itertools as I, random, sys, time
T=list(I.product((0,1),repeat=3)); r=random.Random(77)
def kept(R,f,k): S=set(R); return all(tuple(f(*(q[j][i] for j in range(k))) for i in range(3)) in S for q in I.product(R,repeat=k))
def close(R,cs,d):
    go=True
    while go:
        go=False
        for t in cs:
            ok=[x for x in R if all(x[i] in d[t[i]] for i in range(3))]
            if not ok: return None
            for i in range(3):
                w={x[i] for x in ok}
                if w!=d[t[i]]: d[t[i]]=w; go=True
    return d
rules=[R for m in range(1,8) for R in I.combinations(T,m)]; res={}; a=time.time(); alone={"yes":[0,0],"no":[0,0]}; half=0
for R in rules:
    ops=[n for n,f,k in (("smaller",min,2),("larger",max,2),("majority",lambda a,b,c:int(a+b+c>1),3)) if kept(R,f,k)]; sums=kept(R,lambda a,b,c:a^b^c,3); miss=0; t=0; chk=0
    while (t<250 if ops else not miss and t<100000):
        t+=1; n=r.randint(3,7); cs=[tuple(r.sample(range(n),3)) for _ in range(r.randint(1,2*n))]; S=set(R)
        sol=[s for s in I.product((0,1),repeat=n) if all((s[a],s[b],s[c]) in S for a,b,c in cs)]
        if not sol: continue
        x=r.choice(sol); K=r.sample(range(n),r.randint(0,n-1)); s=[y for y in sol if all(y[k]==x[k] for k in K)]
        for q in range(n):
            if q in K or len({y[q] for y in s})==2: continue
            chk+=1; d={v:{0,1} for v in range(n)}; d.update({k:{x[k]} for k in K}); e={v:set(w) for v,w in d.items()}; e[q]={1-x[q]}
            if close(R,cs,e) is not None: miss+=1
            if "smaller" in ops:
                z=len(close(R,cs,d)[q])==1; w="yes" if x[q] else "no"; alone[w][0]+=1; alone[w][1]+=not z
    res[R]=(bool(ops),miss,chk,sums)
E=[v for v in res.values() if v[0]]; N=[v for v in res.values() if not v[0]]
print("rules",len(rules),"| kept by one of the three",len(E),"skips tested",sum(v[2] for v in E),"missed",sum(v[1] for v in E),"| the others",len(N),"(kept by sums only",sum(v[3] for v in N),") with a verified miss",sum(v[1]>0 for v in N),"|",round(time.time()-a),"s")
print("rules kept by smaller, FOLLOWING ALONE (nothing assumed): skips with answer yes",alone["yes"][0],"unseen",alone["yes"][1],"| with answer no",alone["no"][0],"unseen",alone["no"][1])

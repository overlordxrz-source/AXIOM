"""the author's voting rule (3,6,..48 probes an operation; last chosen >= 2 votes and >= best left + 2), for g parts and h operations a part. Hidden coordinates: an invertible mixing changes neither votes nor independence."""
import random, collections
def world(g,h,e,p,r,same):
    B=g*h; T=[r.sample(range(p),p) for _ in range(B)]; Z=[(o//h+1+r.randrange(g-1))%g for o in range(B)]
    n=0; V=collections.Counter()
    for K in (3,6,12,24,48):
        while n<K*B:
            o=n%B; q=o//h; a=r.randrange(p); d={}; c=(T[o][a]-a)%p
            if c: d[q]=c
            if r.random()<e: z=Z[o] if same else (q+1+r.randrange(g-1))%g; d[z]=1+r.randrange(p-1)
            n+=1
            if d:
                k=sorted(d.items()); i=pow(k[0][1],-1,p); V[tuple((j,v*i%p) for j,v in k)]+=1
        L=sorted(V.items(),key=lambda t:(-t[1],r.random())); basis={}; got=[]; left=0
        for key,c in L:                                   # greedy independent set by votes
            if len(got)==g: left=c; break
            v=dict(key)
            while v:
                m=min(v)
                if m not in basis: break
                f=v[m]; 
                for j,x in basis[m].items():
                    v[j]=(v.get(j,0)-f*x)%p
                    if not v[j]: del v[j]
            if v: i=pow(v[m],-1,p); basis[m]={j:x*i%p for j,x in v.items()}; got.append((key,c))
        if len(got)==g and got[-1][1]>=2 and got[-1][1]>=left+2: return n, all(len(k)==1 for k,_ in got)
    return n, False
r=random.Random(5)
for same in (False,True):
  for p in (31,101):
    for g,h in ((3,4),(6,4),(12,4),(24,4),(3,12),(12,12),(5,1),(12,1)):
        print(f"{'same two parts' if same else 'by lot'} p={p} g={g} h={h}:", "; ".join("e=%g looks %.0f right %.2f"%(e,sum(x[0] for x in R)/len(R),sum(x[1] for x in R)/len(R)) for e in (0,.3,.5,.7,.9) for R in [[world(g,h,e,p,r,same) for _ in range(40)]]),flush=True)

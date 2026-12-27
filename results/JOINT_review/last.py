"""Reviewer: repeats near the jump; rules counted from the answers; B's section 1 and the prices in section 3, own count."""
import numpy as np, json, re, collections, sys, os
g=np.random.default_rng(4)
def world(n,c,s):
    a,b,z=g.integers(0,n,(3,int(c*n))); k=g.random(n)<s
    while True:
        o=k.sum(); k[z[k[a]&k[b]]]=True
        if k.sum()==o: return o/n
print("jumped (more than half known) out of 30 worlds:"); 
for n,cs in ((200000,(5.3,5.4,5.5,5.6)),(20000,(5,5.3,5.5,5.8,6.2))): print("  ",n,"things:",{c:sum(world(n,c,.05)>.5 for _ in range(30)) for c in cs})
R="/Users/overlord/Projects/AXIOM/results/HOLE1/"; J=lambda f: json.load(open(R+f+".json"))
raw,calls,code=J("raw"),{c["id"]:c for c in J("calls")},J("code2"); a=collections.Counter(); b=collections.Counter()
for x in raw:
    p=re.split(r"(?m)^[^\w\n]*(?:DESCRIPTION|D)?[ ]*(\d+)[^\w\n]*$",x["answer"]); 
    for i in range(1,len(p)-1,2): a[x["id"],int(p[i])-1]+=len(re.findall(r"(?m)^\s*\**\d+[.)]\**\s*\S",p[i+1]))
for q in code:
    if re.match(r"\w+_\d+_\d+\|\d+\|\d+$",q): i,d,_=q.split("|"); b[i,int(d)]+=1
d=[(k,a[k],b[k]) for k in set(a)|set(b) if min(a[k],6)!=b[k]]; print("rules in the answers",sum(a.values()),"| coded",sum(b.values()),"| cells differing",len(d),d[:6])
sys.path[:0]=["/Users/overlord/Projects/AXIOM/experiments/"+x for x in ("hole","inner","known")]; sys.dont_write_bytecode=True
import hole1 as h
c1=J("code1"); first=collections.Counter(); n=0; none=[]
for q in range(6):
    for k in h.V:
        L=[c1.get(f"list {q} {k} {i}") for i in range(1,7)]
        if L[0] is None: continue
        for v in h.V[k]:
            n+=1; o=h.true(k,v,"observed"); f=[i for i,x in enumerate(L,1) if x and x.get("gives") and x["gives"][0] and abs(x["gives"][0][0]/o-1)<=.015]
            if f: first[f[0]]+=1
            else: none.append((k,v))
m=sum(i*x for i,x in first.items())/sum(first.values()); print("first lists: questions",n,"fits",sum(first.values()),"place",round(m,2),dict(sorted(first.items())),"none",len(none))
name=np.mean([x["tokens"] for x in J("lists2")]); per=742627/2638; s=sum(first.values()); bill=lambda t:name+per*(t*s+6*len(none))/n
print("bill own order %.0f, perfect %.0f, room %.1f%%"%(bill(m),bill(1),100*(1-bill(1)/bill(m))))
F,O=J("far"),J("far_orders")
for w in O:
    pl=[1+next(i for i,j in enumerate(O[w][k]) if (F[j]["kind"],F[j]["version"])==(k,v)) for k,v in none]; hit=sum(x<=6 for x in pl)/len(pl); tried=sum(min(x,6) for x in pl)/len(pl)
    print(f"  {w}: true note in the first six {hit:.2f}, notes tried {tried:.2f}; may cost a note against 'again' 11,955 (as in the program) {11955*hit/tried-per:.0f}, against the MEASURED 11,249: {11249*hit/tried-per:.0f}; at 6 in 10: {11955*.6*hit/tried-per:.0f}, {11249*.6*hit/tried-per:.0f}; by lot 8,709: {8709*hit/tried-per:.0f}, {8709*.6*hit/tried-per:.0f}")
own=[calls[x["id"]] for x in raw if x["id"].startswith("inner")]; print("six of 38 by lot would hold the true note in",round(6/38,2))

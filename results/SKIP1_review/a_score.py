"""Own scoring of the SKIP1 logs, written from the text of the registration (not from score.py)."""
import gzip, json, itertools as I, random, sys, collections as K
T=list(I.product((0,1),repeat=3))
# rules up to order of places, in the numbering used by the logs: by size, then first seen in combinations order
def canon(R): return min(tuple(sorted(tuple(t[g[i]] for i in range(3)) for t in R)) for g in I.permutations(range(3)))
O=[];seen=set()
for m in range(1,9):
    for R in I.combinations(T,m):
        c=canon(R)
        if c not in seen: seen.add(c);O.append(R)
def closed(R,f,k):
    S=set(R); return all(tuple(f(*(q[j][i] for j in range(k))) for i in range(3)) in S for q in I.product(R,repeat=k))
ops=[("min",lambda a,b:a&b,2),("max",lambda a,b:a|b,2),("maj",lambda a,b,c:int(a+b+c>=2),3),("xor",lambda a,b,c:(a+b+c)%2,3)]
SET=[frozenset(n for n,f,k in ops if closed(R,f,k)) for R in O]
def sort4(s): return ("sums only" if s=={"xor"} else "sums+others" if "xor" in s else "comparing" if s else "none")
S4=[sort4(s) for s in SET]
D=[json.loads(l) for i in range(4) for l in gzip.open(f"results/SKIP1/logs/log{i}.jsonl.gz","rt")]
P=(1,10,100,1000,10000); W=["ask","follow","probe","search","eq","eq+follow","budget"]
def bill(g,price):
    c=3*price; L=g["log"]; keep=3*g["pre"]+3*sum(x[2] for x in L); op=[x for x in L if x[1]!="follow"]; E=g["ecost"]
    b=dict.fromkeys(W,0); b["ask"]=c*len(L); b["follow"]=keep+c*len(op)
    b["probe"]=keep+sum(3*x[3] for x in op)+c*sum(x[1]!="probe" for x in op)
    b["search"]=keep+sum(3*x[4] for x in op)+c*sum(1 for x in op if not x[0])
    b["eq"]=E+c*sum(1 for x in L if not x[5]); b["eq+follow"]=E+keep+c*sum(1 for x in op if not x[5])
    left=E; t=keep
    for x in op:
        s=min(left,c); left-=s; t+=s
        if left==0 and x[5]: continue
        w=3*x[4]
        if w<=c: t+=w+(0 if x[0] else c)
        else: t+=2*c
    b["budget"]=t
    k=lambda x: min(c,3*x[4]) if x[0] else c
    b["ALL"]=min(b["ask"],b["eq"],keep+sum(map(k,op)),E+keep+sum(k(x) for x in op if not x[5]))
    skips=sum(1 for x in L if x[0]); b["LB"]=c*(len(L)-skips)+3*skips      # nobody can be cheaper: at least one look per skip
    return b
cell=K.defaultdict(list)
for g in D: cell[g["rule"],g["n"],g["d"]].append(g)
C=sorted({(n,d) for _,n,d in cell}); ids=[i for i in range(len(O)) if len(O[i])<8]
B={}
for k,gs in cell.items():
    for p in P:
        q=[bill(g,p) for g in gs]; B[k,p]={w:sum(x[w] for x in q)/len(q) for w in q[0]}
rat=lambda i,c,p,w,y="ALL":B[(i,)+c,p][w]/B[(i,)+c,p][y]
def pick(i,c,p,key):
    o=[j for j in ids if j!=i and key(j)==key(i)] or [j for j in ids if j!=i]
    return min(W,key=lambda w:sum(rat(j,c,p,w) for j in o)/len(o))
KEY={"blind":lambda j:0,"look":lambda j:len(O[j]),"build4":lambda j:S4[j],"buildset":lambda j:SET[j],"buildset+look":lambda j:(SET[j],len(O[j]))}
CH={(n,p,i,c):pick(i,c,p,f) for n,f in KEY.items() for p in P for i in ids for c in C}
for p in P:
    for i in ids:
        for c in C: CH["ruleitself",p,i,c]=min(W,key=lambda w:B[(i,)+c,p][w])
NAMES=list(KEY)+["ruleitself"]
def val(n,p,i,cs=C,y="ALL"): return sum(rat(i,c,p,CH[n,p,i,c],y) for c in cs)/len(cs)
mean=lambda v:sum(v)/len(v)
if __name__=="__main__":
    print("puzzles",len(D),"of kinds that forbid something",sum(g["rule"] in ids for g in D),"| kinds",len(O),len(ids),K.Counter(S4[i] for i in ids),"| distinct operation sets",len(set(SET[i] for i in ids)))
    print("missing puzzles",[(k,len(v)) for k,v in cell.items() if len(v)<(4 if k[1]==192 else 8)])
    allx=[(g,x) for g in D for x in g["log"]]
    print("open questions",sum(x[1]!="follow" for _,x in allx),"searches begun (not settled by follow or probe)",sum(x[1] not in("follow","probe") for _,x in allx),"capped",sum(x[1]=="cap" for _,x in allx),"in kinds",K.Counter(S4[g["rule"]] for g,x in allx if x[1]=="cap"))
    for p in P:
        s={w:mean([mean([rat(i,c,p,w) for c in C]) for i in ids]) for w in W}; bw=min(s,key=s.get)
        v={n:[val(n,p,i) for i in ids] for n in NAMES}
        print(f"\nPRICE {p}: single ways",{w:round(x,3) for w,x in s.items()},"best",bw)
        print("   choosers",{n:round(mean(x),3) for n,x in v.items()}," blind/..",{n:round(mean(v['blind'])/mean(x),3) for n,x in v.items()})
        print("   dearest kind for blind",round(max(v["blind"]),2),"kinds above 1.10:",sum(x>1.1 for x in v["blind"]),"| for build4",round(max(v["build4"]),2),sum(x>1.1 for x in v["build4"]))
        print("   ways picked by blind",K.Counter(CH["blind",p,i,c] for i in ids for c in C),"| by build4",K.Counter(CH["build4",p,i,c] for i in ids for c in C))
        for n in (12,48,192):
            cs=[c for c in C if c[0]==n]; u={m:mean([val(m,p,i,cs) for i in ids]) for m in NAMES}
            print(f"   n={n}: blind {u['blind']:.3f} blind/look {u['blind']/u['look']:.3f} blind/build4 {u['blind']/u['build4']:.3f} blind/buildset {u['blind']/u['buildset']:.3f} blind/ruleitself {u['blind']/u['ruleitself']:.3f} | blind against the floor (one look per skip) {mean([val('blind',p,i,cs,'LB') for i in ids]):.3f}, all-knowing against the floor {mean([mean([B[(i,)+c,p]['ALL']/B[(i,)+c,p]['LB'] for c in cs]) for i in ids]):.3f}")
        t={n:sum(B[(i,)+c,p][CH[n,p,i,c]] for i in ids for c in C) for n in NAMES}; a=sum(B[(i,)+c,p]["ALL"] for i in ids for c in C)
        print("   whole bill added up instead of averaged: ",{n:round(x/a,3) for n,x in t.items()})
        print("   by sort:",{s4:{n:round(mean([val(n,p,i) for i in ids if S4[i]==s4]),2) for n in ("blind","look","build4","buildset","ruleitself")} for s4 in ("sums only","sums+others","comparing","none")})
    # intervals: kinds drawn again; and mirrored rules (all yes/no swapped = the same puzzle by lot) drawn together
    mir=lambda R:canon([tuple(1-x for x in t) for t in R]); grp=K.defaultdict(list)
    for i in ids: grp[min(canon(O[i]),mir(O[i]))].append(i)
    G=list(grp.values()); print("\nkinds up to swapping yes and no everywhere:",len(G)); r=random.Random(11)
    for p in P:
        v={n:{i:val(n,p,i) for i in ids} for n in NAMES}; out=[]
        for a,b in (("blind","build4"),("blind","look"),("look","build4"),("blind","buildset")):
            for units in ([[i] for i in ids],G):
                q=[]
                for _ in range(2000):
                    s=[i for u in r.choices(units,k=len(units)) for i in u]; q.append(sum(v[a][i] for i in s)/sum(v[b][i] for i in s))
                q.sort(); out.append(f"{a}/{b} {sum(v[a].values())/sum(v[b].values()):.3f} [{q[10]:.3f},{q[-11]:.3f}]")
        print(p," | ".join(out))

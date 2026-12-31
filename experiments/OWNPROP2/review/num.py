import json,numpy as np
D="C:/Users/ovrlrd/Downloads/AXIOM_CONTINUE_2026-12-30/AXIOM/results/OWNPROP2/"
T=[json.load(open(D+f"test_{s}.json")) for s in (1,2)]; C=[json.load(open(D+f"cross_{s}.json")) for s in (1,2)]
G={"implies":["rights","rings","spread","stages"],"one of":["seats","dials","routes","shifts"],"even sums":["checks","paths","mirrors","loops"]}
names=sum(G.values(),[]); print({k:len(v) for k,v in T[0]["rights"].items()}, list(T[0])==names)
P={}
for n in names:
    for a in("same","all","other"): P[n,a]=(np.array(T[0][n][a])+np.array(T[1][n][a]))/2
    for a in("pairs","alone","knows"): P[n,a]=np.array(T[0][n][a],float)
    for j in G: P[n,"X"+j]=(np.array(C[0][n][j])+np.array(C[1][n][j]))/2
m={k:v.mean() for k,v in P.items()}; best={n:min(m[n,"pairs"],m[n,"alone"],20) for n in names}
own={n:g for g in G for n in G[g]}
def room(o,b=best,s="same",t=.85,m=m): return [n for n in names if m[n,s]<=t*o[n] and m[n,s]<=t*b[n]]
for n in names: print(f"{n:8} s/o {m[n,'same']/m[n,'other']:.4f} s/best {m[n,'same']/best[n]:.4f} all/same {m[n,'all']/m[n,'same']:.4f} best {best[n]:.2f} knows/best {m[n,'knows']/best[n]:.2f} sd-paired s-o {(P[n,'same']-P[n,'other']).std()/150**.5:.2f} told<knows {m[n,'same']<m[n,'knows']}")
O={n:m[n,"other"] for n in names}
print("R",room(O)); 
for t in (.86,.88,.9,.92,.95): print(t,len(room(O,t=t)))
for s in (0,1):
    q={(n,a):np.mean(T[s][n][a]) for n in names for a in("same","all","other")}; print("seed",s+1,[n for n in names if q[n,"same"]<=.85*min(q[n,"other"],best[n])], "near",sum(q[n,"all"]<=1.05*q[n,"same"] for n in names))
print("only stock cond",[n for n in names if m[n,"same"]<=.85*best[n]]); print("only other cond",[n for n in names if m[n,"same"]<=.85*O[n]])
print("single best way without stock",{w:np.mean([m[n,w] for n in names]) for w in("pairs","alone")}, 20)
for w in("pairs","alone","ask"): print(" R with",w,len(room(O,{n:(20 if w=="ask" else m[n,w]) for n in names})))
r=np.random.default_rng(1); c=[]
for _ in range(4000):
    k=0
    for n in names:
        i=r.integers(150,size=150); s=P[n,"same"][i].mean(); k+= s<=.85*P[n,"other"][i].mean() and s<=.85*min(P[n,"pairs"][i].mean(),P[n,"alone"][i].mean(),20)
    c.append(k)
print("bootstrap states: count dist",np.bincount(c)/4000)
for g,L in list(G.items())+[("12",names)]:
    a={x:np.mean([m[n,x] for n in L]) for x in("same","all","other","pairs","alone","knows")}; print(g,{k:round(v,3) for k,v in a.items()},"best",round(np.mean([best[n] for n in L]),3),"share",round((a["other"]-a["all"])/(a["other"]-a["same"]),3),"o/s",round(a["other"]/a["same"],3),"all/same",round(a["all"]/a["same"],3),"X",[round(np.mean([m[n,"X"+j] for n in L]),3) for j in G])
print("even part of numerator/denominator",sum(m[n,"other"]-m[n,"all"] for n in G["even sums"])/sum(m[n,"other"]-m[n,"all"] for n in names),sum(m[n,"other"]-m[n,"same"] for n in G["even sums"])/sum(m[n,"other"]-m[n,"same"] for n in names))
print("near",[n for n in names if m[n,"all"]<=1.05*m[n,"same"]]); print("other<best",[n for n in names[:8] if m[n,"other"]<best[n]])
# far = unrelated single sort
far={n:(m[n,"Xeven sums"] if own[n]!="even sums" else min(m[n,"Ximplies"],m[n,"Xone of"])) for n in names}; ownx={(n,"o"):m[n,"X"+own[n]] for n in names}
print("room vs unrelated sort alone, own from cross",[n for n in names if ownx[n,"o"]<=.85*min(far[n],best[n])],"own from test",[n for n in names if m[n,"same"]<=.85*min(far[n],best[n])])
s4={n:(m[n,"same"]+ownx[n,"o"])/2 for n in names}; print("4 seeds own:",[n for n in names if s4[n]<=.85*min(far[n],best[n])],"near",[n for n in names if m[n,"all"]<=1.05*s4[n]], "R with 4-seed own",[n for n in names if s4[n]<=.85*min(O[n],best[n])])
A=np.mean([m[n,"all"] for n in names]);F=np.mean(list(far.values()));Sx=np.mean([m[n,"same"] for n in names]);print("share vs far",(F-A)/(F-Sx))
for g in("implies","one of","even sums"): print(g,"share vs far",(np.mean([far[n]-m[n,"all"] for n in G[g]]))/np.mean([far[n]-m[n,"same"] for n in G[g]]))
print("implies on one-of w/o dials",[np.mean([m[n,"X"+j] for n in("seats","routes","shifts")]) for j in G])
for g,j in(("one of","implies"),("implies","one of")): 
    d=np.mean([P[n,"X"+j]-P[n,"X"+g] for n in G[g]],0); print(g,"trained on",j,"minus own",d.mean(),"se",d.std()/150**.5, [round(m[n,"X"+j]/m[n,"X"+g],3) for n in G[g]])

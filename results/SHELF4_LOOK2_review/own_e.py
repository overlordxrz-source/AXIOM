"""Reviewer: (1) exact size of 'the build of the case adds' against the registered .05; (2) forecasts for rules never seen, 20 splits of the rules; (3) the count put into 3 groups; (4) registered label of SHELF4 under other centres."""
import sys, random, itertools as I, collections as C, numpy as np, warnings; warnings.filterwarnings("ignore")
D="/private/tmp/claude-501/s/723110316957/scratchpad/"; RR=D+"review_shelf4/repo/"; sys.path.insert(0,RR+"experiments/look")
from three import W, look, T; from cheapest import costs, networks, sort
rules=[R for R in W if 2<=len(R)<=7]; b=[tuple(sorted(W[R])) for R in rules]; lo=[look(R) for R in rules]; flip={R:tuple(sorted(tuple(1-x for x in t) for t in R)) for R in rules}; fam=sorted({min(R,flip[R]) for R in rules})
def ops(X,n):
    m=np.zeros(2**n,bool); a=np.array(X); m[a]=True; x,y=a[:,None],a[None]; o=[]
    if m[x&y].all(): o.append("and")
    if m[x|y].all(): o.append("or")
    if all(m[(x&y)|(x&z)|(y&z)].all() for z in a): o.append("maj")
    if all(m[x^y^z].all() for z in a): o.append("sum")
    return tuple(o)
for n,k,seed in ((6,300,2),(7,60,3)):
    nets=networks(n,k,random.Random(seed)); N_,A,S,Dd=costs(n,nets,rules); L=sort(N_,A,S,Dd); use=N_>=3; half=np.arange(k)<k//2; B=list(I.product((0,1),repeat=n)); val=[int("".join(map(str,x)),2) for x in B]; memo={}; own={}
    for a in range(k):
        for j in np.where(use[a])[0]:
            R=set(rules[j]); X=tuple(v for x,v in zip(B,val) if all(tuple(x[i] for i in t) in R for t in nets[a])); assert len(X)==N_[a,j]
            if X not in memo: memo[X]=ops(X,n)
            own[a,j]=memo[X]
    ix=lambda m:list(zip(*np.where(m)))
    def score(key,tr,te):
        g=C.defaultdict(C.Counter); al=C.Counter(L[i] for i in tr); [g[key(i)].update([L[i]]) for i in tr]; return sum((g[key(i)] or al).most_common(1)[0][0]==L[i] for i in te)/len(te)
    tr,te=ix(use&half[:,None]),ix(use&~half[:,None]); ls=lambda i:(lo[i[1]],int(N_[i])); lsc=lambda i:(lo[i[1]],int(N_[i]),own[i]); lsb=lambda i:(lo[i[1]],int(N_[i]),b[i[1]])
    x,y,z=score(ls,tr,te),score(lsc,tr,te),score(lsb,tr,te); print(f"n={n}: look+settings {x:.4f}; with build of the case {y:.4f}, adds {y-x:.4f}; with build of the rule {z:.4f}, adds {z-x:.4f}")
    tr_,te_=te,tr; print(f"      halves exchanged: build of the case adds {score(lsc,tr_,te_)-score(ls,tr_,te_):.4f}")
    g=C.defaultdict(C.Counter); [g[int(N_[i])].update([L[i]]) for i in tr]; lab={v:c.most_common(1)[0][0] for v,c in g.items()}; print("      the count put into", len(set(lab.values())),"groups, chosen on the learned half:",round(score(lambda i:lab.get(int(N_[i]),0),tr,te),4),"| as it is",round(score(lambda i:int(N_[i]),tr,te),4))
    K={"most frequent":lambda i:0,"build of rule":lambda i:b[i[1]],"build of case":lambda i:own[i],"look":lambda i:lo[i[1]],"settings":lambda i:int(N_[i]),"look+settings":ls,"look+settings+rule build":lsb,"look+settings+case build":lsc,"settings+case build":lambda i:(int(N_[i]),own[i])}; res=C.defaultdict(list)
    for s in range(20):
        r=random.Random(s); keep={f for f in fam if r.random()<.5}; old=np.array([min(R,flip[R]) in keep for R in rules]); t1,t2=ix(use&half[:,None]&old[None]),ix(use&~half[:,None]&~old[None])
        for q,f in K.items(): res[q].append(score(f,t1,t2))
    print("      rules never seen, 20 splits:",{q:f"{np.mean(v):.3f} (+-{np.std(v):.3f})" for q,v in res.items()}); df=np.array(res["build of rule"])-np.array(res["most frequent"]); print("      build of rule less most frequent, per split: mean %.3f, below zero in %d of 20"%(df.mean(),(df<0).sum()))
sys.path.insert(0,RR+"experiments/hole"); import json; from facts import F; K=list(F); nk=np.array([K.index(x["kind"]) for x in json.load(open(RR+"results/HOLE1/far.json"))]); X=np.load(D+"shelf3/long_states.npy",mmap_mode="r")[:,3].astype(float); Q,Sh=X[:12],X[12:]; mu,sd=Sh.mean(0),Sh.std(0)+1e-6; own_=np.arange(12)[:,None]==nk[None]; u=lambda z:z/np.linalg.norm(z,axis=1,keepdims=True); s=u((Sh-mu)/sd); rng=np.random.default_rng(1)
def mid(q): M=u(q/sd)@s.T; p=1+np.stack([(M[:,46:]>M[:,[j]]).sum(1) for j in range(38)],1); a=np.array([np.log10(p[i][own_[i]]).mean() for i in range(12)]); return 10**np.median(a)
print("SHELF4 middle kind: registered",round(mid(Q-Q.mean(0))),"| no own centre",round(mid(Q-mu)),"|",{m:"%.0f (%.0f to %.0f)"%(np.mean(v),min(v),max(v)) for m in (1,3,6,9) for v in [[mid(np.stack([Q[i]-Q[rng.choice(np.delete(np.arange(12),i),m,False)].mean(0) for i in range(12)])) for _ in range(40)]]},"for a centre from m other stories")

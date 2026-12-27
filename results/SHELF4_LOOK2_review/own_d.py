"""Reviewer: how fair are LOOK2's forecasts? own scoring; costs from the replayed program (checked separately by own_b.py on all sets n = 3, 4)."""
import sys, random, collections as C, numpy as np; sys.path.insert(0,"/private/tmp/claude-501/s/723110316957/scratchpad/review_shelf4/repo/experiments/look")
from three import W, look; from cheapest import costs, networks, sort
import warnings; warnings.filterwarnings("ignore")
rules=[R for R in W if 2<=len(R)<=7]; b=[tuple(sorted(W[R])) for R in rules]; lo=[look(R) for R in rules]
flip={R:tuple(sorted(tuple(1-x for x in t) for t in R)) for R in rules}
for n,k,seed in ((5,120,1),(6,300,2),(7,60,3)):
    N_,A,S,D=costs(n,networks(n,k,random.Random(seed)),rules); L=sort(N_,A,S,D); use=N_>=3; half=np.arange(k)<k//2
    def score(key,tr,te):
        g=C.defaultdict(C.Counter); al=C.Counter()
        for i in tr: g[key(i)][L[i]]+=1; al[L[i]]+=1
        return np.mean([(g[key(i)] or al).most_common(1)[0][0]==L[i] for i in te])
    ix=lambda m:list(zip(*np.where(m))); tr,te=ix(use&half[:,None]),ix(use&~half[:,None])
    def cut(v): return 0 if v==3 else 1 if v==4 else 2 if v<8 else 3 if v==8 else 4 if v<16 else 5 if v==16 else 6 if v<32 else 7 if v==32 else 8 if v<64 else 9
    keys={"always the most frequent":lambda i:0,"build of the rule (10)":lambda i:b[i[1]],"look (58)":lambda i:lo[i[1]],"settings, as it is":lambda i:int(N_[i]),"settings in 10 groups split at powers of two":lambda i:cut(N_[i]),"settings: a power of two or not (2)":lambda i:float(np.log2(N_[i])).is_integer(),"look and settings":lambda i:(lo[i[1]],int(N_[i])),"look, settings, build":lambda i:(lo[i[1]],int(N_[i]),b[i[1]])}
    print(f"n={n} cases {use.sum()}; best any property of the rule alone could reach on the tried half", round(sum(C.Counter(int(L[i]) for i in te if i[1]==j).most_common(1)[0][1] if any(i[1]==j for i in te) else 0 for j in range(len(rules)))/len(te),3) if n==7 else "(their .688 for n=6)")
    rs=np.random.default_rng(3); parts=[]; seen={}
    for j,R in enumerate(rules): seen.setdefault(min(R,flip[R]),rs.random()<.5)
    old=np.array([seen[min(R,flip[R])] for R in rules]); tr2=ix(use&half[:,None]&old[None]); te2=ix(use&~half[:,None]&~old[None])
    for q,f in keys.items(): print(f"   {q:46s} same rules, new networks {score(f,tr,te):.3f} | new rules AND new networks {score(f,tr2,te2):.3f}")
    # registered comparison with networks as units
    def hits(key):
        g=C.defaultdict(C.Counter); al=C.Counter()
        for i in tr: g[key(i)][L[i]]+=1; al[L[i]]+=1
        h=C.defaultdict(list); [h[i[0]].append((g[key(i)] or al).most_common(1)[0][0]==L[i]) for i in te]; return h
    x,y,z1,z2=(hits(keys[q]) for q in ("build of the rule (10)","settings, as it is","look and settings","look, settings, build")); nets=list(x); bt=[]
    for _ in range(2000):
        c=rs.choice(len(nets),len(nets)); s=lambda h:sum(sum(h[nets[i]]) for i in c)/sum(len(h[nets[i]]) for i in c); bt.append((s(y)-s(x),s(z2)-s(z1)))
    print("   networks drawn anew: settings less build %s ; what build adds to look and settings %s"%tuple(np.quantile(np.array(bt)[:,j],[.025,.975]).round(3) for j in (0,1)))

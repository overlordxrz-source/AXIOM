"""Point 4, the main doubt. c4_topic.py A|B   (rules in RULES.md)"""
from core import *; import collections, json, time
D,V=load(); g,y,sub=cols(D); MODE=sys.argv[1]; out=[]; rng=np.random.default_rng(11); t0=time.time()
if MODE=="A":
    F=H.parent/"colist.json"
    cs=sorted(set(sub)); ix={c:i for i,c in enumerate(cs)}
    C=np.zeros((len(cs),len(cs)))
    for (c,) in db().execute("select cats from papers"):
        i=[ix[x] for x in set(c.split()) if x in ix]
        for a in i:
            for b in i: C[a,b]+=1
    Q=C/np.sqrt(np.outer(C.diagonal(),C.diagonal())); Q/=np.linalg.norm(Q,axis=1,keepdims=True); N=Q@Q.T
    unit=np.array([ix[x] for x in sub])
    for x in ("cs.SI","physics.soc-ph","q-fin.PM","math.OC","stat.ME"):
        if x in ix: j=[k for k in np.argsort(-N[ix[x]]) if cs[k]!=x][:7]; print(x,"nearest:",[(cs[k],round(float(N[ix[x],k]),2)) for k in j])
else:
    r=np.random.default_rng(1); c=V[r.choice(len(V),20,replace=False)].copy()
    for _ in range(40):
        unit=(V@c.T).argmax(1); c=np.array([V[unit==k].mean(0) if (unit==k).any() else c[k] for k in range(20)]); c/=np.linalg.norm(c,axis=1,keepdims=True)
    N=c@c.T; print("cluster sizes",np.bincount(unit)); stratum=np.array([f"{a}|{b}" for a,b in zip(sub,unit)])
    for k in range(20): print(k,collections.Counter(sub[unit==k]).most_common(4))
st=sub if MODE=="A" else stratum
for h,m in cases(g,y):
    te=g==h; tr=np.flatnonzero(~te); t=y==m; full=newton(V[tr],t[tr],balance(g[tr],t[tr])); T=np.zeros(4); 
    # own-field reader without the cell's topic is not made: only transfer is at stake
    for u in np.unique(unit[te&t]):
        c_=np.flatnonzero(te&(unit==u)); P=t[c_].sum(); need=5 if MODE=="A" else 1
        if P<need or P==len(c_): continue
        w=unit[tr]; order=np.argsort(-N[u]); keep=np.ones(len(tr),bool)
        for v in order:
            if keep.sum()<=len(tr)/2: break
            keep&=w!=v
        fr=tr[keep]; pos=t[fr].sum()
        if pos<10 or (balance(g[fr],t[fr])>0).sum()==0: continue
        rp=rng.choice(tr[t[tr]],pos,replace=False); rn=rng.choice(tr[~t[tr]],len(fr)-pos,replace=False); rc=np.r_[rp,rn]
        res=[full]
        for z in (fr,rc):
            b=balance(g[z],t[z]); res.append(newton(V[z],t[z],b,p0=full,it=8) if b.sum() else None)
        if res[2] is None: continue
        for q,p in enumerate(res): a,b=auc(V[c_]@p[:-1],t[c_],st[c_]); T[q]+=a
        T[3]+=b
    if T[3]>0: out.append((h,m,*(T[:3]/T[3]),T[3]))
A=np.array([r[2:] for r in out]); M=np.array([r[1] for r in out]); G=np.array([r[0] for r in out]); e=lambda a:(a[:,1].mean()-.5)/(a[:,0].mean()-.5)
np.save(ROOT/f"experiments/SAMEWAY/review/c4_{MODE}.npy",A)
for r in out: print(f"{r[0]:11}{r[1]:26} full {r[2]:.3f} far {r[3]:.3f} control {r[4]:.3f} pairs {int(r[5])}")
print(MODE,len(A),"cases. full/far/control",A[:,:3].mean(0).round(3)); print("ranges",ci(A[:,:3],M).round(3).tolist())
print("kept against full",round(e(A),3),ci(A,M,f=e).round(3),"against control",round((A[:,1].mean()-.5)/(A[:,2].mean()-.5),3)); print("far > .5:",(A[:,1]>.5).sum(),"far > .55:",(A[:,1]>.55).sum())
for h in np.unique(G): print(h,A[G==h][:,:3].mean(0).round(3))
print(f"{time.time()-t0:.0f} s")

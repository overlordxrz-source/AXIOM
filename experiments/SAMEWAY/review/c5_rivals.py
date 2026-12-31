"""F real rivals, G far subfields and no jargon. Rules in RULES.md (added after A)."""
from core import *; from c3_jargon import JR
D,V=load(); g,y,sub=cols(D); anyj=np.array([any(r.search(d[3]) for r in JR.values()) for d in D])
FAM={"optimise":["dynamic programming","simulated annealing","linear programming","semidefinite programming","genetic algorithm"],"infer":["Monte Carlo chain","variational inference","EM algorithm","Gaussian process","Kalman filter","message passing"],"signals":["wavelets","Fourier","principal components"]}
used=np.load(H.parent/"used.npy")
def run(name,keep,famtrain):
    R=[];M=[];FF=[];O=[]
    for h,m in cases(g,y):
        f=next((k for k,v in FAM.items() if m in v),None)
        if not f: continue
        t=y==m; fam=np.isin(y,FAM[f]); tr=(g!=h)&keep&(fam if famtrain else True); te=(g==h)&keep&fam
        if (te&t).sum()<10 or (te&~t).sum()<10 or (tr&t).sum()<30: continue
        b=balance(g[tr],t[tr]); 
        a,n=auc(V[te]@newton(V[tr],t[tr],b)[:-1],t[te],sub[te])
        if not n: continue
        # own field, two halves, same pairs inside each half
        i=np.random.default_rng(6).permutation(np.flatnonzero(te)); oa=on=0
        for s,u in ((i[::2],i[1::2]),(i[1::2],i[::2])):
            w=balance(g[s],t[s])
            if w.sum(): q=auc(V[u]@newton(V[s],t[s],w)[:-1],t[u],sub[u]); oa+=q[0]; on+=q[1]
        R.append(a/n);M.append(m);FF.append(f);O.append(oa/on if on else np.nan)
    R=np.array(R);O=np.array(O);FF=np.array(FF); print(f"{name:58} cases {len(R)} other fields {R.mean():.3f} {ci(R[:,None],M).round(3).ravel()} above .55 {(R>.55).mean():.2f} own field {np.nanmean(O):.3f} | "+", ".join(f"{k} {R[FF==k].mean():.3f}" for k in FAM),flush=True)
    return R,M
al=np.ones(len(D),bool)
run("F reader as registered, rival pairs only",al,False); R,M=run("F reader trained on the family only",al,True); M=np.array(M); print("   ",[(m,round(R[M==m].mean(),3)) for m in np.unique(M)])
run("F family only, no jargon",~anyj,True); run("F family only, used only",used,True); run("F family only, used, no jargon",used&~anyj,True)
# G
cs=sorted(set(sub)); ix={c:i for i,c in enumerate(cs)}; C=np.zeros((len(cs),)*2)
for (c,) in db().execute("select cats from papers"):
    i=[ix[x] for x in set(c.split()) if x in ix]
    for a in i:
        for b in i: C[a,b]+=1
Q=C/np.sqrt(np.outer(C.diagonal(),C.diagonal())); Q/=np.linalg.norm(Q,axis=1,keepdims=True); N=Q@Q.T; unit=np.array([ix[x] for x in sub]); k=~anyj; rows=[]
for h,m in cases(g,y):
    t=y==m; tr=np.flatnonzero((g!=h)&k); T=np.zeros(3)
    if t[tr].sum()<30: continue
    full=newton(V[tr],t[tr],balance(g[tr],t[tr]))
    for u in np.unique(unit[(g==h)&t&k]):
        c_=np.flatnonzero((g==h)&k&(unit==u)); P=t[c_].sum()
        if P<5 or P==len(c_): continue
        w=unit[tr]; keep=np.ones(len(tr),bool)
        for v in np.argsort(-N[u]):
            if keep.sum()<=len(tr)/2: break
            keep&=w!=v
        fr=tr[keep]; b=balance(g[fr],t[fr])
        if t[fr].sum()<10 or not b.sum(): continue
        p=newton(V[fr],t[fr],b,p0=full,it=8)
        for q,z in enumerate((full,p)): a,n=auc(V[c_]@z[:-1],t[c_],sub[c_]); T[q]+=a
        T[2]+=n
    if T[2]: rows.append((m,T[0]/T[2],T[1]/T[2]))
A=np.array([r[1:] for r in rows]); print("G no jargon: full, far",A.mean(0).round(3),ci(A,[r[0] for r in rows]).round(3).tolist(),"cases",len(A),"far > .55:",(A[:,1]>.55).sum())

from lib import *
def three(w,A,T=10):
    M=w.mod[A]; v=np.array([[w.overlap(w.order(a,T)),w.overlap(w.oracle(a,T)),w.overlap(w.grown(a,T))] for a in A]); return v,f(boot(M,v[:,2]-v[:,0],v[:,1]-v[:,0])),f(boot(M,v[:,2]-v[:,0]))
w0=World(); w0.B=w0.band(w0.X); A0=starts(w0); sf=list(seenfiles(w0))
def run(lab,**kw):
    w=World(**kw); w.B=w.band(w.X); fr=np.flatnonzero(~np.isin(w.mod,sf)[:w.N-w.W]); A=np.random.default_rng(3).permutation(fr)[:3000]; v,s,g=three(w,A); print(f"{lab:58} pool {w.N:6} starts {len(A)} order {v[:,0].mean():.3f} all {v[:,1].mean():.3f} grown {v[:,2].mean():.3f} share {s} gain {g}",flush=True); return w
print("== near-copies taken out of the pool")
run("as registered, new draw"); run("no samename",keep=~z["samename"])
for t in (.95,.8,.6):
    near=np.zeros(n,bool)
    for back in range(1,1001): i=np.flatnonzero(w0.B[:w0.N-back,back]>=t); near[w0.P[i+back]]=True
    run(f"no problem with likeness>={t} to one of the 1000 before",keep=~near)
    if t==.8: run("  the same and no samename",keep=~near&~z["samename"])
sets=[frozenset(x) for x in w0.need]; dup=np.zeros(n,bool); last={}
for i,x in enumerate(sets):
    if x in last and i-last[x]<=1000: dup[w0.P[i]]=True
    last[x]=i
print("same needed facts as one of the 1000 before:",dup[w0.P].mean().round(3)); run("(uses the outcome) without those",keep=~dup)
print("== needed facts that show in the statement: fact f where some statement symbol goes only with proofs that use f")
Sc=S0.tocsc(); Dc=D0.tocsc(); co=(S0.T@D0).tocoo(); df=np.bincount(S0.indices,minlength=S0.shape[1]); m=(co.data==df[co.row])&(co.data>=2)&(df[co.row]>=2)
# necessary mark of a theorem inside a statement: every statement with the symbol has the fact in its proof
pf=np.unique(co.col[m]); print("facts so marked",len(pf)); D2=D0.copy().tocsc()
kill=np.zeros(n,bool); kill[pf]=True; D2=(D0@sp.diags((~kill).astype(np.float32))).tocsr(); D2.eliminate_zeros(); run("without them",Dm=D2)
print("== limits")
for W in (30,100,300,1000,3000): run(f"window {W}",W=W)
for r in (10,30,100,1000,10**6): run(f"facts used by at most {r}",rare=r)
for T in (3,5,10,20,40): v,s,g=three(w0,A0,T); print("group of",T,v.mean(0).round(3),"share",s,"gain",g,flush=True)

from lib import *
v=np.load("visible.npz"); vis=v["vis"]; s2f=v["s2f"]
V01=sp.csr_matrix((np.ones(len(vis),np.float32),(vis[:,0],vis[:,1])),shape=D0.shape); V01.data[:]=1
in_need=D0.multiply(V01); print("recorded needed facts",int(D0.sum()),"of them named in the problem's own statement",int(in_need.sum()),"; statement-named facts that are also needed: %.3f"%(in_need.sum()/V01.sum()))
w0=World(); w0.B=w0.band(w0.X); A0=starts(w0); sf=list(seenfiles(w0))
VF=V01[w0.P][:,w0.cols].tocsr(); print("in the pool: share of counted needs named in the statement %.3f"%(VF.multiply(w0.F).sum()/w0.F.sum()),"problems with at least one %.3f"%((np.asarray(VF.multiply(w0.F).sum(1)).ravel()>0).mean()))
def show(lab,w,A,T=10):
    M=w.mod[A]; q=np.array([[w.overlap(w.order(a,T)),w.overlap(w.oracle(a,T)),w.overlap(w.grown(a,T))] for a in A]); d=q[:,2]-q[:,0]
    print(f"{lab:66} pool {w.N} starts {len(A)} {q.mean(0).round(3)} share {f(boot(M,d,q[:,1]-q[:,0]))} gain {f(boot(M,d))}",flush=True); return q
def fresh(w,seed=3,m=3000): fr=np.flatnonzero(~np.isin(w.mod,sf)[:w.N-w.W]); return np.random.default_rng(seed).permutation(fr)[:m]
show("registered",w0,A0)
def world(Dm,noS=False):
    w=World(Dm=Dm); 
    if noS:
        S=w.S.copy().tocsc(); S=(S@sp.diags((~thm).astype(np.float32))).tocsr(); X=S@sp.diags(w.idf); nr=np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel()+1e-9); w.X=(sp.diags(1/nr)@X).tocsr().astype(np.float32)
    w.B=w.band(w.X); return w
thm=np.zeros(S0.shape[1],bool); thm[:len(v["thm"])]=v["thm"]
D1=(D0-in_need).tocsr(); D1.eliminate_zeros(); w=world(D1); show("needs named in the OWN statement not counted, all unseen starts",w,fresh(w,m=20000))
named=np.unique(vis[:,1]); kill=np.zeros(n,bool); kill[named]=True; print("facts ever named in a statement",len(named))
D2=(D0@sp.diags((~kill).astype(np.float32))).tocsr(); D2.eliminate_zeros(); w=world(D2); show("facts ever named in any statement not counted, all unseen starts",w,fresh(w,m=20000))
w=world(D0,True); show("chooser may not use theorem names inside statements",w,fresh(w,m=20000))
w=world(D0); show("registered rule, all unseen starts",w,fresh(w,m=20000)); al=w
# control for check2: marked facts against equally many facts of the same use, by lot
co=(S0.T@D0).tocoo(); df=np.bincount(S0.indices,minlength=S0.shape[1]); m=(co.data==df[co.row])&(df[co.row]>=2); pf=np.unique(co.col[m]); use=np.bincount(D0.indices,minlength=n)
print("marked in check2",len(pf),"of them really named in a statement",np.isin(pf,named).sum())
def drop(ix): k=np.zeros(n,bool); k[ix]=True; q=(D0@sp.diags((~k).astype(np.float32))).tocsr(); q.eliminate_zeros(); return q
w=world(drop(pf)); show("without the marked facts, all unseen starts",w,fresh(w,m=20000))
rg=np.random.default_rng(8)
for t in range(3):
    pick=[]; b=np.minimum(use,400)
    oth=np.setdiff1d(np.flatnonzero(use>0),pf); 
    for q in pf: c=oth[(use[oth]>=.8*use[q])&(use[oth]<=1.25*use[q])]; pick.append(rg.choice(c) if len(c) else q)
    w=world(drop(np.unique(pick))); show(f"control {t}: as many other facts of like use, by lot",w,fresh(w,m=20000))

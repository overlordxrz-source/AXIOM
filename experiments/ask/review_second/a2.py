"""12 domains of kind B, whole bill (questions), exact mean per domain given weights and key. Kind B's rule = one of the listed links ('holds') or a new line pair ('mislead').
Arms: fresh | links (half fresh, half links, updated) | rule5 = KEYS rule-former, <=5 words, roles unknown | links+rule5 | told line (roles unknown)"""
import sys,numpy as np
sys.argv=[sys.argv[0]]+sys.argv[1:]
sys.path.insert(0,'/Users/overlord/Projects/AXIOM/experiments/ask'); sys.dont_write_bytecode=True
import keys; from a1 import allbills,P,K
F,pr=keys.LANG['rule5']; F=F.astype(int); lines=np.array([(a*np.arange(P)+b)%P for a in range(1,P) for b in range(P)]); D=12; one=np.full(K,1/K)
class RF: # rule former, both role matchings, with 'no rule'
    def __init__(s,F,p,nr=.5): s.F=F; s.w=[[ (1-nr)*p.copy(),(1-nr)*p.copy()] for _ in (0,1)]; s.z=[[nr,nr] for _ in (0,1)]; s.e=[.5,.5]
    def dist(s,u):
        out=np.zeros(K); 
        for o in (0,1):
            q=[np.bincount(s.F[:,u[o if i==0 else 1-o]],s.w[o][i],P)+s.z[o][i]/P for i in (0,1)]; out+=s.e[o]*np.outer(*q).ravel()
        return out/out.sum()
    def learn(s,u,k):
        for o in (0,1):
            for i in (0,1): s.w[o][i]=s.w[o][i]*(s.F[:,u[o if i==0 else 1-o]]==k[i]); s.z[o][i]/=P
        t=sum(s.e[o]*np.prod([s.w[o][i].sum()+s.z[o][i] for i in(0,1)]) for o in(0,1)); s.e=[x/t for x in s.e]
def run(n,s,aff,holds,seed0=0):
    R=[]; surv=[]
    for z in range(n):
        g=np.random.default_rng([z,s,aff,holds,seed0]); a=g.integers(1,P,(s,2)); b=g.integers(0,P,(s,2)); U=np.stack([g.permutation(P)[:D] for _ in (0,1)],1)
        # recoding name -> c*u+t (shared by both names); aff 0: none, 1: shifts, 2: all 930
        CT=[(1,0)] if aff==0 else [(1,t) for t in range(P)] if aff==1 else [(c,t) for c in range(1,P) for t in range(P)]
        C=np.array(CT); r=np.repeat(np.arange(s),2*len(C)); o=np.tile(np.repeat([0,1],len(C)),s); c=np.tile(C,(2*s,1))
        A0,B0,A1,B1=a[r,0]*c[:,0],a[r,0]*c[:,1]+b[r,0],a[r,1]*c[:,0],a[r,1]*c[:,1]+b[r,1]
        key=lambda u:((A0*u[o]+B0)%P)*P+(A1*u[1-o]+B1)%P
        right=int(g.integers(len(r))); na,nb,no=g.integers(1,P,2),g.integers(0,P,2),int(g.integers(2)); W=np.full(len(r),1/len(r)); fr=.5
        arms={'rule5':RF(F,pr),'told':RF(lines,np.full(930,1/930),1e-9)}; mix=[.5,.5]; row=np.zeros((5,D)); sv=[]
        for d in range(D):
            u=U[d]; kk=key(u); k=int(kk[right]) if holds else int((na[0]*u[no]+nb[0])%P*P+(na[1]*u[1-no]+nb[1])%P)
            lk=np.bincount(kk,W,K); w=fr*one+(1-fr)*lk; q5=arms['rule5'].dist(u); w2=mix[0]*q5+mix[1]*lk
            for j,x in enumerate((one,w,q5,w2,arms['told'].dist(u))): row[j,d]=allbills(x)[0][k]
            L=lk[k]; e=fr/K; t=e+(1-fr)*L; fr=e/t; t2=mix[0]*q5[k]+mix[1]*L; mix=[mix[0]*q5[k]/t2,mix[1]*L/t2]
            W=W*(kk==k); 
            if W.sum()>0: W/=W.sum()
            else: fr=1.; mix=[1.,0.]
            sv.append((W>0).sum())
            for m in arms.values(): m.learn(u,(k//P,k%P))
        R.append(row); surv.append(sv)
    X=np.array(R); T=X.sum(2); names=['fresh','links','rule5','links+rule5','told line']
    print(f'stored {s}, recoding {aff}, links {len(r)}, holds {holds}, n {n}; links left after domain 1,2: {np.mean(surv,0)[:2].round(2)}')
    for j,m in enumerate(names): print(f'   {m:12s} total {T[:,j].mean():7.0f} +-{T[:,j].std()/n**.5:4.0f} | first domains',*X[:,j].mean(0)[:4].round().astype(int),flush=True)
if __name__=='__main__':
    n=int(sys.argv[1])
    for s,aff in ((2,0),(8,1),(64,1),(8,2),(64,2)):
        for h in (1,0): run(n,s,aff,h)

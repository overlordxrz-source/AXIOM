import sys; sys.path.insert(0,sys.argv[1]); from rv import *
from scipy.optimize import milp,LinearConstraint,Bounds
import collections
def setup(n,g):
    G=grid(n,g);I,J=pairs(len(G));POL=policies(n,g);S=surv(G,g,POL).astype(np.float32);s_,c=codes(G,g);u,inv=np.unique(c,return_inverse=True)
    SR=np.zeros((len(POL),len(u)),bool)
    for k in range(len(I)): SR[:,inv[k]]=S[:,k]>0
    return G,G/(g-1),np.arange(g)/(g-1),I,J,POL,S,u,inv,SR
def rowt(d,M,inv,nr): W=np.zeros(nr);np.maximum.at(W,inv[M],d[M]);return W
def invb(a,b):
    a=np.r_[a,0];b=np.r_[b,0];o=np.argsort(a,kind='stable');a=a[o];b=b[o];suf=np.minimum.accumulate(b[::-1])[::-1];return max(0,(b-suf[np.searchsorted(a,a-1e-12)]).max())
stat=collections.Counter()
def cert(W,SR,tie=None):
    L=np.where(SR,W,0).max(1);V=L.min()
    if V<1e-12: return V,L,None
    c=np.flatnonzero(W>=V-1e-10);A=np.unique(SR[:,c],axis=0).astype(float);A=A[[not any((A[k]<=A[i]).all() and (A[k]<A[i]).any() for k in range(len(A))) for i in range(len(A))]] if len(A)<400 else A
    m=milp(np.ones(len(c))+(0 if tie is None else 1e-4*tie.random(len(c))),constraints=LinearConstraint(A,1),integrality=np.ones(len(c)),bounds=Bounds(0,1),options=dict(time_limit=20));stat[m.status]+=1
    B=c[m.x>.5];assert SR[:,B].any(1).all();return V,L,B
for n,g in ((3,3),(3,4),(3,5),(4,3),(4,4)):
    G,X,lv,I,J,POL,S,u,inv,SR=setup(n,g);d=dpairs(X,np.ones(n),lv);W=rowt(d,np.ones(len(I),bool),inv,len(u));V,L,B=cert(W,SR);print(f'n={n} g={g} equal weights exact t: V={V:.4f}, smallest proof {len(B)}, pairs {len(I)}, share of policies optimal {np.mean(L<V+1e-9):.0%}, status {dict(stat)}',flush=True)
n,g=4,4;r=np.random.default_rng(4242);nw=lambda:r.exponential(size=n)+.05
def bw(d,M):
    best=None
    for q in range(4):
        p=[];v=0
        for z in range(4):
            m=M&(G[I,q]==z)&(G[J,q]==z);o=[(d[m&(G[I,k]==G[J,k])].max(initial=0),k) for k in range(4) if k!=q];b=min(o);p.append(b[1]);v=max(v,b[0])
        if best is None or v<best[0]-1e-12:best=(v,POL.index((q,tuple(p))))
    return best[1]
Bq=cert(rowt(dpairs(X,np.ones(4),lv),np.ones(len(I),bool),inv,len(u)),SR)[2]
for near in (1,0):
    rec=[];sz=[];foreign=[]
    for i in range(400):
        K=[np.ones(len(I),bool)]*2 if near else [(np.isin(I,k)&np.isin(J,k)) for k in (r.choice(35,r.integers(15,36),False) for _ in range(2))]
        a,b=dpairs(X,nw(),lv),dpairs(X,nw(),lv);Wa,Wb=(rowt(z,m,inv,len(u)) for z,m in zip((a,b),K));V,La,B=cert(Wa,SR,r)
        if B is None: stat['no conflict left']+=1;continue
        sz.append(len(B));Lb=np.where(SR,Wb,0).max(1);opt=Lb.min();top=Wb.max();rowsm=np.zeros(len(u),bool);rowsm[inv[K[0]|K[1]]]=1
        T=int(La.argmin());O=np.flatnonzero(La<=V+1e-9);Tb=bw(a,K[0]);low=Wb[B].min();low2=Wb[Wa>=V-1e-10].min()
        if foreign: fB=foreign[r.integers(len(foreign))]
        else: fB=B
        foreign.append(B)
        rec.append([Lb[T]-opt,Lb[T]-low,invb(Wa[rowsm],Wb[rowsm]),Lb[Tb]-opt,Lb[Tb]-low,Lb[Tb],Lb[Tb]-Wb[fB].min(),Lb[Tb]-Wb[Bq].min(),Lb[Tb]-low2,Lb[O].mean()-opt,Lb[O].min()-opt,opt,Lb.mean()-opt]);rec[-1]=[z/top for z in rec[-1]]
    o=np.array(rec);nm=['excess, first minimax policy','gap (same)','inversion','excess, branchwise-best policy','gap (same)','no proof: its own loss','gap with ANOTHER problem\'s proof','gap with the equal-weight proof','gap using all rows >=V','excess, average optimal policy','excess, luckiest optimal policy','target optimum','excess, random policy']
    print(f'--- {"same lists" if near else "other lists"}: {len(o)} transfers, sizes {sorted(collections.Counter(sz).items())}');[print(f'   {x}: median {v:.3f}, mean {w:.3f}') for x,v,w in zip(nm,np.median(o,0),o.mean(0))]
    for e,gp,t in ((0,1,'first'),(3,4,'branchwise')): z=o[:,e]<1e-9;print(f'   {t}: truly optimal {z.sum()} of {len(o)} ({z.mean():.0%}), certified {int((o[z,gp]<1e-9).sum())}; gap<excess {int((o[:,gp]<o[:,e]-1e-9).sum())}, gap>inversion {int((o[:,gp]>o[:,2]+1e-9).sum())}')
    print('   gap below own loss (lower bound>0): own %.0f%%, foreign %.0f%%'%(100*np.mean(o[:,4]<o[:,5]-1e-9),100*np.mean(o[:,6]<o[:,5]-1e-9)),'milp',dict(stat),flush=True)

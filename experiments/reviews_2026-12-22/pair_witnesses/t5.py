import sys; sys.path.insert(0,sys.argv[1]); from rv import *
from scipy.optimize import minimize_scalar
def setup(n,g):
    G=grid(n,g);I,J=pairs(len(G));POL=policies(n,g);S=surv(G,g,POL).astype(np.float32);s_,c=codes(G,g);u,inv=np.unique(c,return_inverse=True);return G,G/(g-1),np.arange(g)/(g-1),I,J,POL,S,u,inv
def rowt(d,M,inv,nr): W=np.zeros(nr);np.maximum.at(W,inv[M],d[M]);return W
def invb(a,b):
    a=np.r_[a,0];b=np.r_[b,0];o=np.argsort(a,kind='stable');a=a[o];b=b[o];suf=np.minimum.accumulate(b[::-1])[::-1];return max(0,(b-suf[np.searchsorted(a,a-1e-12)]).max())
# P5 on the note's grid, thresholds in eighths
G,X,lv,I,J,POL,S,u,inv=setup(3,3);TH=np.arange(9)/8;Lam=[np.array(w)/16 for w in ((4,2,1),(1,1,1),(1,2,6))]
def dg(X,l,TH=TH):
    e=np.zeros(len(I))
    for t in TH:C=costs(X,l,t);e=np.maximum(e,np.maximum(C[I],C[J]).min(1))
    return e
D=[dg(X,l) for l in Lam];tot=zero=vac=vacd=viol=iv0=vacsc=vacpair=0;tr=0;worstexc=0
for mask in range(1,1024):
    k=[z for z in range(10) if mask>>z&1];M=np.isin(I,k)&np.isin(J,k);W=[rowt(d,M,inv,len(u)) for d in D];L=[(S[:,M]*d[M]).max(1) for d in D]
    for a in range(3):
        for b in range(3):
            if a==b: continue
            tot+=1;delta=abs(W[a]-W[b]).max();top=W[b].max();topa=W[a].max();ex=max(0,(L[b][L[a]<=L[a].min()+1e-12]).max()-L[b].min())
            if top<1e-12: zero+=1;continue
            vac+=2*delta>=top-1e-12;viol+=ex>2*delta+1e-12;vacd+=delta>=max(top,topa)-1e-12
            f=lambda s:abs(s*W[a]-W[b]).max(); ss=min(f(s) for s in np.r_[0,[W[b][i]/W[a][i] for i in np.flatnonzero(W[a]>1e-12)],np.linspace(.02,8,400)]);vacsc+=2*ss>=top-1e-12
            iv0+=invb(W[a],W[b])<1e-12
print(f'P5: {tot} transfers, {zero} without conflict; 2delta>=top in {vac} = {vac/(tot-zero):.1%} of the rest; violated {viol}; the per-policy bound |Ls-Lt|<=delta, which the checker also asserts, could not fail in {vacd} ({vacd/(tot-zero):.1%}); after the best common rescaling 2delta>=top in {vacsc} ({vacsc/(tot-zero):.1%}); inversion zero {iv0}')
# sweep: size of the weight change, 4 prices 4 levels, all lists
G,X,lv,I,J,POL,S,u,inv=setup(4,4);r=np.random.default_rng(8);allM=np.ones(len(I),bool)
def bw(d):
    best=None
    for q in range(4):
        p=[];v=0
        for z in range(4):
            m=(G[I,q]==z)&(G[J,q]==z);o=[(d[m&(G[I,k]==G[J,k])].max(initial=0),k) for k in range(4) if k!=q];b=min(o);p.append(b[1]);v=max(v,b[0])
        if best is None or v<best[0]-1e-12:best=(v,POL.index((q,tuple(p))))
    return best
for eps in (.02,.05,.1,.2,.3,.5,1.,None):
    out=[]
    for _ in range(300):
        l=r.exponential(size=4)+.05;l2=l*np.exp(eps*r.uniform(-1,1,4)) if eps else r.exponential(size=4)+.05
        a,b=dpairs(X,l,lv),dpairs(X,l2,lv);Wa,Wb=rowt(a,allM,inv,len(u)),rowt(b,allM,inv,len(u));z=bw(a)[1];Lb=(S*b).max(1);top=b.max();ex=Lb[z]-Lb.min();c=min(2*abs(s*Wa-Wb).max() for s in np.linspace(.2,5,481))
        out.append((ex/top,2*abs(Wa-Wb).max()/top,c/top,invb(Wa,Wb)/top,(Lb[z])/top))
    o=np.array(out);print(f'weights changed by up to {"independent" if eps is None else f"{eps:.0%} (log)"}: median excess {np.median(o[:,0]):.3f}, 2delta {np.median(o[:,1]):.3f}, 2delta after one rescaling {np.median(o[:,2]):.3f}, inversion {np.median(o[:,3]):.3f}; 2delta below top {np.mean(o[:,1]<1-1e-9):.0%}; 2delta below the policy\'s own loss {np.mean(o[:,1]<o[:,4]-1e-9):.0%}; violations {int((o[:,0]>o[:,1]+1e-9).sum())} {int((o[:,0]>o[:,3]+1e-9).sum())}; inv/2delta {np.median(o[:,3]/o[:,1]):.2f}',flush=True)

# main numbers with right/wrong answers: search run (6000) + fresh confirming run (6000) at the chosen number and 7% below
from common import *
import json,sys
n=int(sys.argv[1]); m=int(sys.argv[2]); G=json.load(open('norm.json')); t0=time.time(); out={}
for i,c in enumerate(CASES):
    g=G[f'{c}{n}{m}']; Ks=np.unique(np.r_[np.arange(5,max(6,int(g*.55)),max(1,int(g*.05))),np.round(g*np.exp(np.linspace(-.4,.4,25)))].astype(int)); Ks=Ks[Ks<=3400]
    p,_=simbin([c],n,m,Ks,6000,[31,n,m,i]); w=VERD.index(WANT[c]); K=int(np.ceil(cross(Ks,p[c][:,w])))
    lowstop=p[c][:,2].max() if WANT[c]=='pass' else np.nan; kst=Ks[p[c][:,2].argmax()]
    q,_=simbin([c],n,m,[int(round(K*.93)),K],6000,[77,n,m,i]); a=q[c][1]; b=q[c][0]
    out[f'{c}{n}{m}']=dict(K=K,norm=g,P=a.tolist(),Pbelow=b.tolist(),maxstop=float(lowstop),maxstopK=int(kst))
    print(f'{c} n{n} m{m}: K={K} (normal {g:.0f}) fresh run at K: '+' '.join(f'{v} {x:.4f}' for v,x in zip(VERD,a))+f' | at .93K wanted {b[w]:.3f} | highest stop chance at any smaller K {lowstop:.4f} at {kst}  [{time.time()-t0:.0f}s]',flush=True)
json.dump(out,open(f'main_{n}_{m}.json','w'))

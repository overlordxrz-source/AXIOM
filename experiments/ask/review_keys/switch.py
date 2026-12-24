# the secret line changes after domain 6 (an old rule that misleads). What happens to the arm as coded, and to one that allows for change?
import sys
from sim import *
n=int(sys.argv[1]); F,p=L[5]; res={a:[] for a in ('fresh','as coded','allows change','starts anew at 7')}
for i in range(n):
    g=np.random.default_rng([9,i]); f1,f2=rules('line',g),rules('line',g); U=np.stack([g.permutation(P)[:D] for _ in (0,1)],1)
    for a in res:
        post=[p*.5,p*.5]; z=[.5,.5]; o=[]
        for d in range(D):
            u=[int(x) for x in U[d]]; k=(f1 if d<6 else f2)(u)
            if a=='starts anew at 7' and d==6: post=[p*.5,p*.5]; z=[.5,.5]
            if a=='allows change' and d:
                for h in (0,1): t=post[h].sum()+z[h]; post[h]=.95*post[h]/t+.05*.5*p; z[h]=.95*z[h]/t+.05*.5
            q=[one,one] if a=='fresh' else [np.bincount(F[:,u[h]],post[h],P)+z[h]*one for h in (0,1)]
            o.append(bill(*(x/x.sum() for x in q),k))
            for h in (0,1): post[h]=post[h]*(F[:,u[h]]==k[h]); z[h]/=P
        res[a].append(o)
for a,x in res.items():
    x=np.array(x); T=x[:,6:].sum(1); print('switch',a,n,f'domains 7-12 {T.mean():.0f} +-{1.96*T.std()/n**.5:.0f}','|',*(f'{y:.0f}' for y in x.mean(0)))

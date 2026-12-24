from sim import *
X=np.array([life('line',np.random.default_rng([88,i])) for i in range(600)]).sum(2); I={a:j for j,a in enumerate(ARMS)}
for a in ('analogy','nev+ana','never'):
    for b in ('rule5','rule7'):
        r=X[:,I[a]].mean()/X[:,I[b]].mean(); g=np.random.default_rng(1); bs=[(lambda q:X[q,I[a]].mean()/X[q,I[b]].mean())(g.integers(0,600,600)) for _ in range(1000)]
        d=X[:,I[a]].mean()-X[:,I[b]].mean(); raw=2*{'rule5':592928,'rule7':142150688}[b]; mer={'rule5':26496,'rule7':284652}[b]
        print(a,'/',b,f'{r:.2f} [{np.quantile(bs,.025):.2f}, {np.quantile(bs,.975):.2f}] saved {d:.0f}; evaluations per question saved raw {raw/d:.0f}, merged {mer/d:.1f}')

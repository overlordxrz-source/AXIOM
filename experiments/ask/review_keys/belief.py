from sim import *
F,p=L[5]
for kind in ('square','re-dealt','line'):
    o=[]
    for i in range(400):
        g=np.random.default_rng([12,i]); f=rules(kind,g); U=np.stack([g.permutation(P)[:D] for _ in (0,1)],1); w=p*.5; z=.5; r=[]
        for d in range(D):
            k=f([int(x) for x in U[d]]); w=w*(F[:,U[d][0]]==k[0]); z/=P; r.append(z/(z+w.sum()))
        o.append(r)
    o=np.array(o); print(kind,'belief in no rule after 1..12 solved, one half: mean',*o.mean(0).round(2),'share of lives above .99 at the end',(o[:,-1]>.99).mean())

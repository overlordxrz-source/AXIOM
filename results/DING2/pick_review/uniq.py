# is choosing by leave-one-out helped or hurt by repeated examples?  pick chosen on all examples vs on the distinct ones only; and pick on 40 distinct examples
from rivals import *
def ch(x,lab,xs):
    c=lab.max()+1; Y=np.eye(c)[lab[xs]]; sc={b:loo(ridge(k,xs,Y)[1],Y,lab[xs]) for b,k in K.items()}; b=max(sc,key=sc.get); p=ridge(K[b],x,np.eye(c)[lab[x]])[0].argmax(1); p[x]=lab[x]; return (p==lab).mean(),b
for f in 'AB':
    r=[]
    for s in range(3):
        g=np.random.default_rng([5,s])
        for nm,lab in (famA(g) if f=='A' else famB(g)):
            for _ in range(40):
                x=g.integers(N,size=40); a=ch(x,lab,x); b=ch(x,lab,np.unique(x)); r.append((a[0],b[0],a[1]=='table',b[1]=='table'))
    print(f,'chosen on all / on distinct examples: %.3f %.3f | table chosen %.2f %.2f'%tuple(np.mean(r,0)))

import json,math,numpy as np
from itertools import product
def rk(v): v=np.asarray(v,float); return np.array([(v<x).sum()+((v==x).sum()+1)/2 for x in v])
def sp(a,b): return np.corrcoef(rk(a),rk(b))[0,1]
L=lambda p:[json.loads(l) for l in open(p)]
R=L('results/X3/main/run.jsonl'); B={r['seed']:r for r in R if r['kind']=='body'}; F={(r['seed'],r['table']):r for r in R if r['kind']=='fit'}
ok=[s for s in B if B[s]['held']>=.99]; q=[B[s]['Q'] for s in ok]; a=np.array([F[s,'Z48']['held'] for s in ok]); b=np.array([F[s,'Z4xZ12']['held'] for s in ok])
o=sorted(range(19),key=lambda i:(q[i],ok[i])); print('X3',len(ok),sp(q,a),sp(q,b),sp([B[s]['N'] for s in ok],a+b),a[o[-9:]].mean()-a[o[:9]].mean())
g=np.random.default_rng(7); bs=[sp(np.array(q)[i],a[i]) for i in g.integers(0,19,(4000,19))]; print('boot CI rho',np.percentile(bs,[2.5,97.5]),'share>.2',np.mean(np.array(bs)>.2),'share>=.5',np.mean(np.array(bs)>=.5))
R=L('results/X3b/main/run.jsonl'); BB={r['seed']:r for r in R if r['kind']=='body'}; V=[s for s in BB if BB[s]['held']>=.99]
TG=[(t,s) for t in('Z48','Z4xZ12') for s in range(3501,3505)]; f={(r['body'],r['table'],r['target']):r for r in R if r['kind']=='fit'}
H=np.array([[f[b,t,s]['held'] for t,s in TG] for b in V]); T=np.array([[max(v for k,v in f[b,t,s]['curve'] if k<=500) for t,s in TG] for b in V]); Z=np.array([[f[b,t,s]['ran'] for t,s in TG] for b in V])
def sel(i): p=T[i].argmax(0); return H[i][p,range(8)]
al=list(range(9)); s=sel(al); print('X3b V1',sp(T[:,:4].ravel(),H[:,:4].ravel()),sp(T[:,4:].ravel(),H[:,4:].ravel()),'sel',s.mean(),'best',H.max(0).mean(),'avg',H.mean())
T5=np.array([[dict(map(tuple,f[b,t,s]['curve'])).get(500,f[b,t,s]['curve'][-1][1]) for t,s in TG] for b in V]); print('V1 with value AT 500',sp(T5[:,:4].ravel(),H[:,:4].ravel()),sp(T5[:,4:].ravel(),H[:,4:].ravel()),'same picks',(T5.argmax(0)==T.argmax(0)).all())
def share(H,detail=False):
    D=H.copy(); D[:,:4]-=D[:,:4].mean(); D[:,4:]-=D[:,4:].mean(); nb,nt=D.shape
    r,c=D.mean(1),D.mean(0); mb=nt*(r**2).sum()/(nb-1); mt=nb*(c**2).sum()/(nt-2); e=((D-r[:,None]-c)**2).sum()/((nb-1)*(nt-1)); vb=max(0,(mb-e)/nt); vt=max(0,(mt-e)/nb)
    return (vb/(vb+vt+e),mb/e) if detail else vb/(vb+vt+e)
sh,Fr=share(H,True); print('share',sh,'F',Fr)
x=g.f(8,56,400000); Fl,Fu=Fr/np.percentile(x,97.5),Fr/np.percentile(x,2.5); print('F CI share',(Fl-1)/(Fl+7),(Fu-1)/(Fu+7),'p(F)',np.mean(x>=Fr))
print('boot bodies share',np.percentile([share(H[i]) for i in g.integers(0,9,(4000,9))],[2.5,50,97.5]))
for drop in ((3410,),(3403,),(3410,3403)): i=[j for j in al if V[j] not in drop]; print('without',drop,'sel',sel(i).mean(),sel(i).min(),'avg',H[i].mean())
lo=[H[np.argmax((T.sum(1)-T[:,j])) ,j] for j in range(8)]; pk=[V[np.argmax((T.sum(1)-T[:,j]))] for j in range(8)]; print('leave-one-target-out body by other trials',np.mean(lo),pk)
print('body means',dict(zip(V,H.mean(1).round(3))),'steps mean',Z.mean(),'single fits best at 2000',sum(f[b,t,s]['step']==2000 for b in V for t,s in TG),'ran 2000',(Z==2000).sum())
# gain of continuing from 1500->2000 in validation among unfinished
print('cost',np.mean([np.minimum(Z[:,j],500).sum()+max(0,Z[T[:,j].argmax(),j]-500) for j in range(8)]))
# ceiling: perfect readout of stable body quality vs one fit; power of X3 rules
for ic in (.17,.34,.5):
    o=[]
    for _ in range(20000):
        u=g.normal(size=19); o.append(np.corrcoef(rk(u),rk(u*ic**.5+g.normal(size=19)*(1-ic)**.5))[0,1])
    o=np.array(o); print('ICC',ic,'ceiling r',ic**.5,'P(rho>=.5)',(o>=.5).mean(),'P(killed<.2)',(o<.2).mean())

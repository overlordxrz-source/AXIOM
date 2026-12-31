import numpy as np
z=np.load('../deciding.npz');info=z['info'];S={'1-5':slice(0,5),'6-10':slice(5,10),'11-20':slice(10,20),'1-20':slice(0,20),'other':slice(20,25)}
b=lambda a,j=1,c=1:z[a][:,:,j]+c*z[a][:,:,3]
B=np.random.default_rng(1).integers(0,20,(4000,20))
def ci(v): m=v[B].mean(1);return f'{np.exp(v.mean()):.2f} [{np.exp(np.quantile(m,.025)):.2f},{np.exp(np.quantile(m,.975)):.2f}]'
def ratio(x,y): r=x[B].sum(1)/y[B].sum(1);return f'{x.sum()/y.sum():.2f} [{np.quantile(r,.025):.2f},{np.quantile(r,.975):.2f}]'
R='random within size'
for a,r,c in (('kinds',R,1),('kinds',R,0),('frozen best order',R,0),('kinds, adapting',R,1),('own laws','sorting',1),('own laws','sorting',0),(R,'sorting',0),('kinds','frozen best order',0)):
  for n,s in S.items():
    x,y=b(a,1,c)[:,s],b(r,1,c)[:,s]
    print(f'{a}/{r} think*{c} worlds {n}: geomean',ci(np.log(x/y).mean(1)),'| sums',ratio(x.sum(1),y.sum(1)),f'| share worlds better {(x<y).mean():.2f}')
x,y=b('kinds')[:,10:20].ravel(),b(R)[:,10:20].ravel();o=np.argsort(y)
print('by difficulty (random order bill quintile), worlds 11-20: mean bill random, share of all bill, kinds/random geomean, sums')
for q in np.array_split(o,5): print(f'{y[q].mean():9.0f} {y[q].sum()/y.sum():.2f} {np.exp(np.log(x[q]/y[q]).mean()):.2f} {x[q].sum()/y[q].sum():.2f}')
print('per world number sum ratio',np.round(b('kinds')[:,:20].sum(0)/b(R)[:,:20].sum(0),2))
print('per world number mean bills kinds',b('kinds')[:,:20].mean(0).round(),'random',b(R)[:,:20].mean(0).round())
print('thinking kinds per world',z['kinds'][:,:,3].mean(0).round())
c=np.cumsum(b('kinds')[:,:20].mean(0)-b(R)[:,:20].mean(0));print('cumulated loss',c.round())
print('price of look-up p: kinds/random 11-20, own/sorting 11-20, whole life sums')
for p in (0,.1,.25,.5,1,2,3,5,10): print(p,ci(np.log(b('kinds',1,p)/b(R,1,p))[:,10:20].mean(1)),ci(np.log(b('own laws',1,p)/b('sorting',1,p))[:,10:20].mean(1)),ratio(b('kinds',1,p)[:,:20].sum(1),b(R)[:,:20].sum(1)))
for j,q in enumerate((80,95,99)): print(q,'kinds/random 11-20 geomean',ci(np.log(b('kinds',j)/b(R,j))[:,10:20].mean(1)),'sums',ratio(b('kinds',j)[:,10:20].sum(1),b(R,j)[:,10:20].sum(1)),'free thinking',ci(np.log(b('kinds',j,0)/b(R,j))[:,10:20].mean(1)),'frozen',ci(np.log(b('frozen best order',j,0)/b(R,j))[:,10:20].mean(1)))
print('goal quantiles',np.quantile(info[:,:,1],[0,.1,.25,.5,.75,.9,1]))

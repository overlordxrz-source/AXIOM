"""Learner with thinking billed as it occurs (life.py adds the thinking of the whole world, up to 99%, to the bill at 80% and 95%), against the fair rivals."""
import numpy as np
z=np.load('deciding_life2.npz');A=list(z['arms']);Z=z['Z'];d=np.load('../deciding.npz');q=np.load('deciding_rules.npz');N=list(q['names'])
k=A.index('kinds as was');K=Z[:,:,k,7+2];K0=Z[:,:,k,2];print('my rerun equals deciding.npz: kinds 95%',np.array_equal(K0,d['kinds'][:,:,1]),'80%',np.array_equal(Z[:,:,k,1],d['kinds'][:,:,0]),'old random',np.array_equal(Z[:,:,0,2],d['random within size'][:,:,1]))
B=np.random.default_rng(2).integers(0,20,(4000,20))
def g(v): v=v.mean(1);m=v[B].mean(1);return f'{np.exp(v.mean()):.2f} [{np.exp(np.quantile(m,.025)):.2f},{np.exp(np.quantile(m,.975)):.2f}]'
def s(x,y): x,y=x.sum(1),y.sum(1);r=x[B].sum(1)/y[B].sum(1);return f'sums {x.sum()/y.sum():.2f} [{np.quantile(r,.025):.2f},{np.quantile(r,.975):.2f}]'
S=slice(10,20);sh=[N.index(f'random@{i}') for i in (1,2,3,4,6,7,8)];X=q['Z'][:,:,:,3];avg=np.exp(np.log(X[:,:,sh]).mean(2));am=X[:,:,sh].mean(2)
f=X[:,:,N.index('frozen')]
rr=Z[:,:,A.index('rule'),2];old=Z[:,:,0,2]
th=K-K0
print('thinking up to 95% in worlds 11-20',th[:,S].mean().round(),'billed in life.py',d['kinds'][:,S,3].mean().round(),'; up to 80%',(Z[:,S,k,8]-Z[:,S,k,1]).mean().round())
for n,x in (('as registered',d['kinds'][:,:,1]+d['kinds'][:,:,3]),('billed as it occurs',K),('thinking free',K0)):
  print(n);print('  / registered shuffle, 11-20',g(np.log(x/old)[:,S]),s(x[:,S],old[:,S]));print('  / typical shuffle (7 others)',g(np.log(x[:,S]/avg)),s(x[:,S],am));print('  / "length 2: three letters first"',g(np.log(x/rr)[:,S]),s(x[:,S],rr[:,S]),'worlds better',(x<rr)[:,S].mean())
  print('  whole life 1-20 / shuffle',s(x[:,:20],old[:,:20]),'/ rule',s(x[:,:20],rr[:,:20]),'; other family / shuffle',g(np.log(x/old)[:,20:]),s(x[:,20:],old[:,20:]),'/ rule',g(np.log(x/rr)[:,20:]))
print('rule / frozen order 11-20',g(np.log(rr[:,S]/f)),s(rr[:,S],f)); print('rule / shuffle',g(np.log(rr/old)[:,S]),s(rr[:,S],old[:,S]),'; whole life',s(rr[:,:20],old[:,:20]),'other family',g(np.log(rr/old)[:,20:]),s(rr[:,20:],old[:,20:])); print('rule / typical shuffle',g(np.log(rr[:,S]/avg)),s(rr[:,S],am)); print('shuffles, geomean to the registered one',[round(float(np.exp(np.log(X[:,:,i]/X[:,:,0]).mean())),2) for i in sh],'typical',g(np.log(avg/X[:,:,0])))
for i in sh: print(f'kinds (as registered) / {N[i]}',g(np.log((d["kinds"][:,S,1]+d["kinds"][:,S,3])/X[:,:,i])))
E=np.array_split(np.argsort(old[:,S].ravel()),4)
print('by hardness quarter: share of bill, kinds/shuffle, rule/shuffle',[(round(old[:,S].ravel()[e].sum()/old[:,S].sum(),2),round(float(np.exp(np.log(K[:,S].ravel()[e]/old[:,S].ravel()[e]).mean())),2),round(float(np.exp(np.log(rr[:,S].ravel()[e]/old[:,S].ravel()[e]).mean())),2)) for e in E])
l=np.log(K/old)[:,S].ravel();print('spread of kinds/shuffle per world',np.round(np.exp(np.quantile(l,[.05,.1,.25,.5,.75,.9,.95])),2))

import numpy as np
z=np.load('deciding_life2.npz');A=list(z['arms']);Z=z['Z'];B=np.random.default_rng(4).integers(0,20,(4000,20))
for nm,S in (('1-10',slice(0,10)),('11-20',slice(10,20))):
  for c,o in (('all charged',9),('checks only',2)):
    x,y=Z[:,S,A.index('big 8 lex'),o],Z[:,S,A.index('lex'),2];v=np.log(x/y).mean(1);m=v[B].mean(1);print('repaired own laws / sorting, 95%, worlds',nm,c,f'{np.exp(v.mean()):.2f} [{np.exp(np.quantile(m,.025)):.2f},{np.exp(np.quantile(m,.975)):.2f}] sums {x.sum()/y.sum():.2f}')
r=np.array([6625/932,8556/1773,79601/936,506/280,6852/936,19189/1572]);print('blind pairs / sorting at 80% per world',r.round(1),'geomean',np.exp(np.log(r).mean()).round(1),'median',np.median(r).round(1),'without the third',np.exp(np.log(np.delete(r,2)).mean()).round(1))

import json,numpy as np
from experiments import x2_run as X
P=np.load('results/X4a/main/predictions.npz'); N=48
for a,bs in (('untrained',range(4600,4608)),('mid',range(4300,4308)),('rotor',(4104,4105,4106))):
  o=[]
  for b in bs:
    for s in (4501,4502):
      T=X.tables(s)['Z48']; p=P[f'{a}_{b}_Z48_{s}'].reshape(N,N); i=np.random.default_rng(s+1).permutation(N*N)[:921]; g=np.zeros((N,N),bool); g.flat[i]=True; gs=g|g.T
      u=~gs
      # does the predicted answer already occur in row x or row y of the given cells?
      used=np.zeros((N,N),bool)
      for x in range(N): used[x,T[x][gs[x]]]=True
      X_,Y_=np.where(u); o.append((used[X_,p[X_,Y_]]|used[Y_,p[X_,Y_]]).mean())
  print(a,'share of unmirrored predictions ruled out by the Latin property of given cells',np.round(np.mean(o),3))

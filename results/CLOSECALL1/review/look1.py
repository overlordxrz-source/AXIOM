import sys; sys.path.insert(0,'experiments/CLOSECALL1')
import numpy as np, closejudge as J
d,t,f,text,R=J.load('deciding'); print(d.shape,t.shape,R)
F=np.unique(f); np.set_printoptions(linewidth=200,precision=2,suppress=True)
x=np.load('results/CLOSECALL1/deciding.npz')['x']
for g in F: print(f'{g:14s}',(f==g).sum(),'mean d',d[f==g].mean(0),'mean|d|',np.abs(d[f==g]).mean(0),'sd|d|',np.abs(d[f==g]).std(0),'text',round(text[f==g].mean(),2))
print('one-sidedness: share of kinds with >90% files one side',[(np.mean([max((d[f==g][:,j]>0).mean(),(d[f==g][:,j]<0).mean())>.9 for g in F])).round(2) for j in range(6)])
for j in range(6):
  v=np.concatenate([x[f==g][:,:,j].ravel() for g in F]); w=np.concatenate([np.full(200*(f==g).sum(),1/(f==g).sum()) for g in F]); o=np.argsort(v); m=v[o][np.searchsorted(np.cumsum(w[o]),w.sum()/2)]
  print(R[j],'median',m,'ties',((w*(v==m)).sum()/w.sum()).round(3),'by kind',[round(float((x[f==g][:,:,j]==m).mean()),2) for g in F])
# near duplicates: per file nearest neighbour in x (raw race numbers as sorted multiset) and traits
S=np.sort(x,1).reshape(len(x),-1); S=(S-S.mean(0))/(S.std(0)+1e-9)
q=np.zeros(len(x)); nn=np.zeros(len(x),int)
D2=(S**2).sum(1)[:,None]+(S**2).sum(1)[None]-2*S@S.T; np.fill_diagonal(D2,1e18); nn=D2.argmin(1); dist=np.sqrt(np.maximum(D2.min(1),0)/S.shape[1])
print('nearest file by race profile: same kind',(f[nn]==f).mean().round(3),'very near (<.05 sd)',{g:round(float((dist[f==g]<.05).mean()),2) for g in F})
print('very near and other kind',[(a,b) for a,b in zip(f[(dist<.1)&(f[nn]!=f)],f[nn][(dist<.1)&(f[nn]!=f)])][:20])
print('identical d in all six races: files that share d with another',{g:int(sum((d[f==g][:,None]==d[f==g][None]).all(2).sum(1)>1)) for g in F})

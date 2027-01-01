import numpy as np, glob
def q(B,i,j=0): r=np.random.default_rng(0).integers(0,len(B),(10000,len(B))); d=B[r,i].sum(1)/B[r,j].sum(1); return f'{B[:,i].sum()/B[:,j].sum():.4f} [{np.quantile(d,.025):.3f}, {np.quantile(d,.975):.3f}]'
F={int(f.split('_')[1]):np.load(f) for f in glob.glob('floor_*.npy')}; B=np.concatenate([F[a] for a in sorted(F)]); ids=np.concatenate([np.arange(a,a+len(F[a])) for a in sorted(F)]); lo=np.load('low.npy')
print('floor worlds',len(B),'hindsight',q(B,1),'told greedy',q(B,2),'better',q(B,3),'valued',B[:,7].sum()/B[:,8].sum()); print('limit above an achieved bill:',(lo[ids,1]>B[:,3]).sum(),'same S',(lo[ids,0]==B[:,0]).all(),'limit on these worlds',lo[ids,1].sum()/B[:,0].sum())
print('lower limit, 120',q(lo,1),'reading',q(lo,3),'limit/reading',lo[:,1].sum()/lo[:,3].sum(), 'max(reading,limit)', np.maximum(lo[:,1],lo[:,3]).sum()/lo[:,0].sum())
P=np.concatenate([np.load(f'probe2_{a}_{a+30}.npy') for a in (0,30,60,90)]); print('E',len(P),q(P,1),'useless part',q(P,2),'cheaper in',(P[:,1]<P[:,0]).sum()); h=P[60:]; print('E on worlds 60-119',q(h,1))

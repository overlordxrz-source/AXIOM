"""1e-7 again with own program; k=2 averaged over prices in the tenfold 1e-5..1e-6"""
import numpy as np, time
from multiprocessing import Pool
import dp
F={'flat':dp.flat,'peak':dp.peak}
def job(a):
    d,k,C,c=a; return dp.solve(c,dp.one,F[d])/c if k is None else 2*dp.solve(c,dp.lead(k,C),F[d])/c
if __name__=='__main__':
    t0=time.time(); J=[(d,k,C,1e-7) for d,k,C in (('flat',None,0),('flat',.5,.8),('flat',.75,.8),('flat',2,.8),('peak',None,0),('peak',.5,.8))]
    cs=10**-(5+(np.arange(8)+.5)/8); J2=[('flat',k,.8,c) for c in cs[::-1] for k in (None,1,2)]
    with Pool(6) as P: R=dict(zip(J+J2,P.map(job,J+J2,1)))
    for j in J: print(j, round(R[(j[0],None,0,1e-7)]-R[j],4), 'bill',round(R[j],3))
    for k in (1,2): s=[R['flat',None,.8,c]-R['flat',k,.8,c] for c in cs]; print('k',k,'eight prices in 1e-5..1e-6',np.round(s,4),'mean',round(np.mean(s),4))
    print(time.time()-t0)

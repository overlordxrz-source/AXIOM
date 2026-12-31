"""size relations as shares: thresholds that follow the price; fixed relations about size only (bands, noisy); split of tries / loss and by d"""
import numpy as np, time
from multiprocessing import Pool
import dp
def cutrel(t,q): return (lambda x:1-q+(2*q-1)*(np.abs(x)<t)),(t,)
def band(b,q):  # answer A if floor(log_b |d|) is even: a FIXED relation, says nothing about the sign
    g=lambda x:np.where(np.floor(np.log(np.maximum(np.abs(x),1e-300))/np.log(b))%2==0,q,1-q); return g,tuple(b**-float(j) for j in range(1,40) if b**-float(j)>1e-7)
def job(a):
    kind,par,c=a
    if kind=='none': return dp.solve(c,dp.one,dp.flat)/c
    g,cu=(cutrel(par[0]*c**(1/3),par[1]) if kind=='cut' else band(*par)); return (dp.solve(c,g,dp.flat,cu)+dp.solve(c,lambda x:1-g(x),dp.flat,cu))/c
if __name__=='__main__':
    t=time.time(); C=(1e-4,1e-5,1e-6)
    R=[('none',0)]+[('cut',(s,1.)) for s in (1,1.5,2,3)]+[('cut',(1.5,.9)),('cut',(2,.9))]+[('band',(4,1.)),('band',(8,1.)),('band',(8,.9))]
    J=[(*r,c) for c in (1e-6,3.16e-6,1e-5,1e-4) for r in R]
    with Pool(6) as P: G=dict(zip(J,P.map(job,J,1)))
    for r in R:
        print(r,*(f"c={c:.1e}: {G[('none',0,c)]-G[(*r,c)]:8.3f} tries, share {1-G[(*r,c)]/G[('none',0,c)]:.4f} |" for c in (1e-4,1e-5,3.16e-6,1e-6)))
    print(time.time()-t)

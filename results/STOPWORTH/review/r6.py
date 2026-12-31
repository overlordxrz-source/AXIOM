"""an answer impossible at a tie: names the winner for certain with chance .4|d|^k, silent otherwise (when heard: no tries, no loss)"""
import numpy as np
from multiprocessing import Pool
import dp
def job(a): k,c=a; return dp.solve(c,dp.one if k is None else (lambda x:1-.4*np.abs(x)**k),dp.flat)/c
if __name__=='__main__':
    C=(1e-3,1e-4,1e-5,1e-6); J=[(k,c) for c in C[::-1] for k in (None,1,2)]
    with Pool(6) as P: R=dict(zip(J,P.map(job,J,1)))
    for k in (1,2): print('certain winner with chance .4|d|^%d, else silent; tries saved at 1e-3..1e-6:'%k,[round(R[None,c]-R[k,c],3) for c in C],'share',[round(1-R[k,c]/R[None,c],4) for c in C])

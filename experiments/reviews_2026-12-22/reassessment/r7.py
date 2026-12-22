# told the formula (six-bit parity, 30 bits), search ALL 593,775 sets against random examples. No partial test, no equations.
import itertools, time, numpy as np
C=np.array(list(itertools.combinations(range(30),6)),np.int8); need=[]; t=time.process_time(); tests=[]
for seed in range(20):
    r=np.random.default_rng(seed); S=np.sort(r.permutation(30)[:6]); alive=np.arange(len(C)); n=0; w=0
    while len(alive)>1:
        x=r.integers(0,2,30); w+=len(alive); alive=alive[(x[C[alive]].sum(1)&1)==(x[S].sum()&1)]; n+=1
    assert (C[alive[0]]==S).all(); need.append(n); tests.append(w)
print('candidates',len(C),'| random examples until one set is left: mean %.1f, max %d | candidate tests %.0f | cpu s per problem %.2f'%(np.mean(need),max(need),np.mean(tests),(time.process_time()-t)/20))
# order only, right/wrong answers about the WHOLE set only: the exponent moves
from math import lgamma
def guess(p,k,n=200000,rng=np.random.default_rng(1)):
    """mean place of the truth when joint candidates are tried in order of probability; k unknowns, each drawn from p. exact by enumeration for small k"""
    P=np.array(p); q=P.copy()
    for _ in range(k-1): q=np.sort((q[:,None]*P[None]).ravel())[::-1]
    return (q*np.arange(1,len(q)+1)).sum()
n=30; z=1/np.arange(1,n+1)**1.5; z/=z.sum(); u=np.full(n,1/n)
print('k unknowns, 30 options each, only the whole guess is checked:')
for k in (1,2,3,4,5): a,b=(guess(u,k),guess(z,k)); print(k,'no knowledge %.0f | same check, learned frequencies %.1f | saving %.1f | exponent %.2f -> %.2f'%(a,b,a/b,np.log(a)/np.log(n),np.log(b)/np.log(n)))

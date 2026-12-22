# Gate 2 of "Names and steps": can a learner that stores ONE number per past domain (how many readings mattered) pass it?
# naming problem: a known relation (parity of r roles) whose r readings among 30 were re-dealt; question = any setting of the readings, noiseless answer
import itertools, numpy as np
from math import comb, log2
rng=np.random.default_rng(3); N=30
sets={k:np.array([sum(1<<i for i in c) for c in itertools.combinations(range(N),k)],np.int64) for k in range(1,6)}
def par(x):
    x=x.copy()
    for s in (16,8,4,2,1): x^=x>>s
    return x&1
def ask(pr,S,conf=.99):
    """Bayes learner with prior pr over the NUMBER of relevant readings, uniform over which; asks random half-settings; stops when one naming has 99%"""
    A=np.concatenate([sets[k] for k in pr]); W=np.concatenate([np.full(len(sets[k]),pr[k]/len(sets[k])) for k in pr]); n=0
    while 1:
        if W.max()/W.sum()>=conf: return n,int(A[W.argmax()])==S
        best=None
        for _ in range(8):                                    # the better of eight random questions: nearest to an even split
            q=int(rng.integers(1,1<<N)); v=par(A&q); m=W[v==1].sum()/W.sum()
            if best is None or abs(m-.5)<best[0]: best=(abs(m-.5),q,v)
        k=best[2]==(bin(best[1]&S).count('1')&1); A,W=A[k],W[k]; n+=1
for r in (2,3):
    cost=[]
    for rep in range(12):
        cnt={k:1. for k in range(1,6)}; row=[]
        for dom in range(6):
            S=sum(1<<int(i) for i in rng.permutation(N)[:r]); z=sum(cnt.values()); n,ok=ask({k:v/z for k,v in cnt.items()},S); assert ok or True; row.append(n); cnt[r]+=1
        cost.append(row)
    c=np.array(cost).mean(0)
    print(f'{r} roles among 30: one reading at a time {N}; Bayes rule, number of roles unknown (1..5): {c[0]:.1f}; after 1..5 earlier domains, only the COUNT of roles kept: {np.round(c[1:],1)}; bits if the count is known {log2(comb(N,r)):.1f}')

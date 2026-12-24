"""Exact best accuracy of solvers that know less than the full order (24 December 2026).  Symbols drawn independently and uniformly from the 60 elements of A5, question = product.
For every class of questions the solver cannot tell apart, the best answer is the commonest one; exact count over all 60^k questions."""
import sys,itertools,numpy as np
sys.path.insert(0,'experiments/ding2'); from wait1 import table
def ceil(T,k,key):
    """key(q) -> integer label of what the solver knows; q = tuple of k arrays"""
    N=60; q=np.indices((N,)*k,dtype=np.int64).reshape(k,-1); y=q[0]
    for i in range(1,k): y=T[y,q[i]]
    z=key(q)*N+y; u,c=np.unique(z,return_counts=True); g=u//N; s=np.r_[True,g[1:]!=g[:-1]]; best=np.maximum.reduceat(c,np.flatnonzero(s)); return best.sum(),N**k
def pack(a):
    z=np.zeros(a.shape[1],np.int64)
    for r in a: z=z*60+r
    return z
srt=lambda a:np.sort(a,axis=0)
K={'full order (control: 1)':lambda q:pack(q),'nothing at all (control: 1/60)':lambda q:q[0]*0,'the set with repeats, no order':lambda q:pack(srt(q))}
K4={**K,'which symbol is first':lambda q:q[0]*60**3+pack(srt(q[1:])),'which is first and which is last':lambda q:(q[0]*60+q[3])*3600+pack(srt(q[1:3])),
 'which two come first, not their order':lambda q:pack(srt(q[:2]))*3600+pack(srt(q[2:])),
 'order inside each half, not which half is first':lambda q:pack(srt(np.stack([q[0]*60+q[1],q[2]*60+q[3]])))if False else np.minimum(q[0]*60+q[1],q[2]*60+q[3])*3600+np.maximum(q[0]*60+q[1],q[2]*60+q[3]),
 'order up to where the round starts':lambda q:np.minimum.reduce([pack(np.roll(q,i,0)) for i in range(4)])}
if __name__=='__main__':
    for w in (sys.argv[1:] or ('a5','circle')):
        T=table(w).numpy()
        for k,D in ((2,K),(3,K),(4,K4)):
            for n,f in D.items(): a,b=ceil(T,k,f); print('%s | %d symbols | %s | %d of %d = %.4f'%(w,k,n,a,b,a/b),flush=True)
    T=table('a5').numpy(); r=np.random.default_rng(1); m=n=0
    for _ in range(4000):   # separate way: draw questions, list the 24 orders by hand
        q=r.integers(60,size=4); c={}
        for p in itertools.permutations(q):
            y=p[0]
            for z in p[1:]: y=T[y,z]
            c[y]=c.get(y,0)+1
        m+=max(c.values())/24; n+=len(c)
    print('separate check, 4,000 drawn questions: ceiling %.4f, distinct answers among the 24 orders %.2f on average'%(m/4000,n/4000))

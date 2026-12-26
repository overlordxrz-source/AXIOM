# (1) does one play on one list separate good from bad reading rules? (2) the lower-bound list. (3) where does the middle open rightly?
import random
from rules import *
def optimal_reader(n,K,G):
    vals=[i/G for i in range(G+1)]
    @lru_cache(None)
    def V(st,k):
        if k==0: return cost(st,n),None
        have=dict(st); best=(9,None)
        for p in range(1,n+1):
            if p in have: continue
            lo=max([v for q,v in st if q<p] or [0.0]); hi=min([v for q,v in st if q>p] or [1.0])
            m=0
            for v in vals:
                if lo-1e-12<=v<=hi+1e-12:
                    m=max(m,V(add(st,p,v),k-1)[0])
                    if m>=best[0]: break
            if m<best[0]-1e-12: best=(m,p)
        return best
    return lambda st,k,*a: V(st,k)[1]
def play(rule,a,n,K,vals):
    st=()
    for k in range(K,0,-1):
        have=dict(st); free=[p for p in range(1,n+1) if p not in have]
        p=rule(st,k,n,K,free,vals); st=add(st,p,a[p-1])
    return cost(st,n)
random.seed(1)
for n,K,G in [(5,2,40),(8,2,40),(5,3,20),(6,3,20),(7,4,12)]:
    vals=[i/G for i in range(G+1)]; opt=optimal_reader(n,K,G); D=A(n,K)
    rs=[('optimal',opt)]+R
    L=[sorted(random.randint(0,G)/G for _ in range(n)) for _ in range(300)]
    C={nm:[play(r,a,n,K,vals)/D for a in L] for nm,r in rs}
    print(n,K,'mean guaranteed cost / best worst case, 300 random lists; share of lists where strictly worse / strictly better than the optimal reader')
    for nm,_ in rs: print('   %-26s %.2f  worse %.2f better %.2f'%(nm,sum(C[nm])/300,sum(x>y+1e-9 for x,y in zip(C[nm],C['optimal']))/300,sum(x<y-1e-9 for x,y in zip(C[nm],C['optimal']))/300))
    w=[0.0,0.0]
    for k in range(1,K+1): w.append(w[k-1]+D*2**(k-1)/U(1))
    a=[w[i] if i<=K+1 else w[K+1] for i in range(1,n+1)]
    print('   on the lower-bound list:',{nm:round(play(r,a,n,K,vals)/D,3) for nm,r in rs if nm!='optimal'})
# openings: exact by formula only where grid found; count agreement of middle with {p<=K, p=K mod 2}
tot=ok=0
for n in range(5,13):
    for K in range(2,n):
        mids={(n+1)//2,(n+2)//2}; S={p for p in range(1,K+1) if (p-K)%2==0}; tot+=1; ok+=bool(mids&S)
print('sizes n=5..12, K=2..n-1:',tot,'middle can be a best opening (rule p<=K, same parity, read off the grid table):',ok)

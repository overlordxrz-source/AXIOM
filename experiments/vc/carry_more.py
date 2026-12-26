"""Written AFTER the table of CARRY1 was seen: (1) other sizes, (2) the spread of exchange rates as an upper bound of the copying loss. Exploratory.
usage: python3 carry_more.py N K GRID"""
import sys; from carry import *; from itertools import combinations
def spread(old,new):
    lo=hi=None
    for S in combinations(range(old.n),old.K):
        for v in cwr(old.G,old.K):
            k=[None]*old.n
            for i,x in zip(S,v): k[i]=x
            a,b=old.leaf(tuple(k)),new.leaf(tuple(k))
            if a==0 and b==0: continue
            if a==0: return None
            r=b/a; lo=r if lo is None else min(lo,r); hi=r if hi is None else max(hi,r)
    return hi/lo if lo else None
n,K,g=map(int,sys.argv[1:4]); lam=half(n); G=[F(i,g) for i in range(g+1)]+([F(3,13),F(11,50),F(3,14)] if (n,K)==(4,2) else [])
old=Game(n,K,G,insertion(lam)); print(f'n={n} K={K} grid {len(set(G))}: insertion best {f(old.value())} first {old.openings()}')
third=[F(1,4)/3**i for i in range(n)]; slow=[F(1,4)*F(2,3)**i for i in range(n)]
T=[('reconstruction',reconstruct(lam),K),('weighted sum',total(lam),K),('random slot',insertion(lam,mixed=True),K),('budget +1',insertion(lam),K+1),('weights 1/3',insertion(third),K),('weights 2/3 (outside the theorem)',insertion(slow),K)]+[('threshold known, %s'%t,insertion(lam,t),K) for t in (F(1,4),F(1,2),F(3,4))]
for name,l,k in T:
    if k>=n: continue
    if Game(n,k,G,l).value()==0: print('  %-34s best is 0 on this grid, no ratio'%name); continue
    N=Game(n,k,G,l); c=carry(old,N); s=spread(old,N) if k==K else None
    bad='' if s is None or c[3]<=s else '  BOUND BROKEN'
    print('  %-34s first %-10s opening loss %s  copying loss %s to %s  spread %s%s'%(name,N.openings(),f(c[1]),f(c[2]),f(c[3]),'-' if k!=K else ('none' if s is None else f(s)),bad),flush=True)

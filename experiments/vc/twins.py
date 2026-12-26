"""Two problems told with the same words, one ingredient different: is the threshold named after reading (F010) or before (halving search)?
What does each one's best plan lose on the other? usage: python3 twins.py N K GRID"""
import sys; from carry import *
n,K,m=map(int,sys.argv[1:4]); G=[F(i,m) for i in range(m+1)]; lam=half(n)
late=Game(n,K,G,insertion(lam)); st=late.start(); b=late.value()
print(f'n={n} K={K} grid {m+1}: threshold after reading: best {f(b)}, first {late.openings()}, each first query over the best',[f(late.Q(st,K,i)/b) for i in range(n)],flush=True)
# halving plan = first read the middle of the open stretch; used although the threshold comes later: it must guess a side, so take its better side each time (kind to halving)
from functools import lru_cache
@lru_cache(None)
def H(known,k):
    if k==0: return late.leaf(known)
    r=runs(known); best=None
    for i,j,lo,hi in r:
        for q in {(i+j-1)//2,(i+j)//2}:
            v=max(H(x,k-1) for x in late.answers(known,q)); best=v if best is None else min(best,v)
    return best
print('   middle-of-a-stretch plan, best choice of stretch, threshold after reading:',f(H(st,K)/b))
for t in (F(1,2)-F(1,2*m),F(1,4)+F(1,2*m)):
    e=Game(n,K,G,insertion(lam,t)); print(f'   threshold {t} known before: best {f(e.value())}, first {e.openings()}, loss by first query',[f(e.Q(st,K,i)) for i in range(n)],flush=True)

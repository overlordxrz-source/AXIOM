"""Exact rectangle optimum by nested rows, checked against raw cell masks."""
from functools import cache
from itertools import combinations
from math import comb,isqrt


def optimizer(m,n):
    @cache
    def best(i,cap,left):
        if not left:
            return 0,()
        rows=m-i
        return max((i*comb(d,2)+value,(d,)+rest)
                   for d in range((left+rows-1)//rows,min(cap,left)+1)
                   for value,rest in [best(i+1,d,left-d)])
    def solve(b):
        assert 0<=b<=m*n
        return best(0,n,b)
    return solve


def exhaustive(m,n):
    solve=optimizer(m,n)
    rectangles=[sum(1<<(i*n+j) for i in rows for j in cols)
                for rows in combinations(range(m),2) for cols in combinations(range(n),2)]
    peak=[-1]*(m*n+1)
    count=[0]*(m*n+1)
    for mask in range(1<<(m*n)):
        b=mask.bit_count()
        value=sum(mask&r==r for r in rectangles)
        if value>peak[b]:
            peak[b],count[b]=value,0
        if value==peak[b]:
            count[b]+=1
        t=isqrt(b)
        if 2<=t<=min(m,n) and b==t*t and value==comb(t,2)**2:
            cells=[divmod(z,n) for z in range(m*n) if mask>>z&1]
            assert len({i for i,j in cells})==len({j for i,j in cells})==t
    assert peak==[solve(b)[0] for b in range(m*n+1)]
    for t in range(2,min(m,n)+1):
        assert count[t*t]==comb(m,t)*comb(n,t)
    print(m,n,1<<(m*n),peak)


if __name__=='__main__':
    for m in range(2,5):
        for n in range(2,5):
            exhaustive(m,n)
    solve=optimizer(12,12)
    for b in (16,24,35,36,37,48,64):
        print('12 by 12',b,solve(b))
    print('PASS')

"""Exact checks (fractions) for the review of ATTAINED_OPTIMUM.md. A finite cut-off M always has a minimum,
so nothing is read off one M: we look at what happens while M grows. Illustration, not proof."""
from fractions import Fraction as F
from itertools import product
import math
up=lambda n: 2-F(1,n)      # rises towards 2: no endless descent
down=lambda n: 1+F(1,n)    # falls towards 1: endless descent
def bills(p,M,K=3):
    P=[p(n) for n in range(1,M+1)]; d={}
    for k in range(1,K+1):
        for r in product(P,repeat=k):
            s=sum(r); d[s]=d.get(s,0)+1
    return d
Ms=[6,12,24,36]
B={(nm,M):bills(p,M) for nm,p in (('2-1/n',up),('1+1/n',down)) for M in Ms}
print("A. smallest bill strictly above x, all routes of 1..3 steps, steps n<=M, M =",Ms)
settled={}
for nm in ('2-1/n','1+1/n'):
    for x in (F(0),F(1),F(3,2),F(2),F(5,2),F(3),F(4)):
        v=[min((b for b in B[nm,M] if b>x),default=None) for M in Ms]
        ok=v[-1]==v[-2]==v[-3]; settled[nm,x]=ok
        print(f"  {nm:6} x={str(x):4}", [str(t) for t in v], "settled" if ok else "still falling")
print("B. question 'single steps only': cheapest at cut-off M")
for nm,p in (('2-1/n',up),('1+1/n',down)): print("  ",nm,[str(min(p(n) for n in range(1,M+1))) for M in Ms])
def count(p,b,k):
    """ordered k-step routes with bill exactly b over ALL n (no cut-off): reduce to k unit fractions with sum r"""
    r = 2*k-b if p is up else b-k
    def rec(r,k):
        if k==0: return int(r==0)
        if r<=0: return 0
        if k==1: return int(r.numerator==1)
        # unordered-first is not needed: some fraction is >= r/k; enumerate sorted tuples and count orders
        raise RuntimeError
    out=[]
    def sortd(r,k,lo,cur):
        if k==0:
            if r==0: out.append(tuple(cur))
            return
        if r<=0: return
        n=max(lo,math.ceil(1/r))
        while F(k,n)>=r:
            sortd(r-F(1,n),k-1,n,cur+[n]); n+=1
    sortd(r,k,1,[])
    tot=0
    for t in out:
        m=math.factorial(k)
        for v in set(t): m//=math.factorial(t.count(v))
        tot+=m
    return tot
print("C. number of routes (order counted) with one fixed bill, over ALL n, by number of steps 1..5")
for nm,p,b in (('2-1/n',up,F(3)),('2-1/n',up,F(5)),('2-1/n',up,F(7,2)),('1+1/n',down,F(3)),('1+1/n',down,F(4))):
    c=[count(p,b,k) for k in range(1,6)]
    brute=[B[nm,M].get(b,0) for M in Ms]
    print(f"   {nm} bill {b}: {c}, up to 3 steps {sum(c[:3])}; brute force at M={Ms}: {brute}")
    assert brute[-1]==sum(c[:3]) or b in (F(7,2),F(4)), (nm,b)
print("D. search in order of bill, prices 2-1/n: routes cheaper than 5/2 at cut-off M:",[sum(c for b,c in B['2-1/n',M].items() if b<F(5,2)) for M in Ms],
      "; cheaper than 2:",[sum(c for b,c in B['2-1/n',M].items() if b<2) for M in Ms])
print("E. free step s: routes s^j valid for all j: number with bill 0 for j<=J:",[(J,sum(1 for j in range(1,J+1) if j*F(0)==0)) for J in (5,50,500)])
print("F. order only: steps a,b (price 1 each, or 1 and 3/2), all 2-step routes")
for pr in ({'a':F(1),'b':F(1)},{'a':F(1),'b':F(3,2)}):
    R={r:sum(pr[s] for s in r) for r in product('ab',repeat=2)}; m=min(R.values()); print("  ",{k:str(v) for k,v in pr.items()},"least",m,"N =",sum(v==m for v in R.values()),
     "; routes using a and b once: N =",len([r for r in R if set(r)=={'a','b'}]))
print("G. programs over {A,H}, run left to right, stop at first H: programs with running time exactly 1, length<=L:")
def T(p): return p.index('H')+1 if 'H' in p else None
print("  time 1:",[(L,sum(1 for l in range(1,L+1) for p in product('AH',repeat=l) if T(p)==1)) for L in (2,4,8,12)],
      "; length+time = 5:",[(L,sum(1 for l in range(1,L+1) for p in product('AH',repeat=l) if T(p) and T(p)+l==5)) for L in (4,8,12)])
print("H. closed range [0,1]: bill 1+x, valid only x>0:",[str(1+F(1,10**j)) for j in range(4)],"(least value 1 is never valid)")
g=lambda x: 2-x if x<1 else F(2)
print("   bill 2-x for x<1, 2 at x=1 (read left to right it only jumps UP), all valid:",[str(g(1-F(1,10**j))) for j in range(1,5)],"at 1:",g(F(1)))
print("I. bill = dearest step: set of bills equals set of prices:",all({max(r) for k in (1,2,3) for r in product([p(n) for n in range(1,9)],repeat=k)}=={p(n) for n in range(1,9)} for p in (up,down)),
      "; a, aa, aaa ... all cost p(a), so N is infinite")
print("J. empty route valid, no free step, prices 2-1/n: bill 0, other routes with bill 0:",B['2-1/n',36].get(F(0),0))
assert all(v for (nm,x),v in settled.items() if nm=='2-1/n'), "2-1/n should settle"
assert not settled['1+1/n',F(1)] and not settled['1+1/n',F(0)], "negative control should fail to settle"
print("asserts passed")

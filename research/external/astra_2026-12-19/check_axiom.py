"""Exact exploratory checks for the accompanying AXIOM note. Python 3.10+, no packages.
Run: python3 check_axiom.py  (do not pass -O). No access to the AXIOM repository.
The two solvers share the mathematical model. They are not independent reviews.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate, combinations, product
from math import inf
from random import Random

def cost0(w):
    if not w: return F(0)
    p = list(accumulate(w, initial=F(0)))
    return 1/min(1/y + 1/(p[-1]-x) for x,y in zip(p,p[1:]))

def capacity(w,block_loss=cost0):
    """Continuous interval recursion. Return inverse loss and all optimal openings.
    Indices in the arguments are 0-based, interval [l,h). Results use 1-based ranks.
    This DP depends on the direct-sum argument in the accompanying proof note.
    """
    @lru_cache(None)
    def solve(l, h, k):
        if k < 0: return F(0), ()
        if k >= h-l: return inf, ()
        if k == 0: return 1/block_loss(w[l:h]), ()
        vals = {i+1: min(solve(l,i,r-1)[0]+solve(i+1,h,k-r-1)[0]
                          for r in range(k+1)) for i in range(l,h)}
        opt=max(vals.values())
        return opt, tuple(i for i,v in vals.items() if v==opt)
    return solve

def mwis(b):
    """Max weight nonadjacent positions on a path and a witness profile."""
    s=[F(0)]
    for i,v in enumerate(b):
        s.append(max(s[-1],s[max(0,i-1)]+v))
    return s[-1],tuple(x/s[-1] for x in s)

def predicted(w,k):
    t=cost0(w[k:])
    b=tuple(2/x for x in w[:k])+(1/t,)
    choices=tuple(range(k,0,-2))[::-1]
    active=tuple(range(k-1,0,-2))[::-1]+(k+1,)
    val=sum(b[i-1] for i in active)
    assert val==mwis(b)[0]
    assert val*cost0(w[k+1:]) < 1
    return val,choices

def paper(n,k):
    d=n-k
    x=F(1,2**d)
    return 2**(k+1)*(4-3*x)/(1-x)+8*(2**(k-2)//3)

def direct_leaf(w,lo,hi):
    """No run formula. At slot j worst cost is max(left from hi, right from lo).
    The increasing right cost for j crosses the decreasing left cost for j+1.
    At each t, min_j max(L_j,R_j)=max_{j<n} min(R_j,L_{j+1}) by slot order.
    Take the worst crossing over continuous thresholds using exact interpolation.
    """
    knots=sorted(set((F(0),F(1),*lo,*hi)))
    n=len(w)
    best=F(0)
    last=None
    for t in knots:
        pref=list(accumulate(v*max(a-t,0) for v,a in zip(w,hi)))
        suff=list(accumulate(v*max(t-a,0) for v,a in zip(w[::-1],lo[::-1])))[::-1]
        if last:
            lp,ls=last
            for a,b,c,d in zip(lp,ls,pref,suff):
                u,v=a-b,d-c
                if u>=0 and v>=0:
                    best=max(best,(v*a+u*c)/(u+v) if u+v else max(a,c))
        last=pref,suff
    return best

def direct_grid(w,k,grid,force=None):
    """True finite-domain minimax over all adaptive choices, no capacity recurrence.
    Arbitrary interleaving allowed. The final threshold is continuous.
    """
    n=len(w)
    @lru_cache(None)
    def recurse(state):
        left=F(0);lo=[]
        for v in state:
            if v is not None: left=v
            lo.append(left)
        right=F(1);hi=[]
        for v in reversed(state):
            if v is not None: right=v
            hi.append(right)
        hi.reverse()
        if state.count(None)==n-k: return direct_leaf(w,lo,hi)
        return min(max(recurse(state[:i]+(v,)+state[i+1:])
                       for v in grid if lo[i]<=v<=hi[i])
                   for i,t in enumerate(state) if t is None)
    return tuple(max(recurse((None,)*i+(v,)+(None,)*(n-i-1)) for v in grid)
                 for i in range(n) if force is None or i==force)

def two_round(w,k,a):
    """Concrete 2-batch policy and its continuous leaf regret."""
    W,first=predicted(w,k)
    candidates=[i for i in range(1,k) if i not in first]+[k+1]
    padded=(F(0),)+a+(F(1),)
    # Only the first batch and endpoints enter this decision.
    def score(i):
        if i==k+1: return cost0(w[k:])*(1-padded[k])
        assert i-1 in (*first,0) and i+1 in first
        return w[i-1]*(padded[i+1]-padded[i-1])/2
    skipped=min(candidates,key=score)
    S=sorted((*first,*(i for i in candidates if i!=skipped)))
    assert len(S)==k
    # Realized transcript bounds and actual decoder minimax, not the MWIS formula.
    ends=[0,*S,len(w)+1]
    lo=tuple(padded[max(j for j in ends if j<=i)] for i in range(1,len(w)+1))
    hi=tuple(padded[min(j for j in ends if j>=i)] for i in range(1,len(w)+1))
    assert direct_leaf(w,lo,hi)<=1/W
    return skipped

def check_main():
    rng=Random(24018)
    for label,w in [('dyadic',tuple(F(1,2**(i+2)) for i in range(26))),
                    ('thirds',tuple(F(1,3**i) for i in range(18))),
                    ('uneven',tuple(accumulate([F(1,rng.choice([2,3,4,5])) for _ in range(18)],lambda a,b:a*b)))]:
        dp=capacity(w)
        recon=capacity(w,lambda block: max(block)/2)
        count=0
        for n in range(3,len(w)+1):
            for k in range(2,n):
                W,first=predicted(w[:n],k)
                if label=='dyadic': assert W==paper(n,k)
                assert dp(0,n,k)==(W,first),(label,n,k,dp(0,n,k),W,first)
                assert recon(0,n,k)==(sum(2/w[i-1] for i in range(k-1,0,-2))+2/w[k],first)
                count+=1
        print(label, count, 'continuous DP values and complete first-action sets match')
    # The reader does not know which loss will apply until all queries are made.
    examples=0
    for weights in [tuple(F(1,2**(i+2)) for i in range(11)),
                    tuple(F(1,3**i) for i in range(11)),
                    tuple(F(1,(2**i)*(i+1)) for i in range(11))]:
        for n in range(3,12):
            for k in range(2,n):
                w=weights[:n]
                B=sum(2/w[i-1] for i in range(k-1,0,-2))
                WT,first=predicted(w,k)
                WR=B+2/w[k]
                blind=capacity(w,lambda block: max(WT*cost0(block), WR*max(block)/2))
                D,openings=blind(0,n,k)
                assert D==1-B*(1/WT-1/WR) and first==openings
                if weights[0]==F(1,4) and (n,k)==(4,2):
                    assert 1/D==F(65,63)
                    print('Two objectives, n=4 K=2: gamma =',1/D)
                examples+=1
    print(examples,'shared-reader ratios and first-action sets match the joint DP')
    sets=states=bad=0
    for n in range(3,7):
        w=tuple(F(1,2**(i+2)) for i in range(n))
        for k in range(2,n):
            W,first=predicted(w,k)
            b=tuple(2/x for x in w[:k])+(1/cost0(w[k:]),)
            grid=tuple(sorted(set(mwis(b)[1])))
            losses=direct_grid(w,k,grid)
            # Grid has a hard input for the value. It need not exclude all bad first moves.
            assert min(losses)==1/W and all(losses[i-1]==1/W for i in first)
            for j in range(1,n+1):
                if j in first: continue
                mod=list(b); mod[min(j,k+1)-1]=F(0)
                D,profile=mwis(mod)
                assert D<W
                testgrid=tuple(sorted(set(profile)))
                loss,=direct_grid(w,k,testgrid,j-1)
                assert loss>=1/D>1/W,(n,k,j,D,loss)
                bad+=1
            sets+=1
            for _ in range(16):
                a=tuple(sorted(F(rng.randrange(101),100) for _ in range(n)))
                two_round(w,k,a);states+=1
            if (n,k)==(6,4): print('n=6 K=4 hard grid:',grid,'forced-first losses on grid:',losses)
    print(sets,'direct finite games with continuous thresholds match the optimal value')
    print(bad,'excluded openings challenged on their own hard grids, all strictly worse')
    print(states,'two-batch random transcript checks against direct leaf cost')
    w=(F(1),)*6
    assert capacity(w)(0,6,2)==(F(2),(3,4))
    assert capacity(w)(0,6,5)==(F(6),(1,2,3,4,5,6))
    print('Outside the decay condition: equal weights at n=6 K=2 give only openings 3 and 4')

def all_orders(n):
    # All transitive relations on the fixed topological order. This covers isomorphism types.
    edges=list(combinations(range(n),2))
    for mask in range(1<<len(edges)):
        R={e for j,e in enumerate(edges) if (mask>>j)&1}
        if all((i,k) in R for i,j in R for h,k in R if j==h): yield R

def check_posets():
    # Exhaustive small finite grids. Use both weight 1 and weight 1/2.
    # Every ratio is integer, so a grid of denominator max chain weight includes the hard world.
    count=games=prefixes=0
    for n in range(2,5):
        for R in all_orders(n):
            count+=1
            gap={(i,k) for i,j in R for h,k in R if j==h}
            chains=[S for r in range(1,n+1) for S in combinations(range(n),r)
                    if all((i,j) in gap for i,j in zip(S,S[1:]))]
            # Ordinary vertex covers, enumerated on the incompatibility graph.
            # This is a different decision problem with one node per price.
            nodes=frozenset(range(n))
            subsets=[frozenset(q) for size in range(n+1) for q in combinations(nodes,size)]
            edges=[pair for pair in combinations(nodes,2) if pair not in gap]
            covers=[q for q in subsets if all(u in q or v in q for u,v in edges)]
            for inv in product((1,2),repeat=n):
                def W(omit): return max(sum(inv[i] for i in S) for S in chains if omit not in S)
                D=W(None)
                # Direct minimax game with one unknown. State values are grid numerators.
                @lru_cache(None)
                def play(state):
                    def after(i):
                        l=max([0]+[state[j] for j,t in R if t==i and state[j]!=-1])
                        h=min([D]+[state[j] for t,j in R if t==i and state[j]!=-1])
                        if state.count(-1)==1: return F(h-l,2*D*inv[i])
                        return max(play(state[:i]+(z,)+state[i+1:]) for z in range(l,h+1))
                    return min(after(i) for i,v in enumerate(state) if v==-1)
                forced=tuple(max(play((-1,)*i+(z,)+(-1,)*(n-i-1)) for z in range(D+1)) for i in range(n))
                assert min(forced)==F(1,2*D)
                # Values for a forced opening may be smaller on this grid. Check optimal openings remain feasible.
                assert all(forced[i]==F(1,2*D) for i in range(n) if W(i)==D)
                games+=1
                for i in range(n):
                    if W(i)==D: continue
                    old=D
                    D=W(i)
                    play.cache_clear()
                    forced_i=max(play((-1,)*i+(z,)+(-1,)*(n-i-1)) for z in range(D+1))
                    assert forced_i==F(1,2*D)
                    D=old
                    play.cache_clear()
                total=sum(inv)
                costs=[sum(inv[v] for v in S) for S in covers]
                opt=min(costs)
                assert D==total-opt
                best=[q for q,cost in zip(covers,costs) if cost==opt]
                for Y in subsets:
                    if len(Y)<2 or Y==nodes: continue
                    Q=sorted(Y)
                    # An exact grid for this forced prefix. Values are encoded
                    # as integers and divided by D at the one-unknown leaf.
                    D=max(sum(inv[i] for i in S) for S in chains if Y.isdisjoint(S))
                    play.cache_clear()
                    assert (D==total-opt)==any(Y<=q for q in best)
                    def committed(state,j):
                        if j==len(Q): return play(state)
                        i=Q[j]
                        lo=max([0]+[state[p] for p,q in R if q==i and state[p]!=-1])
                        hi=min([D]+[state[q] for p,q in R if p==i and state[q]!=-1])
                        return max(committed(state[:i]+(x,)+state[i+1:],j+1) for x in range(lo,hi+1))
                    assert committed((-1,)*n,0)==F(1,2*D)
                    prefixes+=1
                play.cache_clear()
    print(prefixes,'fixed multi-query openings agree with vertex covers and direct games')
    print(count,'topologically ordered posets,',games,'one-unknown weighted finite games matched')
def higher_order():
    # Verify the final page-6 example via surviving endpoint pairs.
    # This test uses the proved reduction and is not a direct minimax solver.
    smaller=0
    for m in range(2,8):
        Y=frozenset(range(0,3*m,3))
        A=[{i,i+2} for i in sorted(Y)]
        B=[{1,2}]+A[1:]
        def regret(q,edges):
            return F(1,4) if any(q.isdisjoint(e) for e in edges) else F(1,2)
        for size in range(m):
            for z in combinations(range(3*m),size):
                q=frozenset(z)
                assert regret(q,A)==regret(q,B)==F(1,4)
                smaller+=1
        assert regret(Y,A)==2*regret(Y,B)
    print(smaller,'smaller batches agree in the paired chain examples, m=2 through 7')
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Use Python without optimization so assertions run.')
    check_main()
    check_posets()
    higher_order()

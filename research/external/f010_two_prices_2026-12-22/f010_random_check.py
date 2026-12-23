"""AXIOM F010. Run with Python 3.10+ and optionally SciPy for the direct LP check.
No project files, network access, or random seeds required. No writing by this script.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product


def root(poly, lo, hi):
    """Bracket an increasing zero by rational arithmetic."""
    assert poly(lo) < 0 < poly(hi)
    for _ in range(90):
        m = (lo + hi) / 2
        if poly(m) < 0:
            lo = m
        else:
            hi = m
    assert poly(lo) <= 0 <= poly(hi)
    return (lo + hi) / 2


def constants():
    h = root(lambda t: 5*t**3 - 10*t**2 + 8*t - 2, F(1, 3), F(1, 2))
    r = ((1-h+h*h)/(4*h*(1-h)) - (1-h))/h
    p = 2/(2+r)
    u = root(lambda z: z*z + (z/(2+z))**2 - 1, F(0), F(1))
    v = u / (u + 2)
    d = 1/(8*(1+u)**2 + 4*(1+v)**2)
    return h, p, p/32, u, v, 8*(1+u)**2*d, d


def direct_lp(adaptive, extra=True):
    """Numerical minimax LP from raw slots, allowing ALL three answers at each information set.
    No extreme-input reduction. Restrict prices and thresholds to finite grids for a lower check.
    p and decision variables are *joint* probabilities including which price was read.
    """
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    h, _, _, u, v, _, _ = map(float, constants())
    points = [0., .2, .5, .76, 1.]
    worlds = list(combinations_with_replacement(range(len(points)), 2))
    ts = [i/16 for i in range(17)]
    if extra:
        # Active threshold estimates, included in addition to the uniform grid.
        ts += [h, 1/(1+u), 1-1/(1+v)]
    # Columns 0,1 are first-read probability and objective. Other columns are
    # allocated on demand to the slot probabilities and the per-branch worst costs.
    cols = {'p':0, 'D':1}
    def col(*key):
        return cols.setdefault(key, len(cols))
    eq, le = [], []
    for i, x, k in product(range(2), range(len(points)), range(len(ts))):
        row = {col('slot',i,x,k,j):1 for j in range(3)}
        row[0] = 1 if i else -1
        eq.append((row, i))
    for wi, world in enumerate(worlds):
        if adaptive:
            le.append(({col('risk',wi,0):1, col('risk',wi,1):1, 1:-1}, 0))
        for k,t in enumerate(ts):
            loss = [sum(w*max(0, points[x]-t if l<j else t-points[x])
                        for l,(x,w) in enumerate(zip(world,(.25,.125)))) for j in range(3)]
            both = {1:-1}
            for i, x in enumerate(world):
                row = {col('slot',i,x,k,j):c for j,c in enumerate(loss)}
                if adaptive:
                    row[col('risk',wi,i)] = -1
                    le.append((row,0))
                else:
                    both.update(row)
            if not adaptive:
                le.append((both,0))
    def matrix(rows):
        entries = [(i,j,c) for i,(r,b) in enumerate(rows) for j,c in r.items() if c]
        ii, jj, cc = zip(*entries)
        return coo_matrix((cc,(ii,jj)),shape=(len(rows),len(cols))).tocsr(), [b for _,b in rows]
    obj = np.zeros(len(cols))
    obj[1] = 1
    result = linprog(obj,*matrix(le),*matrix(eq),bounds=(0,None),method='highs',
                     options={'primal_feasibility_tolerance':1e-9, 'dual_feasibility_tolerance':1e-9})
    assert result.success, result.message
    return result.fun, result.x[0]


def verify_general(n,k,mix):
    """Finite adversary test for deterministic reading. All K-step adaptive trees by recursion.
    Give each transcript a choice of endpoint completion pairs. For each gap use one threshold.
    In the mixed-slot case a fair mix of the endpoint worlds lower-bounds decoder performance.
    This restricted adversary gives a lower bound. The continuous upper bound needs the proof.
    """
    weights = (F(0),) + tuple(F(1,2**(i+1)) for i in range(1,n+1))
    tail = sum(weights[k+1:])
    c = tail/4 if mix else tail*weights[k+1]/(tail+weights[k+1])
    b = [0]+[(4 if mix else 2)/w for w in weights[1:k+1]]+[1/c]
    W = sum(b[k+1::-2])
    # Choose only the support grid using the conjectured profile. Do not prescribe a query order.
    z = [F(0), F(0)]
    for i in range(1,k):
        z.append(z[i-1]+b[i]/W)
    grid = tuple(sorted(set(z+[F(1)])))
    def leaf(obs):
        # Sorted observed positions including sentinels. Both extreme completions are feasible.
        lo, hi = {}, {}
        for (l,x),(r,y) in zip(obs,obs[1:]):
            lo[l]=hi[l]=x
            lo[r]=hi[r]=y
            for i in range(l+1,r):
                lo[i],hi[i]=x,y
        val = F(0)
        for (l,x),(r,y) in zip(obs,obs[1:]):
            if r==l+1 or x==y:
                continue
            head = weights[l+1]
            total = sum(weights[l+1:r])
            t = (x+y)/2 if mix else x+(y-x)*head/(head+total)
            def costs(a):
                # Compute every slot directly from the stated objective.
                out = [sum(weights[i]*max(0,t-a[i]) for i in range(1,n+1))]
                for i in range(1,n+1):
                    out.append(out[-1]+weights[i]*(a[i]-t))
                return out
            pairs = zip(costs(lo),costs(hi))
            val = max(val,min((a+d)/2 if mix else max(a,d) for a,d in pairs))
        return val
    @lru_cache(None)
    def solve(obs):
        if len(obs) == k+2:
            return leaf(obs)
        vs = []
        for pos,((l,x),(r,y)) in enumerate(zip(obs,obs[1:])):
            for i in range(l+1,r):
                vs.append(max(solve(obs[:pos+1]+((i,a),)+obs[pos+1:]) for a in grid if x<=a<=y))
        return min(vs)
    result = solve(((0,F(0)),(n+1,F(1))))
    assert result==1/W, (n,k,mix,result,1/W)
    solve.cache_clear()
    return result


def branches(x,y,t,p,s2,w2,scale):
    """Actual expected losses after either read, including read probabilities."""
    a,b = p/8,(1-p)/4
    left = right = 0
    if t>x:
        z = (t-x)/(1-x) if scale else t
        q = max(0,1-s2/z)
        left = a*(q*max(0,y-t)+(1-q)*max(0,t-y))
    if t<y:
        z = (y-t)/y if scale else (1-t)
        r = max(0,1-w2/z)
        right = b*(r*max(0,t-x)+(1-r)*max(0,x-t))
    return left,right


def interior_checks():
    grid = [F(i,20) for i in range(21)]
    ts = [F(i,100) for i in range(101)]
    args = (F(4,5),F(52,100)**2,F(73,100)**2)
    bad = branches(F(3,5),F(1),F(61,100),*args,False)[0]+branches(F(3,5),F(1),F(0),*args,False)[1]
    assert bad > F(376,10000)
    worst = F(0)
    for x,y in combinations_with_replacement(grid,2):
        X,Y = zip(*(branches(x,y,t,*args,True) for t in ts))
        worst = max(worst,max(X)+max(Y))
    assert worst==F(169,6250)
    print('231 lists, 101 thresholds. Rational worst with scaling =',worst,
          'unscaled counterexample =',bad)
    h,p,VA,u,v,q,VB = map(float,constants())
    for adaptive,prob,d in [(False,p,VA),(True,q,VB)]:
        args=(prob,d/(prob/8),d/((1-prob)/4))
        worst = 0.
        for x,y in combinations_with_replacement([i/60 for i in range(61)],2):
            tt = [i/100 for i in range(101)]+[h,1/(1+u),1-1/(1+v)]
            loss = [branches(x,y,t,*args,adaptive) for t in tt]
            worst=max(worst,sum(map(max,zip(*loss))) if adaptive else max(map(sum,loss)))
        print('Interior check, read-aware =',adaptive, 'worst loss',worst)
        assert abs(worst-d)<1e-12


if __name__ == '__main__':
    h,p,VA,u,v,q,VB = constants()
    print('Fixed threshold      t*, p*, V =',*(f'{float(z):.14f}' for z in (h,p,VA)))
    print('Read-aware threshold u,v,p*,V =',*(f'{float(z):.14f}' for z in (u,v,q,VB)))
    interior_checks()
    # An easy rational alternative, valid even with a read-aware threshold.
    a,b,s,w = F(1,10),F(1,20),F(52,100),F(73,100)
    losses = (a*s*s,b*w*w,a*(1-s)**2+b*(1-w)**2)
    assert max(losses)==F(169,6250)<F(1,36)
    print('Rational policy worst-case upper bound =',max(losses))
    try:
        for late,target in [(False,VA),(True,VB)]:
            uniform, _ = direct_lp(late,False)
            ans, prob = direct_lp(late)
            assert uniform <= float(target)+1e-8
            assert abs(ans-float(target))<1e-8
            print('LP read-aware =',late,'uniform grid',uniform,'augmented grid',ans,'p',prob)
    except ImportError:
        print('SciPy unavailable, skipping numerical LP check.')
    print('n k   fixed slot   mixed slot (deterministic reads in both columns)')
    for n in range(2,7):
        for k in range(1,n):
            print(n,k,verify_general(n,k,False),verify_general(n,k,True),flush=True)

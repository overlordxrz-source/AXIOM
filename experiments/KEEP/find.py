"""Exact kernel of the polynomial derivative operator. Whole-component sign ablation."""
from itertools import product
from collections import Counter
import json,time
import sympy as s
from extract import corpus


def lie(H,X,F):
    return sum(h*H.diff(x) for h,x in zip(F,X)).expand()


def solve(X,F):
    coords=X+sorted(set().union(*(f.free_symbols for f in F))-set(X),key=str)
    cols=[]
    basis=[]
    for degree in range(1,5):
        for exps in product(range(degree+1),repeat=len(X)):
            if sum(exps)!=degree:
                continue
            h=s.prod(x**k for x,k in zip(X,exps))
            basis.append(h)
            cols.append(s.Poly(lie(h,X,F),*coords).as_dict())
        order=sorted(set().union(*cols))
        kernel=s.Matrix([[c.get(e,0) for c in cols] for e in order]).nullspace()
        if kernel:
            polys=[sum(a*b for a,b in zip(basis,v)).expand() for v in kernel]
            assert all(lie(h,X,F)==0 and h!=0 for h in polys)
            return degree,polys
    return 5,[]


def mask(X,F):
    syms=X+sorted(F[-1].free_symbols-set(X),key=str)
    sign=1 if s.Poly(F[-1],*syms).LC()>0 else -1
    return F[:-1]+[sign*F[-1]],sign


def blind(X,G):
    result={}
    for sgn in (1,-1):
        field=G[:-1]+[sgn*G[-1]]
        degree,polys=solve(X,field)
        div=sum(f.diff(x) for x,f in zip(X,field)).expand()
        result[sgn]=(degree,polys,int(div==0))
    def choose(a,b):
        return 1 if a<b else -1 if b<a else 0
    return result,choose(result[1][0],result[-1][0]),choose(result[-1][2],result[1][2])


def check(X,F):
    G,truth=mask(X,F)
    r,pick,div=blind(X,G)
    d,polys,_=r[truth]
    flip=F[:-1]+[-F[-1]]
    # Missing derivatives are unrestricted. A fixed H survives their omission
    # precisely if all its partials on the omitted coordinates are zero.
    info=[]
    if polys and all(any(h.has(z) for h in polys) for z in X) and not any(
            all(h.has(z) for z in X) for h in polys):
        # A basis may split the required states. A finite union of proper
        # hyperplanes cannot cover this moment curve over the rationals.
        for r0 in range(1,len(X)*len(polys)+2):
            h=sum(r0**i*h for i,h in enumerate(polys)).expand()
            if all(h.has(z) for z in X):
                assert lie(h,X,F)==0
                polys.append(h)
                break
        else:
            raise AssertionError('missing combination')
    for h in polys:
        needs=[str(x) for x in X if h.diff(x)!=0]
        breaks=lie(h,X,flip)!=0
        assert breaks==(str(X[-1]) in needs)
        info.append([str(h),needs,breaks])
    return dict(X=list(map(str,X)),F=list(map(str,F)),truth=truth,sign=pick,
                div=div,degree=d,flipdegree=r[-truth][0],invariants=info,
                sum=lie(sum(X),X,F)==0,norm=lie(sum(z*z for z in X),X,F)==0)


def emit(x):
    print(json.dumps(x),flush=True)


if __name__=='__main__':
    stats=Counter()
    start=time.perf_counter()
    cost=0
    unique={}
    for source,X,F in corpus(stats):
        t=time.perf_counter()
        row=check(X,F)
        cost+=time.perf_counter()-t
        key=(tuple(row['X']),tuple(row['F']))
        unique.setdefault(key,row)
        emit([source,row])
    assert stats['raw']==sum(v for k,v in stats.items() if k.startswith('skip ') or k=='accepted')
    emit(['counts',stats,len(unique)])
    for policy in ['sign','div',1,-1]:
        score=Counter()
        for row in unique.values():
            vote=row[policy] if isinstance(policy,str) else policy
            score['abstain' if not vote else 'hit' if vote==row['truth'] else 'miss']+=1
        emit([policy,score,score['hit']-score['miss']])
    emit(['seconds',round(time.perf_counter()-start,4),round(cost,4)])
    print('PASS')

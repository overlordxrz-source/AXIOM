"""Small labelled examples. Completions always range over all positive ratios."""
from itertools import combinations,permutations,product
from functools import cache
from collections import Counter
import sympy as s


@cache
def rank_info(n,edges):
    # For checked ratios 2^k, solve for log-base-two weights.
    mat=[]
    for i,j,k in edges:
        row=[0]*n
        row[i],row[j]=-1,1
        mat.append(row+[k])
    if not mat:
        return True,n-1
    pivots=s.Matrix(mat).rref()[1]
    return n not in pivots,n-1-len(pivots)


def quadratic(n,edges):
    # Independent coefficient equations for symmetric Q in X^T Q X.
    index=list(combinations(range(n+1),2))
    def pos(i,j):
        return index.index((min(i,j),max(i,j)+1))
    rows=[]
    for i,j,k in edges:
        # x_j * 2^k * (Qx)_i - x_i * (Qx)_j
        coeff={}
        for u in range(n):
            for a,b,w in [(i,j,2**k),(j,i,-1)]:
                row=coeff.setdefault(pos(b,u),[0]*len(index))
                row[pos(a,u)]+=w
        rows.extend(coeff.values())
    basis=s.Matrix(rows).nullspace()
    assert len(basis)<=1
    if basis:
        col=basis[0]
        assert all(col[pos(i,i)]>0 for i in range(n))
        assert not any(col[pos(i,j)] for i,j in combinations(range(n),2))
    return bool(basis)


def cycles(n,edges):
    # Products along simple cycles in either direction, using their exponents.
    power={(i,j):k for i,j,k in edges}
    power.update({(j,i):-k for i,j,k in edges})
    covered=set()
    bad=[]
    for size in range(3,n+1):
        for path in permutations(range(n),size):
            if min(path)!=path[0] or path[1]>path[-1]:
                continue
            walk=list(zip(path,path[1:]+path[:1]))
            if all(e in power for e in walk):
                covered.update(tuple(sorted(e)) for e in walk)
                if sum(power[e] for e in walk)!=0:
                    bad.append(size)
    return len(covered),min(bad,default=None)


def minimum(n,edges):
    # Unknown log-ratios are unconstrained real numbers. Log-weights modulo
    # a global constant inject into all edge differences on a connected graph.
    decide=build=None
    for size in range(len(edges)+1):
        for known in combinations(edges,size):
            consistent,dim=rank_info(n,known)
            if not consistent:
                return size,None
            if dim==len(edges)-size:
                if decide is None:
                    decide=size
                if dim==0:
                    build=size
    return decide,build


for n in (2,3,4):
    hist=Counter()
    graphs=set()
    pairs=list(combinations(range(n),2))
    for labels in product([None,0,1],repeat=len(pairs)):
        edges=tuple((i,j,k) for (i,j),k in zip(pairs,labels) if k is not None)
        shape=tuple((i,j,0) for i,j,k in edges)
        if rank_info(n,shape)[1]:
            continue
        graphs.add(shape)
        count,bad=cycles(n,edges)
        assert quadratic(n,edges)==(bad is None)
        costs=minimum(n,edges)
        expected=(bad,None) if bad else (count,len(edges))
        assert costs==expected,(n,edges,costs,expected)
        hist[costs]+=1
    print(n,'graphs',len(graphs),'assignments',sum(hist.values()),'costs',dict(hist))
assert quadratic(3,((0,1,1),(1,2,0),(0,2,1)))
assert not quadratic(3,((0,1,1),(1,2,0),(0,2,0)))
print('PASS')

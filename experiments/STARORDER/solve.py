"""Known star. Zero-based leaf labels, query(i,j) reports Pr(i before j).
Returns positive rational weights up to scale, ordered representatives and call count.
"""
from fractions import Fraction as F

def fit(m, query, eps):
    if not isinstance(eps, F) or not 0 < eps <= F(1,100) or m < 2:
        raise ValueError('Need m >= 2 and a rational epsilon in (0, 1/100].')
    anchors = []
    parent = {}
    factors = {}
    edges = {}
    calls = 0
    for i in range(m):
        lo, hi = 0, len(anchors)
        while lo < hi:
            mid = (lo + hi) // 2
            j = anchors[mid]
            value = query(i,j)
            if not isinstance(value, (int,F)):
                raise TypeError('Expected rational probabilities.')
            p = min(F(1),max(F(0),F(value)))
            calls += 1
            if F(1,3) <= p <= F(2,3):
                parent[i] = j
                factors[i] = p/(1-p)
                break
            if p < F(1,3):
                hi = mid
                edges[i,j] = max(eps,p)
            else:
                lo = mid + 1
                edges[j,i] = max(eps,1-p)
        else:
            anchors.insert(lo,i)
            parent[i] = i
            factors[i] = F(1)
    weights = {anchors[-1]: F(1)}
    for t in range(len(anchors)-2,-1,-1):
        a,b = anchors[t:t+2]
        p = edges[a,b]
        weights[a] = weights[b]*p/(1-p)
    return [weights[parent[i]] * factors[i] for i in range(m)], anchors, calls

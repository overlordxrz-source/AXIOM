"""Context-dependent network acquisition. All probabilities integer quarters."""
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import prod
import json
import resource

from experiments.f002 import connected, formula, trees

BLOCK = [(0,2,0),(2,1,1),(2,1,2)]
NETWORK = BLOCK+[(0,1,3)]


def decision(edges, probs, costs):
    worlds = tuple(range(1 << len(costs)))
    mass = [prod(p if w >> i & 1 else 4-p for i,p in enumerate(probs)) for w in worlds]
    truth = [connected(edges,w) for w in worlds]

    @cache
    def solve(active):
        weight = sum(mass[w] for w in active)
        yes = sum(mass[w] for w in active if truth[w])
        if yes in (0,weight):
            return 0, (), yes
        options = {}
        for i,c in enumerate(costs):
            left = tuple(w for w in active if not (w >> i & 1))
            right = tuple(w for w in active if w >> i & 1)
            if left and right:
                options[i] = weight*c+solve(left)[0]+solve(right)[0]
        best = min(options.values())
        return best, tuple(i for i,v in options.items() if v==best), yes
    result = solve(worlds)
    solve.cache_clear()
    return result


def profiles(probs,costs):
    # Triples of expected prefix cost, success mass and optimal residual cost,
    # scaled by 64. Construct directly from Boolean values, not graph traversal.
    worlds = list(product((0,1),repeat=3))
    mass = {w:prod(p if b else 4-p for p,b in zip(probs,w)) for w in worlds}

    @cache
    def paths(active):
        total = sum(mass[w] for w in active)
        yes = sum(mass[w] for w in active if w[0] and (w[1] or w[2]))
        if yes in (0,total):
            return {(0,yes,0)},0
        options = set()
        for i,c in enumerate(costs):
            parts = [tuple(w for w in active if w[i]==b) for b in (0,1)]
            if all(parts):
                for l,r in product(*(paths(part)[0] for part in parts)):
                    options.add((c*total+l[0]+r[0], l[1]+r[1], l[2]+r[2]))
        value = min(a+e for a,r,e in options)
        options.add((0,0,value))
        return options,value
    result = paths(tuple(worlds))
    paths.cache_clear()
    return result


def boundary(n):
    edges = [(0,2,0),(2,1,1),(0,3,2),(3,1,3),(2,3,4)][:n]
    target = sum(1<<w for w in range(1<<n) if connected(edges,w))
    masks = [sum(1<<w for w in range(1<<n) if w>>i & 1) for i in range(n)]
    count = matches = 0
    for t in trees(n):
        for order in permutations(masks):
            count += 1
            matches += formula(t,order)[0] == target
    return [count,matches]


def main():
    for w in range(16):
        expected = bool(w & 1 and w & 6)
        if connected(BLOCK,w) != expected or connected(NETWORK,w) != bool(expected or w&8):
            raise ValueError('wrong terminals')
    controls = [boundary(n) for n in (4,5)]
    if not controls[0][1] or connected(NETWORK,8)==connected(BLOCK,8):
        raise ValueError('mapping control')
    print(json.dumps(dict(boundary=controls)))
    gaps = disjoint = cases = disjoint_unequal = 0
    for ps in product(range(1,4),repeat=4):
        q = ps[3]
        sides = []
        for cost in [(1,1,9),(1,3,5)]:
            base,roots,yes = decision(BLOCK,ps[:3],cost)
            triples,v = profiles(ps[:3],cost)
            if base!=v:
                raise ValueError('standalone mismatch')
            threshold = min(Fraction(q*a+(4-q)*(a+e-base),4*r) for a,r,e in triples if r)
            results = []
            for d in range(1,9):
                opt,first,_ = decision(NETWORK,ps,cost+(d,))
                whole = min(256*d+(4-q)*base,4*base+4*(64-yes)*d)
                predicted = min(4*a+4*(64-r)*d+(4-q)*e for a,r,e in triples)
                if predicted != opt or ((3 in first) != (d<=threshold)) or whole<opt:
                    raise ValueError((ps,cost,d,opt,first,predicted,threshold))
                gaps += opt<whole
                cases += 1
                results.append(first)
                if ps==(2,2,2,2) and d==4:
                    print(json.dumps(dict(cost=cost,base_64=base,yes_64=yes,base_roots=roots,
                      opt_256=opt,whole_256=whole,roots=first,threshold=str(threshold),profiles=len(triples))))
            sides.append(results)
        switched = sum(set(a).isdisjoint(b) for a,b in zip(*sides))
        disjoint += switched
        if len(set(ps))>1:
            disjoint_unequal += switched
    print(json.dumps(dict(cases=cases,gaps=gaps,disjoint=disjoint,disjoint_unequal=disjoint_unequal)))
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 512*1024**2:
        raise MemoryError('macOS RSS')


if __name__=='__main__':
    main()

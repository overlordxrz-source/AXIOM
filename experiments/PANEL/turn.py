"""Enumerate all threshold-comparison transcripts for the six-cell rule."""
from collections import Counter
from itertools import permutations,product
from graphlib import TopologicalSorter,CycleError

orders=list(permutations(range(3)))
arcs=list(permutations(range(3),2))


def relations():
    types=set()
    for mask in range(64):
        g=frozenset(e for k,e in enumerate(arcs) if mask>>k&1)
        if all((x,z) in g for x,y in g for w,z in g if w==y):
            types.add(g)
    realizable={frozenset((i,j) for i,j in arcs if row[j]-row[i]>2)
                for row in product(range(7),repeat=3)}
    assert types==realizable and len(types)==19
    return sorted(types,key=lambda g:(len(g),sorted(g)))


def incompatible(edges):
    return not any(all(p.index(x)<p.index(y) for x,y in edges) for p in orders)


def test(data,rows,cols):
    seen=[set() for _ in rows]
    known=set()
    def read(i,j):
        assert j not in seen[i]
        for k in seen[i]:
            for e in ((j,k),(k,j)):
                if e in data[i]:
                    known.add(e)
        seen[i].add(j)
    i,j,k=rows
    a,b,c=cols
    read(i,a)
    read(i,b)
    if not known:
        read(j,a)
        read(j,b)
        read(k,a)
        read(k,b)
    else:
        read(j,b)
        read(j,c)
        if {(a,b),(b,c)}<=known or {(c,b),(b,a)}<=known:
            read(k,c)
            read(k,a)
        else:
            read(i,c)
            read(j,a)
    assert sum(map(len,seen))==6
    g=TopologicalSorter()
    for x,y in known:
        g.add(y,x)
    try:
        g.prepare()
    except CycleError:
        return True
    return False


if __name__=='__main__':
    hist=Counter()
    examples={}
    good=0
    for data in product(relations(),repeat=3):
        union=frozenset.union(*data)
        h=sum(test(data,r,c) for r in orders for c in orders)
        if not incompatible(union):
            assert h==0
            good+=1
        else:
            kind='reversal' if any((y,x) in union for x,y in union) else 'ring'
            hist[kind,h]+=1
            examples.setdefault((kind,h),[sorted(r) for r in data])
    print('compatible with zero rejections',good,'incompatible',sum(hist.values()))
    for kind in ['reversal','ring']:
        print(kind,'hits out of 36 and count',sorted((h,v) for (k,h),v in hist.items() if k==kind))
        print('minimizer',examples[kind,min(h for k,h in hist if k==kind)])
    assert good+sum(hist.values())==19**3
    print('enumeration PASS, forecast 655',min(h for k,h in hist)>=6)

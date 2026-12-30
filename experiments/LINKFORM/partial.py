"""Finite counts over whole rows/columns, seeded simulation for scattered cells."""
import random
from itertools import combinations
from math import comb
from graphlib import TopologicalSorter, CycleError
from data import extract

def force(n,table):
    out=[0]*n
    for (i,j),val in table.items():
        for k in range(n):
            if (i,k) in table and table[i,k]>val+20:
                out[j]|=1<<k
    return tuple(out)

def cycle(adj,mask):
    while mask:
        live=mask
        sources=mask
        while live and sources:
            bit=live & -live
            sources &= ~adj[bit.bit_length()-1]
            live^=bit
        if not sources:
            return True
        mask^=sources
    return False

def check(n,table):
    g=TopologicalSorter()
    for (i,j),val in table.items():
        g.add(j,*(k for k in range(n) if table.get((i,k),101)<val-20))
    try:
        g.prepare()
    except CycleError:
        return True
    return False

def run(n,table):
    allmask=(1<<n)-1
    full=force(n,table)
    # A row subset gives the union of its observed constraints.
    rows=[force(n,{e:x for e,x in table.items() if e[0]==i}) for i in range(n)]
    totals=[[0,0] for _ in range(n+1)]
    def walk(mask,start,adj):
        r=cycle(adj,allmask)
        # With whole columns retained the forced comparisons form an induced graph.
        c=cycle(full,mask)
        totals[mask.bit_count()][0]+=r
        totals[mask.bit_count()][1]+=c
        if mask%1009==0:
            for axis,out in enumerate((r,c)):
                assert check(n,{e:x for e,x in table.items() if mask>>e[axis]&1})==out
        for i in range(start,n):
            walk(mask|1<<i,i+1,tuple(a|b for a,b in zip(adj,rows[i])))
    walk(0,0,(0,)*n)
    print('k subsets row_reject col_reject')
    for k,(a,b) in enumerate(totals):
        print(k,comb(n,k),a,b)
    hits=[0]*5
    for seed in range(2000):
        keys=sorted(table)
        random.Random(seed).shuffle(keys)
        for z in range(len(hits)):
            sample={e:table[e] for e in keys[:32*(z+1)]}
            found=cycle(force(n,sample),allmask)
            if seed<50:
                assert found==check(n,sample)
            hits[z]+=found
    print('scattered of 2000, budgets 32 to 160 by 32',hits)

if __name__=='__main__':
    name,labels,t=next(extract())
    n=len(labels)
    clean={e:50+3*(e[0]-e[1]) for e in t}
    broken={(0,2):0,(0,3):100,(1,2):100,(1,3):0}
    assert not cycle(force(n,clean),(1<<n)-1)
    assert cycle(force(n,broken),(1<<n)-1)
    run(n,t)
    print('PASS')

"""Detection counts and mean inspections at equal caps. Timings are end-to-end replay."""
from tables import panels,threshold
from audit import replay
from graphlib import TopologicalSorter,CycleError
from time import perf_counter
import itertools,sys

methods=('rows','columns','scatter','strip','square','random_probe','target')

def oracle(entries,gt):
    g=TopologicalSorter()
    for (i,j,x),(h,k,y) in itertools.permutations(entries,2):
        if i==h and gt(x,y):
            g.add(k,j)
    try:
        g.prepare()
    except CycleError:
        return True
    return False

def run(name,data,gap,digest,seeds):
    m,n=len(data),len(data[0])
    print('table',name,m,n,digest,flush=True)
    for scale in [2,1,4]:
        gt=threshold(gap,scale)
        for side in [6,4,8]:
            for method in methods:
                t=perf_counter()
                hits=cost=early=0
                for seed in range(seeds):
                    entries=[]
                    def read(i,j):
                        x=data[i][j]
                        entries.append((i,j,x))
                        return x
                    step=replay(m,n,read,gt,side,method,seed)
                    assert len(entries)==(step or side**2)
                    if seed<5:
                        assert len({(i,j) for i,j,x in entries})==len(entries)
                        assert oracle(entries,gt)==(step is not None)
                        if step:
                            assert not oracle(entries[:-1],gt)
                    hits+=step is not None
                    early+=step is not None and step<side**2
                    cost+=len(entries)
                print('trial',name,scale,side**2,method,seeds,hits,early,cost,round(perf_counter()-t,4),flush=True)

if __name__=='__main__':
    seeds=1000
    for args in panels():
        run(*args,seeds)
    print('PASS')

"""Exact subset cover and conditional leave-one-out envelopes. Small tables only."""
from functools import lru_cache
from itertools import combinations

def bits(mask):
    while mask:
        b=mask & -mask
        yield b.bit_length()-1
        mask^=b

def closure(adj):
    a=list(adj)
    for k,out in enumerate(a):
        if out>>k & 1:
            return None
        for i in range(len(a)):
            if a[i]>>k & 1:
                a[i]|=out
    return None if any(x>>i & 1 for i,x in enumerate(a)) else tuple(a)

def merge(a,b):
    return closure(tuple(x|y for x,y in zip(a,b)))

class Cover:
    def __init__(self,n,table,tol=10):
        self.n=n
        self.table=table
        self.gap=2*tol
        self.all=(1<<n)-1
        self.rows=[self.row(i) for i in range(n)]
        self.order={0:(0,)*n}
        self.by_first=[[] for i in range(n)]
        def grow(mask,start):
            for i in range(start,n):
                c=merge(self.order[mask],self.rows[i])
                if c is None:
                    continue
                new=mask | (1<<i)
                self.order[new]=c
                self.by_first[next(bits(new))].append(new)
                grow(new,i+1)
        grow(0,0)
        for group in self.by_first:
            group.sort(key=int.bit_count,reverse=True)

    def row(self,i,drop=None):
        keys=[j for j in range(self.n) if (i,j) in self.table and j!=drop]
        a=[0]*self.n
        for j in keys:
            a[j]=sum(1<<k for k in keys if self.table[i,k]-self.table[i,j]>self.gap)
        return tuple(a)

    @lru_cache(None)
    def partition(self,mask,k):
        if not mask:
            return ()
        if not k:
            return None
        if mask in self.order:
            return (mask,)
        if k==1:
            return None
        for b in self.by_first[next(bits(mask))]:
            if b&mask==b:
                rest=self.partition(mask^b,k-1)
                if rest is not None:
                    return (b,)+rest
        return None

    def minimum(self):
        for k in range(1,self.n+1):
            if self.partition(self.all,k) is not None:
                return k

    def companions(self,i,k):
        # Supersets of a feasible companion set can only tighten predictions.
        rest=self.all^(1<<i)
        small=[]
        for b in sorted(self.order,key=int.bit_count):
            if b & (1<<i) or any(x&b==x for x in small):
                continue
            if self.partition(rest^b,k-1) is not None:
                small.append(b)
        return small

    def envelope(self,i,j,companions):
        opts=[]
        for b in companions:
            graph=merge(self.order[b],self.row(i,j))
            if graph is None:
                continue
            lo=max([0]+[self.table[i,a]-self.gap for a in range(self.n)
                        if (i,a) in self.table and graph[a]>>j & 1])
            hi=min([100]+[self.table[i,a]+self.gap for a in bits(graph[j]) if (i,a) in self.table])
            if lo<=hi:
                opts.append((lo,hi,b))
        return min((a,c) for a,b,c in opts),max((b,c) for a,b,c in opts)

    def audit(self):
        k=self.minimum()
        fits=self.partition(self.all,k)
        out=[]
        for i in range(self.n):
            choices=self.companions(i,k)
            for j in range(self.n):
                if (i,j) not in self.table:
                    continue
                (lo,l),(hi,h)=self.envelope(i,j,choices)
                assert lo<=self.table[i,j]<=hi
                for val,b in [(lo,l),(hi,h)]:
                    row=dict(self.table)
                    row[i,j]=val
                    groups=(b|(1<<i),)+self.partition(self.all^(1<<i)^b,k-1)
                    assert len(groups)<=k
                    check_groups(self.n,row,groups,self.gap)
                out.append([i,j,lo,hi,l,h])
        return dict(k=k,groups=fits,compatible_nonempty=len(self.order)-1,extrema=out)

def check_groups(n,table,groups,gap):
    """Independent forward test of a proposed group using actual intervals."""
    from graphlib import TopologicalSorter
    assert sorted(i for b in groups for i in bits(b))==list(range(n))
    for group in groups:
        g=TopologicalSorter()
        for i in bits(group):
            for j in range(n):
                if (i,j) not in table:
                    continue
                g.add(j,*(k for k in range(n) if (i,k) in table and table[i,j]-table[i,k]>gap))
        order=list(g.static_order())
        for i in bits(group):
            lower=0
            for j in order:
                if (i,j) in table:
                    lower=max(lower,2*table[i,j]-gap)
                    assert lower<=2*table[i,j]+gap

if __name__=='__main__':
    from data import extract
    import json
    for name,labels,t in extract():
        solver=Cover(len(labels),t)
        print(json.dumps(dict(source=name,**solver.audit())),flush=True)

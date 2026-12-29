"""When can a named depth plan run in a prescribed order? Integers only."""
from functools import cache
from itertools import product
from heapq import heapify, heappop, heappush

def alignment(depth):
    scale=1<<max(depth)
    pos=0
    bad=[]
    for i,d in enumerate(depth):
        size=scale>>d
        if pos%size:
            bad.append(i)
        pos+=size
    if pos!=scale:
        raise ValueError('not a complete depth profile')
    return bad

def greedy(w):
    heap=[(v,i,(i,)) for i,v in enumerate(w)]
    heapify(heap)
    total=0
    depth=[0]*len(w)
    legal=True
    while len(heap)>1:
        a,_,s=heappop(heap)
        b,_,t=heappop(heap)
        u=s+t
        legal &= max(u)-min(u)+1==len(u)
        for i in u:
            depth[i]+=1
        total+=a+b
        heappush(heap,(a+b,min(u),u))
    return total,tuple(depth),legal

@cache
def ordered(w):
    if len(w)==1:
        return 0
    return sum(w)+min(ordered(w[:k])+ordered(w[k:]) for k in range(1,len(w)))

@cache
def unconstrained(w):
    if len(w)==1:
        return 0
    return sum(w)+min(unconstrained(tuple(x for j,x in enumerate(w) if mask>>j&1))+
                      unconstrained(tuple(x for j,x in enumerate(w) if not mask>>j&1))
                      for mask in range(1,1<<(len(w)-1)))

@cache
def profiles(n):
    if n==1:
        return {(0,)}
    return {tuple(d+1 for d in l+r) for i in range(1,n) for l in profiles(i) for r in profiles(n-i)}

if __name__=='__main__':
    assert alignment((2,1,2))==[1] and not alignment((1,2,2))
    assert greedy((1,5,1))[0]==9 and ordered((1,5,1))==13
    # Unit price per cut: every full binary tree uses n-1 cuts, unlike length-based cost.
    assert len((1,5,1))-1==2 and ordered((1,5,1))!=2
    print('n total legal depths_only cost_only dearer max_gap tight_nonzero')
    examples={}
    for n in range(3,8):
        counts=[0]*4
        largest=tight=0
        for w in product(range(1,5),repeat=n):
            base,d,legal=greedy(w)
            opt=ordered(w)
            bad=alignment(d)
            assert base==unconstrained(tuple(sorted(w)))==sum(v*k for v,k in zip(w,d))
            assert (not bad)==(d in profiles(n))
            assert not legal or not bad
            assert not bad or not legal
            assert 0<=opt-base<=sum(w[i] for i in bad)
            assert (0 not in bad and n-1 not in bad)
            good=any(all(a<=b+int(i in bad) for i,(a,b) in enumerate(zip(candidate,d)))
                     for candidate in profiles(n))
            assert good
            if len(set(w))==1:
                assert opt==base
            if not bad:
                assert opt==base
            j=0 if legal else 1 if not bad else 2 if opt==base else 3
            examples.setdefault(j,(w,d,base,opt))
            counts[j]+=1
            largest=max(largest,opt-base)
            tight+=int(0<opt-base==sum(w[i] for i in bad))
        print(n,sum(counts),*counts,largest,tight)
    print('examples',examples)

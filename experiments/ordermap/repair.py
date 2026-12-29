"""Repair a particular profile. Return tree, named repaired depths and slack numerator."""
from itertools import product
from check import alignment,greedy,ordered,profiles

def repair(d):
    bad=set(alignment(d))
    bits=1+max(d)
    pos=slack=0
    starts=[]
    for i,k in enumerate(d):
        width=1<<(bits-k)
        size=width//2 if i in bad else width
        start=((pos+size-1)//size)*size
        assert pos<=start and start+size<=pos+width
        starts.append(start)
        pos+=width
        slack+=width-size
    depths=[None]*len(d)
    def tree(lo,hi,level):
        if hi==lo+1:
            depths[lo]=level
            return lo
        # First bit where these selected cells differ. Omit unary nodes.
        b=(starts[lo]^starts[hi-1]).bit_length()-1
        mid=next(i for i in range(lo,hi) if (starts[i]>>b)&1)
        return tree(lo,mid,level+1),tree(mid,hi,level+1)
    return tree(0,len(d),0),tuple(depths),slack

def assess(w):
    base,d,legal=greedy(w)
    bad=alignment(d)
    t,a,slack=repair(d)
    assert a in profiles(len(w))
    assert all(v<=d[i]+(i in bad) for i,v in enumerate(a))
    bill=sum(v*k for v,k in zip(w,a))
    cap=sum(w[i] for i in bad)-min(w)*slack.bit_count()
    assert ordered(w)<=bill<=base+cap
    return base,ordered(w),bill,cap,t,a

if __name__=='__main__':
    print('n total optimum_equal_repair sharp_positive')
    for n in range(3,8):
        hit=tight=0
        for w in product(range(1,5),repeat=n):
            base,opt,bill,cap,_,_=assess(w)
            hit+=bill==opt
            tight+=0<cap==opt-base
        print(n,4**n,hit,tight)
    for w in [(1,5,1),(2,2,1),(2,1,1,1),(1,3,1,3,1)]:
        print(w,assess(w))

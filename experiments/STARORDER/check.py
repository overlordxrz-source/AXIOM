"""Run locally with python3 -B experiments/STARORDER/check.py. Exact fractions."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from solve import fit

eps = F(1,100)

def prob(w,i,j):
    return F(w[i],w[i]+w[j])

def check(w, noise):
    m=len(w)
    seen=set()
    def read(i,j):
        assert i>j and (i,j) not in seen
        seen.add((i,j))
        p=prob(w,i,j)
        if noise=='round':
            z=round(p*50)*F(1,50)
        elif noise=='sign':
            z=F(int(p>F(1,2)))
        else:
            s={'exact':0,'low':-1,'high':1,'alternating':(-1)**len(seen)}[noise]
            z=min(1,max(0,p+s*eps))
        assert abs(z-p)<=eps
        return z
    out,anchors,count=fit(m,read,eps)
    assert min(out)>0 and all(w[i]<w[j] for i,j in zip(anchors,anchors[1:]))
    assert len(seen)==count<=sum(i.bit_length() for i in range(1,m))<=m*(m-1).bit_length()
    gap=max(abs(prob(w,i,j)-prob(out,i,j)) for i,j in combinations(range(m),2))
    assert gap<=14*eps
    return count,gap

def obstructions():
    fixed=0
    for m in range(2,8):
        for i,j in combinations(range(m),2):
            a=[1]*m
            a[i],a[j]=100,10000
            b=a.copy()
            b[i],b[j]=b[j],b[i]
            assert abs(prob(a,i,j)-prob(b,i,j))>2*14*eps
            for k,l in combinations(range(m),2):
                if (k,l)!=(i,j):
                    assert abs(prob(a,k,l)-prob(b,k,l))<=2*eps
            fixed+=1
    print('fixed missing-pair witnesses',fixed)
    x=F(51,49)
    assert prob([x,1],0,1)-F(1,2)==eps
    assert prob([x,1/x],0,1)-F(1,2)==2*eps/(1+4*eps**2)
    drift=F(49,51)**20
    gap=F(1,2)-drift/(1+drift)
    assert gap>14*eps
    print('broken equal-chain gap',gap,'approx',round(float(gap),6))

def main():
    obstructions()
    for noise in ('exact','low','high','alternating','round'):
        trials=[check(w,noise) for w in product((1,2,4,10000),repeat=5)]
        print(noise,len(trials),'max calls',max(x for x,_ in trials),'max gap',max(y for _,y in trials))
    trials=[check(w,'sign') for w in permutations([100**i for i in range(6)])]
    print('six separated permutations',len(trials),'max calls',max(x for x,_ in trials))
    for w in ([1]*64,[1,10**18]*32,[2**i for i in range(64)],[100**i for i in range(64)]):
        trials=[check(w,s) for s in ('exact','low','high','alternating','round')]
        print('64 leaves, distinct weights',len(set(w)),'max calls',max(x for x,_ in trials),
              'max gap (decimal display)',round(float(max(y for _,y in trials)),8))
    print('PASS')
if __name__=='__main__':
    main()

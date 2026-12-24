"""AXIOM v2 outside check. Python 3.10+ standard library. Run python check_119040.py [lives]."""
from collections import Counter
from fractions import Fraction as F
from math import comb, log2, sqrt
from random import Random
from statistics import mean, stdev
import sys

P, K, S, D, B = 31, 961, 64, 12, 12
L = 2*930*S
z = F(1,4096)
rprob = [F(1 << (11-r),4095) for r in range(B)]
a = sum(p*(r+F(1,2)) for r,p in enumerate(rprob))
b = sum(p*(F(1,2)+max(1,F(23,2)-r)) for r,p in enumerate(rprob))
def bound(n):
    # All-negative transcript. Upper bounds for successive newly covered mass.
    slopes = [F(1,2*n)]*n + [F(1,4*n)]*n + [z]*1024
    unseen, total = F(1), F(0)
    for gain in slopes:
        total += unseen
        unseen -= gain
    assert unseen == 0 and total == F(9*n,8)+F(257,2)
    return total
def exact():
    assert sum(rprob)==1 and (a,b)==(F(4087,2730),F(18023,1638))
    m = F(30,31)*(2+126*F(30,31))+F(1,31)*(60+63*F(60,31))
    assert m==F(3900,31)
    tail, prob = F(0), F(1)
    for d in range(10):
        tail += 1+prob
        prob /= 29-d
    # Looser bound uses just two possible tuples after two examples.
    simple = 12+12*b+a*(961+m+20)
    upper = 12+12*b+a*(961+m+tail)
    lower = bound(961)+bound(900)+120
    rival = 2/(1-z)+a*1861+2*b+125
    for name,val in [('E survivors',m),('stored upper simple',simple),('stored upper refined',upper),
                     ('no store lower',lower),('gap at least',lower-upper),
                     ('form-only upper',rival)]:
        print(name, val, float(val))
    print('expected information (bits)',log2(930/S)+sum(comb(63,k)*(1/930)**k*(929/930)**(63-k)*log2(1+k) for k in range(64)))
    print('fresh with two sweeps',.5*((K+1)/2+11.5)+.25*(K+(K+1)/2+10.5)+.25*(2*K+512.5))
    assert upper < simple < 1802 < lower < rival < 2936

def rank_cost(counts, true, d, doubt):
    # d informative examples already solved. Integer weights avoid floating point ties.
    weights = Counter(counts.values())
    if doubt:
        weights[0] += K-len(counts)
    scale = K**(d+1)
    def weight(n):
        return n*scale + (L if doubt else 0)
    w = weight(counts[true])
    assert w>0
    nonzero = 0
    for r in range(12):
        # For each possible score v, count how many of v/2^j strictly outrank
        # and weakly outrank w/2^r. Include the queried item in the weak count.
        twice_rank = 1
        for n,mult in weights.items():
            x = weight(n)<<r
            twice_rank += mult*(min(12,((x-1)//w).bit_length())+min(12,(x//w).bit_length()))
        bill = (twice_rank+max(2,23-2*r))/2
        nonzero += (1<<(11-r))*bill
    return (nonzero+bill)/4096, nonzero/4095

def pred(rule,u):
    m,h,o,c,t=rule
    return ((c*u[o]+t)%31,(m*(c*u[1-o]+t)+h)%31)
def life(g):
    # Canonical rules. Same distribution as independent original pairs of lines.
    kinds = [(g.randrange(1,31),g.randrange(31)) for _ in range(S)]
    truth = (*g.choice(kinds),g.randrange(2),g.randrange(1,31),g.randrange(31))
    names = list(zip(g.sample(range(31),12),g.sample(range(31),12)))
    u = names[0]
    x,y = pred(truth,u)
    live=[]
    for m,h in kinds:
        q = (y-h)*pow(m,-1,31)%31
        if u[0]==u[1]:
            cs = range(1,31) if x==q else ()
        else:
            c0 = (x-q)*pow(u[0]-u[1],-1,31)%31
            cs = (c0,) if c0 else ()
        for c0 in cs:
            for o in range(2):
                c = (-c0 if o and u[0]!=u[1] else c0)%31
                live.append((m,h,o,c,(x-c*u[o])%31))
    assert truth in live
    ans = [len(live)]
    base = float(a*K+b)
    raw = [(base*4095+11.5*K+1.5)/4096]*2
    repaired = [12+base*surv[0]]*2
    for d in range(1,12):
        k=pred(truth,names[d])
        guesses=[pred(f,names[d]) for f in live]
        counts=Counter(guesses)
        if d==1: ans.append(len(counts))
        for mode in (0,1):
            proxy, nz = rank_cost(counts,k,d,mode)
            raw[mode]+=proxy
            repaired[mode]+=surv[d]*nz
            if d==1: ans.append(proxy)
        live=[f for f,v in zip(live,guesses) if v==k]
        assert truth in live and len(set(live))<=2
        if d==1: ans.append(len(live))
    return ans+raw+repaired

# Skip zero objects. The informative subsequence has the law of a prefix.
surv = [float(sum(comb(12,i)*(1-z)**i*z**(12-i) for i in range(d+1,13))) for d in range(12)]
if __name__=='__main__':
    exact()
    n=int(sys.argv[1]) if len(sys.argv)>1 else 10000
    if n>1:
        g=Random(119040)
        results=[life(g) for _ in range(n)]
        print('MC lives',n,'seed 119040, mean and approx 95% half-width')
        for label,series in zip(('survivors1','distinct2','domain2 no doubt','domain2 half','survivors2',
                                 'v2 proxy no doubt','v2 proxy half','feasible no doubt','feasible half'),zip(*results),strict=True):
            print(label, round(mean(series),4), '+-',round(1.96*stdev(series)/sqrt(n),4))

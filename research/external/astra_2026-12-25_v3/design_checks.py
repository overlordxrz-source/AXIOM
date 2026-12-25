"""Synthetic logic checks only. These numbers are constructed, not model results."""
from statistics import mean,stdev
from math import sqrt
from itertools import product
from scipy.stats import t
def interval(d):
    width=t.ppf(.975,len(d)-1)*stdev(d)/sqrt(len(d))
    return tuple(round(i,4) for i in [mean(d)-width,mean(d)+width])
# 20 equally weighted families of 50. For rate r/50 let exactly the first r jobs succeed.
base=[22]*20
gain=[5,10]*10
near=dictionary=bare_good=[a+b for a,b in zip(base,gain)]
def effect(a,b):
    return interval([(i-j)/50 for i,j in zip(a,b)])
bundle=dictionary
print('T1 solver ignores far example, uses dictionary only. Bundle vs each control',effect(bundle,base),'vs dictionary',effect(bundle,dictionary))
bundle=[21,23]*10
print('T1 interference. Bundle vs controls',effect(bundle,base),'near vs random',effect(near,base),'bare vs controls',effect(bare_good,base))
# T2: only overlap counts supplied. Randomize correct slot by cycling.
counts=[0,9,1,2,3,4,5,6,7,8]
print('T2 least-overlap accuracy',mean((counts[i:]+counts[:i]).index(min(counts))==(-i)%10 for i in range(10)))
# T3: vectors e_i are identified by their index. Renaming never changes it.
def score(shift):
    vec=lambda d,i:(i+d*shift)%10
    for d,i in product(range(2), range(10)):
        assert vec(d,i)!=vec(d,(i+1)%10) # broken relation moves
    return mean(vec(0,i)==vec(1,i) for i in range(10))
print('T3 aligned and shifted top-1',score(0),score(1))
# T4: fixed method selector, no role mapping
def choose(address):return ('left','right')[address[0]]
pairs=list(product(range(2),range(2)))
assert all(choose((1-m,d))!=choose((m,d)) and choose((m,1-d))==choose((m,d)) for m,d in pairs)
print('T4 method switch succeeds even with a one-bit selector')
# T5: independent success bits, oracle verifier on proposals, no composition
print('T5 one then two unrelated attempts',mean(a for a,b in pairs),mean(a or b for a,b in pairs))

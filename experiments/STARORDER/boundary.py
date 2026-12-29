"""Additional exact checks at threshold and extreme scales, no claim of exhaustiveness."""
from fractions import Fraction as F
from itertools import combinations
from solve import fit

for e in [F(1,100), F(1,1000), F(1,1000000)]:
    worst=F(0)
    count=0
    for direction in [-1,0,1]:
        threshold=F(1,3)+direction*e
        base=(1-threshold)/threshold
        for distance in (1,2,3,4,5,7,10,20,50):
            for edge in (base,2+10*e,F(3),1/e**2):
                w=[edge**i for i in range(distance+1)]
                w.extend([base, 1/base, w[-1]/base, w[-1]*base, F(1)])
                def truth(i,j):
                    return w[i]/(w[i]+w[j])
                for s in (-1,0,1):
                    out,anchors,calls=fit(len(w),lambda i,j: truth(i,j)+s*e,e)
                    assert all(w[i]<w[j] for i,j in zip(anchors,anchors[1:]))
                    gap=max(abs(out[i]/(out[i]+out[j])-truth(i,j)) for i,j in combinations(range(len(w)),2))
                    assert gap<=7*e
                    count+=1
                    worst=max(worst,gap/e)
    print('epsilon',e,'cases',count,'max gap/epsilon (decimal display)',round(float(worst),9))
print('PASS')

"""One reproducible instance of the finite-range comparison bound."""
from fractions import Fraction as F
from itertools import combinations
from solve import fit

m=100
R=100
eps=F(1,100)
w=[1+37*i % 100 for i in range(m)]
assert sorted(w)==list(range(1,101))
pairs=list(combinations(range(m),2))
observed=set()

def read(i,j):
    observed.add(tuple(sorted((i,j))))
    answer=F(w[i],w[i]+w[j])
    rounded=round(50*answer)*F(1,50)
    assert abs(answer-rounded)<=eps
    return rounded

scores,anchors,count=fit(m,read,eps)
assert F(40,21)**7<=R<F(40,21)**8
assert count==len(observed) and count<=396
def error(i,j):
    return abs(scores[i]/(scores[i]+scores[j])-F(w[i],w[i]+w[j]))
gap=max(error(*pair) for pair in pairs)
unseen=max(error(*pair) for pair in pairs if pair not in observed)
assert unseen<=gap<=7*eps
print('pairs',len(pairs),'measured',count,'anchors',len(anchors),'predicted without asking',len(pairs)-count)
print('maximum gap',gap,'unseen maximum',unseen,'decimal percentage points',round(float(100*gap),6))
# For any one missing pair, name it (0,1). Return the same midpoint everywhere else.
u=F(R,R+1)-2*eps
b=u/(1-u)
a=[F(R),b]+[F(1)]*(m-2)
c=[b,F(R)]+[F(1)]*(m-2)
def p(x,i,j):
    return x[i]/(x[i]+x[j])
for i,j in pairs[1:]:
    mid=(p(a,i,j)+p(c,i,j))/2
    assert max(abs(mid-p(a,i,j)),abs(mid-p(c,i,j)))<=eps
radius=abs(p(a,0,1)-p(c,0,1))/2
assert radius==F(10201,39998)>7*eps
print('same answers on',len(pairs)-1,'missing pair minimax lower bound',radius)
print('PASS')

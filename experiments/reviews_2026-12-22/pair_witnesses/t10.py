import sys; sys.path.insert(0,sys.argv[1]); from rv import *
from fractions import Fraction as Fr
def C(a,l,t):
    c=sum(x*max(t-y,0) for x,y in zip(l,a));o=[c]
    for x,y in zip(l,a): c+=x*(y-t);o.append(c)
    return o
A,B,Cc=[(Fr(1,2),Fr(3,4),Fr(3,4)),(Fr(1,2),Fr(1,2),Fr(1)),(Fr(0),Fr(1,2),Fr(3,4))];l=(4,2,3)
def v(W,t):
    gs=[];
    for q in (2,1):
        for x in sorted({w[q] for w in W}): gs.append([i for i,w in enumerate(W) if w[q]==x])
    best=None
    for ch in itertools.product(range(4),repeat=len(gs)):
        L=[Fr(0)]*len(W)
        for s,gp in zip(ch,gs):
            for i in gp: L[i]+=Fr(1,2)*C(W[i],l,t)[s]
        if best is None or max(L)<best: best=max(L)
    return best
ts=[Fr(k,480) for k in range(481)];j=max((v((A,B,Cc),t),t) for t in ts);print('three',j,'pairs',[max((v(p,t),t) for t in ts) for p in ((A,B),(A,Cc),(B,Cc))]);print('losses at that t',[[str(x) for x in C(w,l,j[1])] for w in (A,B,Cc)])

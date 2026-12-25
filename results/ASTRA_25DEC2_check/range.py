"""Largest loss of a borrowed map INSIDE the price range of the 231 prices (a triangle in logarithms: ln p = W*(t1,t2,t3), t >= 0, sum 1), and how large it can be made although all 231 prices agree.  python3 range.py"""
import sys,math; sys.path.insert(0,'results/ASTRA_25DEC2_check'); sys.argv=['maps.py','none']
import numpy as np, maps as M
from fractions import Fraction as F
from decimal import Decimal,getcontext
getcontext().prec=80
GR=[(a,b,20-a-b) for a in range(21) for b in range(21-a)]
def gridp(W): e=[(Decimal(W)*k/20).exp() for k in range(21)]; return [tuple(F(e[k]) for k in g) for g in GR]
def grid(A,B,W):   # winners at the 231 prices with 80 digits; smallest relative lead of the winner
    lead=1; diff=0; wa=[0]*len(A); L=[]
    for p in gridp(W):
        a=[M.dot(r,p) for r in A]; b=[M.dot(r,p) for r in B]; i,j=a.index(min(a)),b.index(min(b)); diff+=i!=j; wa[i]+=1
        for c in(a,b): s=sorted(c); lead=min(lead,float(s[1]/s[0]-1))
    return diff,wa,lead
def inrange(p,W):   # corner points: all three t >= 0
    if min(p)<=0: return False
    l=[math.log(x) for x in p]; m=sum(l)/3; return all(x-m>=-W/3-1e-12 for x in l)
def loss_range(A,B,W,n=400001):
    """corners of regions inside the range exactly; the three curved sides of the range on n points each (a ratio of two linear costs has no maximum strictly inside a region)"""
    best=(-1,None,'')
    for p,w in M.table(M.ints(B)).items():
        if inrange(p,W):
            c=[M.dot(r,p) for r in A]; m=min(c)
            for i in w:
                v=float(F(c[i],m)-1)
                if v>best[0]: best=(v,tuple(float(F(x,min(p))) for x in p),'corner of a region')
    Af,Bf=np.array(A,float),np.array(B,float); s=np.linspace(0,W,n)
    for z in range(3):
        l=np.zeros((n,3)); l[:,(z+1)%3]=s; l[:,(z+2)%3]=W-s; P=np.exp(l); a=P@Af.T; j=(P@Bf.T).argmin(1); v=a[np.arange(n),j]/a.min(1)-1; k=int(v.argmax())
        if v[k]>best[0]: best=(float(v[k]),tuple(float(x) for x in P[k]/P[k].min()),'side of the range')
    return best
def say(name,A,B,Ws,hexagon=True):
    print(name)
    for W in Ws:
        d,w,lead=grid(A,B,W); v=loss_range(A,B,W); h=M.loss(M.ints(A),M.ints(B),M.hexa(F(math.exp(W/2))))[0]
        print('  W %2d | 231 prices: another winner at %d, wins %s, smallest lead of a winner %.1e | largest extra cost: hexagon of exact_loss.py %.3e | whole range of the 231 prices %.4g at prices %s (%s) | bound e^(2W) = %.3g'%(W,d,w,lead,float(h),v[0],' : '.join('%.4g'%x for x in v[1]),v[2],math.exp(2*W)))
A=[(F(1,1000),F(1,10**9),F(12000000)),(F(1,10),F(10**7),F(1,10**9)),(F(10000),F(100),F(250,3))]; B=[(A[1][0],)+A[0][1:],(A[0][0],)+A[1][1:],A[2]]
if __name__=='__main__':
    say("Astra's 100-fold example",A,B,(8,12,16))
    print('  largest extra cost if no price may exceed another by more than a factor m (exact):',' | '.join('m=%.0e: %.3g'%(m,float(M.loss(M.ints(A),M.ints(B),M.hexa(m))[0])) for m in(10**4,10**5,10**6,5*10**6,10**7,2*10**7,10**8,10**9,10**10,10**12)))

# Counterexample in tries. Field: 10 of 1000 yes/no instruments show the 10 bits of the hidden answer x (uniform), the other 990 show fresh coin flips. A test = read one instrument or propose one x.
import numpy as np
from math import comb
from fractions import Fraction as Fr
k,M=10,1000
# exact best single-problem success without memory, budget T: which instruments matter is uniform -> only the number c of ones among t readings says anything, and only about the weight of x.
def best(T):
    b=(Fr(0),0)
    for t in range(T):
        tot=Fr(0)
        # P(c|w)= sum_j hyper(j informative among t) sum_i hyper(i ones among j | w) * binom(t-j, c-i)/2^(t-j)
        pc=[[Fr(0)]*(t+1) for _ in range(k+1)]
        for w in range(k+1):
            for j in range(min(t,k)+1):
                pj=Fr(comb(k,j)*comb(M-k,t-j),comb(M,t))
                for i in range(min(j,w)+1):
                    if j-i>k-w: continue
                    pi=Fr(comb(w,i)*comb(k-w,j-i),comb(k,j))
                    for e in range(t-j+1): pc[w][i+e]+=pj*pi*Fr(comb(t-j,e),2**(t-j))
        for c in range(t+1):
            v=sorted(((pc[w][c],comb(k,w)) for w in range(k+1)),reverse=True); g=T-t
            for p,m in v:
                u=min(g,m); tot+=p*u/2**k; g-=u
                if g==0: break
        if tot>b[0]: b=(tot,t)
    return b
T=11; b=best(T); print('budget',T,'| any order of answers, whatever its experience:',T/2**k,'| best without memory, questions allowed (non-adaptive number of readings):',float(b[0]),'with',b[1],'readings | knows its instruments: 1.0')
rng=np.random.default_rng(5)
def life(n):
    # learner finds x itself (guessing, random order) while reading all instruments, until each bit has exactly one matching instrument; then 10 readings + 1 proposal, falls back if wrong
    S=rng.permutation(M)[:k]; match=np.ones((k,M),bool); bill=0; learn=0
    for a in range(n):
        x=rng.integers(0,2,k); z=rng.integers(0,2,M); z[S]=x
        if (match.sum(1)==1).all():
            bill+=k+1; g=np.array([z[np.argmax(match[i])] for i in range(k)])
            if (g!=x).any(): bill+=rng.integers(1,2**k+1)
        else:
            bill+=M+rng.integers(1,2**k+1); learn+=1
            for i in range(k): match[i]&=(z==x[i])
    return bill,learn
for n in (20,50,100,400):
    r=np.array([life(n) for _ in range(300)]); print('problems',n,'learner total tests',r[:,0].mean().round(),'practice problems',r[:,1].mean().round(1),'| any order, any experience',n*(2**k+1)/2)
# short but expensive helper: table for discrete logs, order n
p=1000003; n=p-1
g=next(g for g in range(2,50) if all(pow(g,n//q,p)!=1 for q in [f for f in range(2,n+1) if n%f==0 and all(f%d for d in range(2,int(f**.5)+1))]))
W=100000; tab={}; v=1
for i in range(W): tab[v]=i; v=v*g%p
giant=pow(g,n-W,p); steps=[]; 
for _ in range(3000):
    x=int(rng.integers(0,n)); h=pow(g,x,p); c=1
    while h not in tab: h=h*giant%p; c+=1
    assert True; steps.append(c)
def bsgs(x,b):   # b baby + b giant steps, nothing kept
    t={};v=1
    for i in range(b): t[v]=i; v=v*g%p
    G=pow(g,n-b,p); h=pow(g,x,p)
    for j in range(b):
        if h in t: return True
        h=h*G%p
    return False
print('discrete logs, group order',n,'| table 100000 steps once, then max steps',max(steps),'mean',np.mean(steps),'| fresh, 100 steps per problem (50+50): solves',np.mean([bsgs(int(rng.integers(0,n)),50) for _ in range(20000)]),'| fresh needs up to',2*int(n**.5+1),'steps')

import random,math
random.seed(3)
def clip(x): return min(.98,max(.02,x))
T={8:2.365-0.059,10:2.262,12:2.201,16:2.131,24:2.069}   # two-sided 95% t, n-1 df
T[8]=2.365
def ci_above(d):
    n=len(d); m=sum(d)/n; s=math.sqrt(sum((x-m)**2 for x in d)/(n-1)); return m-T[n]*s/math.sqrt(n)>0
def b(p,k): return sum(random.random()<p for _ in range(k))/k
print('A: note arm must beat BOTH none and false note (95% interval over problems); 8 tries per arm; base rate .25 +- .12; gain differs by .10 between problems')
for n in (10,16,24):
    for g in (0,.15,.30,.45):
        w=0
        for _ in range(4000):
            d1=[];d2=[]
            for _ in range(n):
                p=clip(random.gauss(.25,.12)); q=clip(p+random.gauss(g,.10 if g else 0)); a,f,h=b(p,8),b(p,8),b(q,8); d1.append(h-a); d2.append(h-f)
            w+=ci_above(d1) and ci_above(d2)
        print(f'  problems {n:2d} true gain {g:.2f}: called yes in {w/4000:.2f}')
# DING3: how many problems end with a right-method right try AND a right-method slipped try in the same arm, under ROOM1's stopping rule
def label(a,t):
    if a>=5: return 'E'
    if t>=max(a+3,5): return 'U'
    return 'H' if a<=2 and t<=2 else '-'
def problem(pa,pt,s):
    def arm(p,k): return [('r' if random.random()<p else ('s' if random.random()<s else 'm')) for _ in range(k)]
    A=[]
    while len(A)<8 and A.count('r')<5: A+=arm(pa,2)
    if A.count('r')>=5: return A,[]
    a=A.count('r'); B=[]
    while len(B)<8:
        t=B.count('r'); r=8-len(B)
        if len({label(a,t+i) for i in range(r+1)})==1: break
        B+=arm(pt,2)
    return A,B
print('DING3: share s of wrong tries with right method and a later slip; rates per problem drawn from a beta with the given mean, strength 2')
for ma,mt,s in ((.08,.08,.24),(.10,.25,.36),(.20,.45,.36),(.30,.60,.36)):
    P=[0]*3; pr=[0]*2; N=1500; tries=0
    for _ in range(N):
        allp=0; smp=0; pairs=0
        for _ in range(24):
            pa=random.betavariate(2*ma,2*(1-ma)); pt=random.betavariate(2*mt,2*(1-mt)); A,B=problem(pa,pt,s); ok=ok2=False; tries+=len(A)+len(B)
            for X,q in ((A,s/2),(B,s)):
                r=X.count('r'); sl=X.count('s')
                if r and sl: ok=True; pairs+=min(r,sl)
                w=[x for x in X if x!='r']; random.shuffle(w)
                if r and 's' in w[:3] and len(A)and A.count('r')<5: ok2=True
            allp+=ok; smp+=ok2
        P[0]+=allp; P[1]+=smp; pr[0]+=pairs
    print(f'  mean right alone {ma:.2f} told {mt:.2f}, slips {s:.2f} of wrong: problems with both kinds in one arm {P[0]/N:.1f} of 24 (if all tries were sorted), {P[1]/N:.1f} in the sample WHY1 sorts; disjoint pairs {pr[0]/N:.1f}; tries made {tries/N:.0f}')

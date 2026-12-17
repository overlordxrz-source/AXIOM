import numpy as np, itertools, time
n=15; Z=((np.arange(2**n)[:,None]>>np.arange(n))&1).astype(np.int8); P=2**np.arange(n)
R=[np.roll(Z,-k,1) for k in range(n)]
def val(y): return len(np.unique(y@P))==2**n
rng=np.random.default_rng(0)
# 3,1: a ^ (b^s)&(c^t)
res={}
ok=[(b,c,s,t) for b,c in itertools.permutations(range(1,n),2) for s in (0,1) for t in (0,1) if val(R[0]^((R[b]^s)&(R[c]^t)))]
print('3,1',len(ok),ok[:12])
t0=time.time()
def rnd(name,g,m,ns,lim=6000):
    ok=[];seen=set();k=0
    while k<lim and time.time()-t0<500:
        o=tuple(map(int,rng.choice(np.arange(1,n),m,replace=False))); s=tuple(map(int,rng.integers(0,2,ns)))
        if (o,s) in seen: continue
        seen.add((o,s)); k+=1
        if val(g(o,s)): ok.append((o,s))
    print(name,len(ok),'/',k,ok[:14],round(time.time()-t0),flush=True)
# r=1,d=5: variants of a 4-input h with P(h)=1/4
rnd('5,1 (b^c)(d^e)',lambda o,s:R[0]^((R[o[0]]^R[o[1]]^s[0])&(R[o[2]]^R[o[3]]^s[1])),4,2)
rnd('5,3 abc^(de)',lambda o,s:R[0]^R[o[0]]^R[o[1]]^((R[o[2]]^s[0])&(R[o[3]]^s[1])),4,2)

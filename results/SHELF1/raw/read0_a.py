import random, json, bisect
from collections import deque
import numpy as np
R=random.Random(12345); rnd=R.random

def lumps(N,stop,reps):
    tot=0
    for _ in range(reps):
        n=N;s=N
        while n>stop:
            # ordered pair of distinct lumps, uniform
            a=int(rnd()*n); b=int(rnd()*(n-1))
            if b>=a: b+=1
            k=(a<s)+(b<s)
            if k: s-=k; n-=1
        tot+=s
    return tot/reps

def wager(target,reps=20_000_000,seed=1):
    g=np.random.default_rng(seed); tot=0.0; done=0
    while done<reps:
        m=min(2_000_000,reps-done)
        x=np.full(m,18.0); act=np.ones(m,bool)
        for t in range(20):
            w=g.random(m)<0.6
            x=np.where(act,np.where(w,x*1.5,x*0.5),x)
            act&=(x<target)&(x>4.5)
        tot+=x.sum(); done+=m
    return tot/done

def ledge(n=2040,reps=2000):
    tot=0
    for _ in range(reps):
        o=list(range(n));R.shuffle(o);a=[0]*n
        for i in o:
            if not(a[i-1] and a[(i+1)%n]): a[i]=1
        tot+=sum(1 for i in range(n) if a[i] and a[i-1]+a[(i+1)%n]!=1)
    return tot/reps

def networks(n=2040,stop=1020,reps=1000):
    tot=0
    for _ in range(reps):
        nets=[1]*n
        while len(nets)>stop:
            a,b=R.sample(range(len(nets)),2)
            if a>b:a,b=b,a
            nets[a]+=nets[b]; nets[b]=nets[-1]; nets.pop()
        tot+=nets.count(1)
    return tot/reps

def sawmill(N=6_000_000):
    t=0.0; q=deque(); tot=0.0; k=0
    for _ in range(N):
        t+=R.expovariate(1/7)
        while q and q[0]<=t: q.popleft()
        if len(q)>=6: continue
        d = q[-1]+7 if q else t+14
        q.append(d); tot+=d-t; k+=1
    return tot/k

def batches(newest_first,chains=20000,days=4000,seed=2):
    g=np.random.default_rng(seed)
    b1=np.zeros(chains);b2=np.zeros(chains); tot=0.0
    for d in range(days+100):
        a=[np.full(chains,62.0),b1,b2]  # ages 0,1,2
        need=g.random(chains)*124
        for i in ((0,1,2) if newest_first else (2,1,0)):
            u=np.minimum(a[i],need); a[i]=a[i]-u; need=need-u
        if d>=100: tot+=a[2].sum()
        b1,b2=a[0],a[1]
    return tot/(chains*days)

def line(L,l,mind,n=1200,reps=2000):
    tot=0
    for _ in range(reps):
        s=[]
        for _ in range(n):
            x=rnd()*(L-l); i=bisect.bisect(s,x)
            if (i and x-s[i-1]<mind) or (i<len(s) and s[i]-x<mind): continue
            s.insert(i,x)
        tot+=len(s)*l
    return tot/reps

def rumour(N=6360,k=318,reps=1000):
    tot=0
    for _ in range(reps):
        x=N-k;y0=k;y1=0
        while y0+y1:
            first = rnd()*(y0+y1)<y0
            if rnd()*N<x: x-=1;y0+=1
            elif first: y0-=1;y1+=1
            else: y1-=1
        tot+=x
    return tot/reps

jobs={1:lambda:lumps(840,560,20000),3:lambda:wager(72),7:ledge,8:networks,10:lambda:wager(36,seed=3),
14:sawmill,23:lambda:batches(True),24:lambda:line(14400,36,72),28:lambda:batches(False),
33:lambda:lumps(2640,1320,4000),39:lambda:line(15200,38,38),40:rumour}
opens={1:"Bounced pairs change nothing; pairs keep being drawn until 560 lumps remain.",
14:"'Time from arriving until unloaded' taken as waiting plus unloading; the lorry being unloaded counts among the six.",
23:"Demand taken as continuous uniform on 0 to 124.",28:"Demand taken as continuous uniform on 0 to 124.",
40:"Picking oneself counts as picking someone who already knows."}
if __name__=="__main__":
    import time
    out=[]
    for i,f in jobs.items():
        t=time.time();v=f();print(i,v,time.time()-t,flush=True)
        out.append({"id":i,"value":round(v,4),"open":opens.get(i,"")})
        json.dump(out,open("/private/tmp/claude-501/s/723110316957/scratchpad/shelf1/read0_a.json","w"),indent=1)

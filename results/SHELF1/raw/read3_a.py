import random, json, math, statistics as st
from collections import deque
OUT='/private/tmp/claude-501/s/723110316957/scratchpad/shelf1/read3_a.json'
R=random.Random(12345); U=R.random

def report(i,xs):
    m=sum(xs)/len(xs); se=st.pstdev(xs)/math.sqrt(len(xs))
    print(i,m,"se",se,flush=True); return m

def queue(cap,mean,s,sc,n=6000000,batches=30):
    res=[]
    for b in range(batches):
        t=0.0; dep=deque(); tot=0.0; k=0
        for _ in range(n//batches):
            t+=R.expovariate(1/mean)
            while dep and dep[0]<=t: dep.popleft()
            if len(dep)>=cap: continue
            d=(dep[-1]+s) if dep else t+sc
            dep.append(d); tot+=d-t; k+=1
        res.append(tot/k)
    return res

def thread(L,stop,n=400000):
    res=[]
    for _ in range(n):
        x=L
        while x>stop:
            a=U(); b=U()
            if a>b: a,b=b,a
            x*=sorted((a,b-a,1-b))[1]
        res.append(x)
    return res

def mine(n=200000):
    res=[]
    for _ in range(n):
        f=1 if U()<0.5 else -1; p=0; k=0
        while -6<p<6:
            if U()<0.75: f=-f
            p+=f; k+=1
        res.append(9*k)
    return res

def rumour(N,n0,q,reps):
    res=[]
    for _ in range(reps):
        # people 0..n0-1 start; all N numbers equally likely
        heard=bytearray(N); heard[:n0]=b'\1'*n0
        sp=list(range(n0)); c=[0]*N; unheard=N-n0
        while sp:
            i=int(U()*len(sp)); a=sp[i]; t=int(U()*N)
            if not heard[t]:
                heard[t]=1; unheard-=1
                if q>=1 or U()<q: sp.append(t)
            else:
                c[a]+=1
                if c[a]==2:
                    sp[i]=sp[-1]; sp.pop()
        res.append(unheard)
    return res

def stock(start,dmax,reorder,qty,lead,days=200000,batches=30):
    res=[]
    for b in range(batches):
        x=start; due=None; lost=0.0
        for d in range(-1000,days):
            if due==d: x+=qty; due=None
            w=U()*dmax
            if w>x:
                if d>=0: lost+=w-x
                x=0
            else: x-=w
            if x<reorder and due is None: due=d+lead
        res.append(lost/days)
    return res

def pool(days=200000,batches=30):
    res=[]
    for b in range(batches):
        x=0.0; waste=0.0
        for d in range(-1000,days):
            x+=R.expovariate(1/76)
            if x>152:
                if d>=0: waste+=x-152
                x=152
            if x>=76: x-=76
        res.append(waste/days)
    return res

def casks(n=4000):
    res=[]
    for _ in range(n):
        lots=[1]*1080
        while len(lots)>540:
            m=len(lots); i=int(U()*m); j=int(U()*(m-1))
            if j>=i: j+=1
            lots[i]+=lots[j]; lots[j]=lots[-1]; lots.pop()
        res.append(lots.count(1))
    return res

def rail(n=3000):
    import bisect
    res=[]
    for _ in range(n):
        pos=[]
        for _ in range(1200):
            x=U()*(16800-42); k=bisect.bisect_left(pos,x)
            if (k==0 or x-pos[k-1]>=84) and (k==len(pos) or pos[k]-x>=84):
                pos.insert(k,x)
        res.append(42*len(pos))
    return res

ans=[]
def add(i,f,note=""):
    ans.append({"id":i,"value":round(report(i,f()),4),"open":note})
    json.dump(ans,open(OUT,'w'),indent=1)

add(11,lambda:queue(3,13,13,26))
add(12,lambda:thread(74,74/6))
add(18,mine,"'turns right about' read as reversing direction (180 degrees)")
add(22,lambda:queue(6,12,12,24))
add(26,lambda:rumour(2280,114,1,1500),"a call to someone who already knows includes a call to oneself; the second such call stops the caller")
add(27,lambda:stock(272,136,136,272,3),"demand taken as continuous litres; no tank capacity limit given (order only below 136, so not binding)")
add(32,pool,"batch sizes read as exponential with mean 76; starting level not given (long-run, irrelevant)")
add(35,casks)
add(36,lambda:thread(24,12))
add(38,lambda:rumour(5160,258,0.25,800),"the 1-in-4 chance is decided once, when a person first hears; those who decline never start later")
add(41,lambda:stock(136,68,68,136,6),"demand taken as continuous litres")
add(43,rail,"positions continuous; a gap of exactly 42 counts as enough")

import json, numpy as np, random, math, os
D='/private/tmp/claude-501/s/723110316957/scratchpad/hole1/'
OUT=D+'sim1_out.json'
res={}
def save():
    json.dump([res[k] for k in sorted(res)],open(OUT,'w'),indent=1)
def put(ids,n,e,note=''):
    for i in ids: res[i]=dict(id=i,number=float(n),error=float(e),unclear=note if not isinstance(note,dict) else note.get(i,''))
    save(); print(ids,n,e,flush=True)
rng=np.random.default_rng(12345)

# ---------- beetle: simulation (vectorised over trials) ----------
def beetle(p,rule,N=400000):
    pos=np.zeros(N,np.int64); d=rng.integers(0,2,N)*2-1; turn=np.zeros(N,np.int64)
    steps=np.zeros(N,np.int64); alive=np.arange(N); t=0
    while alive.size:
        t+=1; m=alive.size
        tr=rng.random(m)<0.25
        x=pos[alive]; dd=np.where(tr,-d[alive],d[alive])
        tm=np.where(tr,x,turn[alive])
        nx=x+dd
        back=rng.random(m)<p
        target = tm if rule=='turn' else (0 if rule=='start' else x)
        nx=np.where(back,target,nx)
        pos[alive]=nx; d[alive]=dd; turn[alive]=tm
        done=np.abs(nx)==6
        steps[alive[done]]=t
        alive=alive[~done]
    T=steps*10.0
    return T.mean(), T.std()/math.sqrt(N)
for later,first,rule in [(0,11,'turn'),(10,13,'start'),(12,18,'undo')]:
    n,e=beetle(0.2,rule); put([later],n,e)
    a,ea=beetle(1/12,rule)
    put([first],n,e,f"The text never states the later chance, only the first years' 1 in 12, yet asks about 'this later chance'. Read as 1 in 5 (as in the sibling texts): {n:.1f} s. Read as 1 in 12: {a:.1f} s (se {ea:.1f}).")

# ---------- glass rod ----------
N=4_000_000
def longest(L): 
    u=rng.random(L.size); return L*np.maximum(u,1-u)
L=longest(np.full(N,90.0))
x=np.minimum(L,54); put([4,8],x.mean(),x.std()/math.sqrt(N))
x=np.where(L>54,90-L,L); put([16,27],x.mean(),x.std()/math.sqrt(N))
x=L.copy(); idx=np.where(x>54)[0]
while idx.size:
    x[idx]=longest(x[idx]); idx=idx[x[idx]>54]
put([21,25],x.mean(),x.std()/math.sqrt(N))

# ---------- rain barrel ----------
def barrel(rule,use=48.0,chains=4000,days=20000,burn=2000):
    b=np.zeros(chains); tot=np.zeros(chains)
    for t in range(days+burn):
        r=rng.exponential(60.0,chains); s=b+r; over=s>240
        if rule=='reject': lost=np.where(over,r,0); b=np.where(over,b,s)
        elif rule=='brim': lost=np.where(over,s-240,0); b=np.minimum(s,240)
        else: lost=np.where(over,s,0); b=np.where(over,0,s)
        b=np.maximum(b-use,0)
        if t>=burn: tot+=lost
    m=tot/days
    return m.mean(), m.std()/math.sqrt(chains)
for ids,rule in [([3,14],'reject'),([15,34],'brim'),([17,24],'drain')]:
    put(ids,*barrel(rule))

# ---------- dyer ----------
def dyer(rule,mark=50,chains=4000,days=20000,burn=1000):
    s=np.full(chains,200.0); due=np.full(chains,-1); owed=np.zeros(chains); tot=np.zeros(chains)
    for t in range(days+burn):
        arr=due==t
        s=s+200*arr
        pay=np.where(arr,np.minimum(owed,s),0); s-=pay; owed-=pay
        due=np.where(arr,-1,due)
        w=rng.random(chains)*100
        short=w>s
        if rule=='refuse': miss=np.where(short,w,0); s=np.where(short,s,s-w)
        else:
            miss=np.maximum(w-s,0); s=np.maximum(s-w,0)
            if rule=='owe': owed+=miss
        if t>=burn: tot+=miss
        due=np.where((s<mark)&(due<0),t+3,due)   # evening of day t, arrives morning t+3
    m=tot/days
    return m.mean(), m.std()/math.sqrt(chains)
for ids,rule in [([5,7],'refuse'),([23,29],'part'),([30,35],'owe')]:
    put(ids,*dyer(rule))

# ---------- rumour ----------
def rumour(q,rule,runs=4000):
    S=np.full(runs,4750,np.int64); T=np.full(runs,250,np.int64); out=np.zeros(runs)
    ids=np.arange(runs)
    while ids.size:
        m=ids.size
        u=rng.random(m)*4999
        fresh=u<S
        tell=(~fresh)&(u<S+T-1)
        other=(~fresh)&(~tell)
        newt=fresh&(rng.random(m)<q)
        S-=fresh; T+=newt
        if rule=='both': T-=2*tell+other
        elif rule=='one': T-=(tell|other)
        else: T-=other
        dead=T<=0
        if dead.any():
            out[ids[dead]]=S[dead]; keep=~dead
            S,T,ids=S[keep],T[keep],ids[keep]
    return out.mean(), out.std()/math.sqrt(runs)
for later,first,rule in [(2,28,'both'),(6,26,'one'),(20,31,'keep')]:
    n,e=rumour(0.8,rule); put([later],n,e)
    a,ea=rumour(0.4,rule)
    put([first],n,e,f"The text never states the later chance, only the first years' 40 in 100, yet asks about 'this later chance'. Read as 80 in 100 (as in the sibling texts): {n:.1f} people. Read as 40 in 100: {a:.1f} people (se {ea:.2f}).")

# ---------- quay ----------
def quay(p,rule,runs=1500,n=3000):
    r=random.Random(999); c=np.empty(runs)
    for k in range(runs):
        a=bytearray(n+2); order=list(range(1,n+1)); r.shuffle(order)
        for i in order:
            if r.random()<p and not a[i-1] and not a[i+1]: a[i]=1
        if rule=='walk':
            for i in range(1,n+1):
                if not a[i] and a[i-1]+a[i+1]==1: a[i]=1
        else:
            front=range(1,n+1)
            while True:
                new=[i for i in front if 1<=i<=n and not a[i] and a[i-1]+a[i+1]==1]
                if not new: break
                for i in new: a[i]=1
                if rule=='once': break
                front={j for i in new for j in (i-1,i+1)}
        c[k]=sum(a)
    return c.mean(), c.std()/math.sqrt(runs)
for later,first,rule in [(9,1,'walk'),(22,19,'rounds'),(33,32,'once')]:
    n,e=quay(0.35,rule); put([later],n,e)
    a,ea=quay(0.6,rule)
    put([first],n,e,f"The text never states the later chance, only the first years' 60 in 100, yet asks about 'this later chance'. Read as 35 in 100 (as in the sibling texts): {n:.1f} places. Read as 60 in 100: {a:.1f} places (se {ea:.2f}).")
print('done',len(res))

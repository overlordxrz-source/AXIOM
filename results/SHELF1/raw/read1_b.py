import numpy as np, json, time, sys
from numba import njit

@njit
def seed(s): np.random.seed(s)

@njit
def bet(start,frac,p,hi,lo,maxr,n):
    t=0.0
    for _ in range(n):
        x=start
        for r in range(maxr):
            st=x*frac
            if np.random.random()<p: x+=st
            else: x-=st
            if x>=hi or x<=lo: break
        t+=x
    return t/n

@njit
def cut(L,thr,which,n):
    t=0.0
    for _ in range(n):
        x=L
        while x>thr:
            a=np.random.random(); b=np.random.random()
            if a>b: a,b=b,a
            p=a; q=b-a; r=1-b
            mx=max(p,q,r); mn=min(p,q,r)
            x*= mx if which==0 else p+q+r-mx-mn
        t+=x
    return t/n

@njit
def tank(cap,mean,mode,draw,n):
    s=0.0; lost=0.0
    for i in range(-1000,n):
        s+=np.random.exponential(mean)
        if s>cap:
            if i>=0: lost+=s-cap
            s=cap
        if mode==0: s*=0.25
        else: s-=min(draw,s)
    return lost/n

@njit
def barges(L,w,tries,reps):
    nb=int(L/(2*w))+3
    tot=0
    g=np.empty(nb)
    for _ in range(reps):
        g[:]=-1e18
        for k in range(tries):
            x=np.random.random()*(L-w)
            b=int(x/(2*w))+1
            if abs(g[b-1]-x)<2*w or abs(g[b]-x)<2*w or abs(g[b+1]-x)<2*w: continue
            g[b]=x; tot+=1
    return tot*w/reps

@njit
def nets(L,w,tries,reps,mode):
    # mode 0: reject new; 1: destroy new and overlapped; 2: new stays, overlapped removed
    nb=int(L/w)+3
    g=np.empty(nb); tot=0
    for _ in range(reps):
        g[:]=-1e18
        for k in range(tries):
            x=np.random.random()*(L-w)
            b=int(x/w)+1
            hit=False
            for j in range(b-1,b+2):
                if abs(g[j]-x)<w:
                    hit=True
                    if mode!=0: g[j]=-1e18
            if mode==0 and not hit: g[b]=x
            elif mode==1 and not hit: g[b]=x
            elif mode==2: g[b]=x
        for j in range(nb):
            if g[j]>-1e17: tot+=1
    return tot*w/reps

@njit
def queue(mean,cap,balk,s_empty,s_busy,n):
    dep=np.zeros(100000)  # ring of departure times
    head=0; tail=0; t=0.0; last=0.0; tot=0.0; cnt=0
    M=100000
    for i in range(n):
        t+=np.random.exponential(mean)
        while head<tail and dep[head%M]<=t: head+=1
        k=tail-head
        if cap>0 and k>=cap: continue
        if k>0 and balk>0 and np.random.random()<balk: continue
        s = s_empty if k==0 else s_busy
        start = t if k==0 else last
        last=start+s
        dep[tail%M]=last; tail+=1
        tot+=last-t; cnt+=1
    return tot/cnt

@njit
def rumour(N,m0,pspread,reps):
    tot=0
    for _ in range(reps):
        # people 0..m0-1 spread initially
        know=np.zeros(N,np.bool_); sp=np.empty(N,np.int64); d=np.zeros(N,np.int64)
        for i in range(m0): know[i]=True; sp[i]=i
        ns=m0; nk=m0
        while ns>0:
            k=np.random.randint(ns); a=sp[k]
            b=np.random.randint(N)
            if not know[b]:
                know[b]=True; nk+=1
                if pspread>=1 or np.random.random()<pspread:
                    sp[ns]=b; ns+=1
            else:
                d[a]+=1
                if d[a]>=2:
                    ns-=1; sp[k]=sp[ns]
        tot+=N-nk
    return tot/reps

@njit
def maki(N,m0,reps):
    tot=0
    for _ in range(reps):
        state=np.zeros(N,np.int64); sp=np.empty(N,np.int64); pos=np.zeros(N,np.int64)
        for i in range(m0): state[i]=1; sp[i]=i; pos[i]=i
        ns=m0; nk=m0
        while ns>0:
            a=sp[np.random.randint(ns)]
            b=np.random.randint(N)
            stop=-1
            if state[b]==0:
                state[b]=1; nk+=1; sp[ns]=b; pos[b]=ns; ns+=1
            elif state[b]==1 and b!=a: stop=b
            else: stop=a
            if stop>=0:
                state[stop]=2; ns-=1
                last=sp[ns]; sp[pos[stop]]=last; pos[last]=pos[stop]
        tot+=N-nk
    return tot/reps

@njit
def fifo(q,life,demand_kind,dmax,freshest,n):
    s=np.zeros(3); waste=0.0  # s[0] newest
    for i in range(-1000,n):
        s[2]=s[1]; s[1]=s[0]; s[0]=q
        if demand_kind==0: d=np.random.random()*dmax
        else: d= dmax if np.random.random()<0.5 else 0.0
        for j in range(3):
            a = j if freshest else 2-j
            u=min(s[a],d); s[a]-=u; d-=u
        if i>=0: waste+=s[2]
        s[2]=0
    return waste/n

@njit
def inv(kind,D,p,reorder,Q,lead,empty_only,n):
    s=float(Q); due=-1; lost=0.0
    for i in range(-1000,n):
        t=i+1000
        if due==t: s+=Q; due=-1
        if kind==0: d=np.random.random()*D
        else: d= D if np.random.random()<p else 0.0
        if d>s:
            if i>=0: lost+=d-s
            s=0.0
        else: s-=d
        need = (s<=0.0) if empty_only else (s<reorder)
        if need and due<0: due=t+lead
    return lost/n

@njit
def trawler(prev,psq,goal,dur,reps):
    tot=0
    for _ in range(reps):
        h=1 if np.random.random()<0.5 else -1
        x=0; m=0
        while True:
            if np.random.random()<prev: h=-h
            x+=h; m+=1
            if psq>0 and np.random.random()<psq: x=0
            if abs(x)>=goal: break
        tot+=m
    return tot*dur/reps

@njit
def parties(N,target,maxsize,rule,reps):
    # rule 0: always merge; 1: merge if sum<=maxsize; 2: merge if at least one lone
    tot=0
    for _ in range(reps):
        sz=np.ones(N,np.int64); n=N; ones=N
        while n>target:
            i=np.random.randint(n); j=np.random.randint(n-1)
            if j>=i: j+=1
            a=sz[i]; b=sz[j]
            if rule==1 and a+b>maxsize: continue
            if rule==2 and a>1 and b>1: continue
            ones-=(a==1)+(b==1)
            sz[i]=a+b; n-=1; sz[j]=sz[n]
        tot+=ones
    return tot/reps

@njit
def ring(N,mode,reps):
    tot=0
    occ=np.zeros(N,np.bool_); new=np.zeros(N,np.bool_); order=np.arange(N)
    for _ in range(reps):
        occ[:]=False
        np.random.shuffle(order)
        for i in order:
            l=occ[i-1]; r=occ[(i+1)%N]
            if mode==0:   # sit only if both empty
                if not l and not r: occ[i]=True
            else:         # unless both filled
                if not (l and r): occ[i]=True
        for i in range(N):
            l=occ[i-1]; r=occ[(i+1)%N]; o=occ[i]
            if mode==0: new[i]= o or (l!=r)          # 86
            elif mode==1: new[i]= (l!=r)             # 118
            elif mode==2: new[i]= o and not (l!=r)   # 133
            else: new[i]= o and (l or r)             # 169
        tot+=new.sum()
    return tot/reps

@njit
def piano(n):
    t=0.0
    for _ in range(n):
        best=0.0
        for i in range(3): best=max(best,np.random.random()*12)
        for i in range(6):
            x=np.random.random()*12
            if x>best or i==5: break
            best=max(best,x)
        t+=x
    return t/n

R=10**7
J={
61:lambda:bet(22.0,.25,.6,44.0,5.5,20,4*10**6),
63:lambda:cut(32.0,16.0,0,R),
65:lambda:tank(104.0,52.0,0,0.0,4*R),
69:lambda:barges(12800.0,32.0,1200,4000),
72:lambda:queue(16.0,3,0.0,16.0,8.0,2*R),
79:lambda:rumour(4680,234,.25,600),
80:lambda:fifo(56.0,3,0,112.0,False,4*R),
83:lambda:parties(840,420,0,0,20000),
86:lambda:ring(2280,0,4000),
88:lambda:queue(27.0,0,0.5,27.0,27.0,4*R),
90:lambda:rumour(2640,132,1.0,1000),
92:lambda:inv(1,112.0,.25,56.0,112.0,3,False,4*R),
94:lambda:inv(0,188.0,0,188.0,376.0,3,False,4*R),
95:lambda:fifo(12.0,3,1,24.0,False,4*R),
96:lambda:inv(0,32.0,0,32.0,64.0,6,False,4*R),
99:lambda:trawler(.25,.1,6,22.0,2*10**6),
101:lambda:bet(46.0,.5,.4,92.0,11.5,20,R),
102:lambda:bet(84.0,.5,.6,336.0,21.0,20,R),
104:lambda:trawler(.25,0.0,6,21.0,4*10**6),
108:lambda:parties(3120,1560,3,1,2000),
110:lambda:tank(112.0,56.0,1,56.0,4*R),
114:lambda:queue(32.0,3,0.0,64.0,32.0,2*R),
115:lambda:nets(18400.0,46.0,1200,4000,1),
118:lambda:ring(4080,1,3000),
125:lambda:piano(R),
130:lambda:parties(4680,2340,0,2,2000),
133:lambda:ring(5880,2,2000),
145:lambda:inv(0,128.0,0,0.0,256.0,3,True,4*R),
153:lambda:fifo(26.0,3,0,52.0,True,4*R),
157:lambda:tank(64.0,16.0,1,16.0,4*R),
163:lambda:nets(18400.0,46.0,1200,4000,0),
166:lambda:cut(54.0,9.0,0,R),
169:lambda:ring(2760,3,4000),
177:lambda:nets(12800.0,32.0,1200,4000,2),
186:lambda:maki(3120,156,1000),
187:lambda:cut(64.0,64.0/6,1,R),
}
OPEN={
80:"Destruction counted for gel left after its third day of use (same for all batches).",
92:"Order on Monday evening arrives Thursday morning, as in the story's example.",
99:"Reversal chance taken to apply before the first move too.",
104:"Turn chance taken to apply before the first step too.",
125:"Forced sixth later bid taken whatever it is; 'beats' means strictly higher.",
}
if __name__=="__main__":
    seed(12345)
    out=[]
    for k,(i,f) in enumerate(J.items()):
        t=time.time(); v=float(f()); 
        out.append({"id":i,"value":round(v,5),"open":OPEN.get(i,"")})
        print(i,v,round(time.time()-t,1),flush=True)
        if (k+1)%12==0 or k+1==len(J): json.dump(out,open("read1_b.json","w"),indent=1)

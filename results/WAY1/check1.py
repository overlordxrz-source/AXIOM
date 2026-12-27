# Part 1: each WAY carried out as written. Part 2: each STORY simulated.
import json, math, random
from math import factorial as F, exp, log, atan
import numpy as np
OUT='/private/tmp/claude-501/s/723110316957/scratchpad/method1/check1.json'
rng=np.random.default_rng(12345)

def bis(f,a,b):
    fa=f(a)
    for _ in range(100):
        m=(a+b)/2
        if (f(m)>0)==(fa>0): a,fa=m,f(m)
        else: b=m
    return (a+b)/2
def quad(f,a,b,n=20000):
    h=(b-a)/n
    return h/3*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))

# ---------- WAYS ----------
def w155():
    t=sum((1/F(j))*(j/(j+2))/2 for j in range(1,7)); return 24*(t+(7/8)/5040)
def w31():
    t=sum(3/(j*(j-1))*36*j/(j+1) for j in range(4,9)); return t+3/8*18
def w159():
    d=quad(lambda x:x*12*x,0,1/3)+quad(lambda x:x*12*(1-2*x),1/3,.5); return 46*d
def w174():
    t=sum(quad(lambda y:y**(m+1)/(2*F(m-1)),0,1) for m in range(1,7)); return 38*(t+quad(lambda y:y*y**6/F(6),0,1))
def w9():
    a=1/3; b=-2*a; K=a*81-b*9; return K*48
def w62():
    w=bis(lambda w:atan(w)-.5*log(1+w*w)-log(1119/1679),-0.99,0); return 1+(1+w)*1119
def w47():
    X=bis(lambda X:2744-2*X-1680*log(1330/X),100,900); return X
def w179():
    w=bis(lambda w:atan(w)-.5*log(1+w*w)-log(.5),-0.99,0); return (1+w)*2220
def w114():
    e1=exp(-1);e2=exp(-2)
    A=np.array([[e2-1,e1,0],[1-3*e2,1-2*e1,(1-e1)-1],[1,1,1]])
    p=np.linalg.solve(A,[0,0,1]); T=32+64*p[0]; return 32*(p[1]+2*p[2])+3*(T-32)
def w130():
    w=bis(lambda w:atan(w)+.5*log(1+w*w)-log(4679/2339),0,1); return 1+2339*(1-w)
def w86():
    n=(1-exp(-2))/2*2280; return n+2*(2280-2*n)
def w30():
    t=sum(1/(2*F(m-1)*(m+2)) for m in range(1,6)); return 18*(t+1/1440)
def w169():
    return 2760*(2/3-quad(lambda b:(1-b*b)**2/4,0,1))
def w103():
    n=lambda y:1.2*(y**-2-y**3); g=lambda x:3/(4*x)-1/(4*x*x)-7*x/18
    I=quad(lambda x:n(x)*g(x),.5,1); print('  103 integral',I,'g1',g(1)); return 88*(g(1)+I)
def w14():
    a=lambda j:exp(-1)/F(j); b=lambda j:exp(-2)*2**j/F(j)
    p=[1.0]
    for j in range(0,5):
        # p(j)=p0 b(j)+sum_{i=1}^{j+1} p(i) a(j-i+1) solved for p(j+1)
        s=p[0]*b(j)+sum(p[i]*a(j-i+1) for i in range(1,j+1))
        p.append((p[j]-s)/a(0))
    t=sum(p); p=[x/t for x in p]; print('  14 p',[round(x,4) for x in p])
    return 7*(sum(j*p[j] for j in range(6))+12*p[0])
def w126():
    def arr(m,j): return exp(-m)*m**j/F(j)
    def row(start,m):  # start = present at service start
        r=[0,0,0]; room=3-start; left=start-1
        for j in range(room): r[left+j]+=arr(m,j)
        r[left+room]+=1-sum(arr(m,j) for j in range(room))
        return r
    P=np.array([row(1,1),row(1,.5),row(2,.5)])
    A=np.vstack([(P.T-np.eye(3))[:2],[1,1,1]]); p=np.linalg.solve(A,[0,0,1]); print('  126 P',P.round(3).tolist(),'p',p.round(4))
    def beyond(m,k): return sum((n-k)*arr(m,n) for n in range(k+1,60))
    c=[24+24*(beyond(1,1)+beyond(1,2)),12+24*(beyond(.5,1)+beyond(.5,2)),24+24*beyond(.5,1)]
    print('  126 c',c); return float(np.dot(p,c))
def w68():
    from itertools import permutations
    k=sum(1 for o in permutations(range(5)) if o[0]<o[1]>o[2]<o[3]>o[4]); return 3480*(2/3-k/120)
def w46(): return 46*(2/3)**3
def w90():
    return bis(lambda x:2640*log(2508/x)-(7788-3*x),1,1000)
def w25():
    alive={(0,0):1.0}; hi=[0,0];lo=[0,0]; mx=0
    for d in range(20):
        new={}
        for (w,l),p in alive.items():
            for k,q in (((w+1,l),.6),((w,l+1),.4)): new[k]=new.get(k,0)+p*q
        alive={}
        for (w,l),p in new.items():
            h=78*1.5**w*.5**l
            if h>=156: hi[0]+=p;hi[1]+=p*h
            elif h<=19.5: lo[0]+=p;lo[1]+=p*h
            else: alive[(w,l)]=p
        mx=max(mx,len(alive))
    rest=[sum(alive.values()),sum(p*78*1.5**w*.5**l for (w,l),p in alive.items())]
    print('  25 hi',hi,'lo',lo,'rest',rest,'maxalive',mx); return hi[1]+lo[1]+rest[1]
def w27():
    z3a=quad(lambda z:z**3*(exp(1)-exp(1-z)),0,1); z3b=quad(lambda z:z**3*(exp(1)-1-exp(1-z)),0,1)
    z4a=quad(lambda z:z**4*(exp(1)-exp(1-z)),0,1); z4b=quad(lambda z:z**4*(exp(1)-1-exp(1-z)),0,1)
    r=(z3a/6)/(1-z3b/6)
    print('  27 z3',z3a,z3b,'z4',z4a,z4a+z4b*r,'r',r)
    r2=0.305/12; M=exp(1)+1.718*r+0.359*r2; D=2+M; print('  27 M',M,'D',D)
    return 136*(0.5-2/D)
def w141(): return 24/(exp(1)+1)

# ---------- SIMULATIONS ----------
def mean_se(x): return float(x.mean()), float(x.std()/math.sqrt(len(x)))
def quotes(T,n,scale,rule):
    res=[]
    for _ in range(20):
        u=rng.random((500000,n)); done=np.zeros(len(u),bool); val=np.zeros(len(u))
        for k in range(3,n):
            ok = u[:,k]<u[:,k-1] if rule=='low' else u[:,k]>u[:,:k].max(1)
            if k==n-1: ok=np.ones(len(u),bool)
            take=ok&~done; val[take]=u[take,k]; done|=take
        res.append(val.mean())
    return scale*float(np.mean(res))
def s155(): return quotes(0,9,24,'low')
def s31(): return quotes(0,9,36,'high')
def s174(): return quotes(0,9,38,'low')
def s30(): return quotes(0,9,18,'low')
def cutsim(L,which):
    tot=[]
    for _ in range(10):
        x=np.full(1000000,1.0); act=np.arange(len(x))
        while len(act):
            c=np.sort(rng.random((len(act),2)),1)
            p=np.sort(np.stack([c[:,0],c[:,1]-c[:,0],1-c[:,1]],1),1)
            x[act]*=p[:,which]; act=act[x[act]>.5]
        tot.append(x.mean())
    return L*float(np.mean(tot))
def s159(): return cutsim(46,1)
def s103(): return cutsim(88,2)
def s9():
    n=400000; pos=np.zeros(n,int); d=rng.choice([-1,1],n); t=np.zeros(n); act=np.arange(n)
    while len(act):
        flip=rng.random(len(act))<.25; d[act[flip]]*=-1; pos[act]+=d[act]; t[act]+=1
        act=act[np.abs(pos[act])<9]
    return 48*float(t.mean())
def merge(N,target,runs):
    out=[]
    for _ in range(runs):
        size=[1]*N; g=N; s=N; r=random.random
        while g>target:
            i=int(r()*g); j=int(r()*(g-1))
            if j>=i: j+=1
            a=size[i]; b=size[j]
            if a>1 and b>1: continue
            s-=(a==1)+(b==1)
            size[i]=a+b; size[j]=size[g-1]; size.pop(); g-=1
        out.append(s)
    return float(np.mean(out))
def s62(): return merge(1680,1120,200)
def s179(): return merge(4440,2220,100)
def s130(): return merge(4680,2340,200)
def rumour(N,k,prob_heard,letdowns,runs):
    out=[]
    for _ in range(runs):
        r=random.random
        know=[True]*k+[r()<prob_heard for _ in range(N-k)]
        sp=[[i,0] for i in range(k)]; unk=know.count(False)
        while sp:
            i=int(r()*len(sp)); j=int(r()*N)
            if not know[j]:
                know[j]=True; unk-=1; sp.append([j,0])
            else:
                sp[i][1]+=1
                if sp[i][1]>=letdowns: sp[i]=sp[-1]; sp.pop()
        out.append(unk)
    return float(np.mean(out))
def s47(): return rumour(1680,84,1/6,1,1500)
def s90(): return rumour(2640,132,0,2,1500)
def queue(cap,mean,cold,warm,n):
    # FIFO single server, loss when `cap` present
    from collections import deque
    t=0.0; q=deque(); tot=0.0; cnt=0; last=0.0; e=random.expovariate
    for _ in range(n):
        t+=e(1/mean)
        while q and q[0]<=t: q.popleft()
        if len(q)>=cap: continue
        start=q[-1] if q else t
        fin=start+(warm if q else cold)
        q.append(fin); tot+=fin-t; cnt+=1
    return tot/cnt
def s114(): return queue(3,32,64,32,4000000)
def s14(): return queue(6,7,14,7,6000000)
def s126(): return queue(3,24,24,12,4000000)
def ring(N,runs,kind):
    out=[]
    for _ in range(runs):
        order=list(range(N)); random.shuffle(order); o=[0]*N
        for i in order:
            a=o[i-1]; b=o[(i+1)%N]
            if kind=='excl':
                if not a and not b: o[i]=1
            else:
                if not (a and b): o[i]=1
        if kind=='excl': new=[1 if o[i] or (o[i-1]+o[(i+1)%N]==1) else 0 for i in range(N)]
        else: new=[1 if o[i] and (o[i-1] or o[(i+1)%N]) else 0 for i in range(N)]
        out.append(sum(new))
    return float(np.mean(out))
def s86(): return ring(2280,800,'excl')
def s169(): return ring(2760,800,'lamp')
def s68(): return ring(3480,800,'lamp')
def s46():
    n=20000; st=np.zeros((n,3)); waste=0.0; D=2000
    for d in range(D):
        st[:,0]=46
        call=rng.random(n)<1/3
        st[call]=0   # demand 138 >= all that can be on hand
        assert True
        if d>=10: waste+=st[:,2].sum()
        st[:,2]=st[:,1]; st[:,1]=st[:,0]
    return waste/(n*(D-10))
def s25():
    out=[]
    for _ in range(10):
        n=1000000; h=np.full(n,78.0); act=np.ones(n,bool)
        for d in range(20):
            win=rng.random(n)<.6
            h=np.where(act,np.where(win,h*1.5,h*.5),h)
            act&=(h<156)&(h>19.5)
        out.append(h.mean())
    return float(np.mean(out))
def s27():
    n=20000; tank=np.full(n,2.0); due=np.full(n,-1); miss=0.0; D=6000; cnt=0
    for d in range(D):
        arr=due==d; tank[arr]+=2; due[arr]=-1
        w=rng.random(n); m=np.maximum(w-tank,0); tank=np.maximum(tank-w,0)
        if d>=100: miss+=m.sum(); cnt+=n
        o=(tank<1)&(due<0); due[o]=d+3
    return 136*miss/cnt
def s141():
    n=20000; x=np.zeros(n); lost=0.0; D=6000; cnt=0
    for d in range(D):
        y=x+rng.exponential(1,n); l=np.maximum(y-2,0); y=np.minimum(y,2)
        x=np.where(y>=1,y-1,y)
        if d>=100: lost+=l.sum(); cnt+=n
    return 24*lost/cnt

if __name__=='__main__':
    random.seed(7)
    ids=[155,31,159,174,9,62,47,179,114,130,86,30,169,103,14,126,68,46,90,25,27,141]
    res=[]
    for k,i in enumerate(ids):
        w=float(globals()['w%d'%i]()); s=float(globals()['s%d'%i]())
        res.append({"id":i,"way_gives":round(w,4),"simulated":round(s,4),"false_step":"","unclear":""})
        print(i,w,s,(w-s)/s*100,flush=True)
        if (k+1)%5==0 or k==len(ids)-1:
            json.dump(res,open(OUT,'w'),indent=1)

    # reading notes: slips in in-between or rounded numbers (none moves the answer by 0.5 percent)
    notes={130:"'So m = 1 + 2339×(1−0.599) = 938' : with the rounded w shown this is 938.9; 938.2 needs w=0.5993 (slip of rounding only)",
           90:"'Try values until they agree: about 156 employees' : the equation's root is 156.9, so about 157 (rounding slip only)",
           27:"'z^4 averages 0.305, so r^2 = 0.0254' : 0.305 is the r=0 value; with the r-correction used for z^3 it is 0.311 (r^2=0.026); effect on the answer negligible"}
    for d in res: d["false_step"]=notes.get(d["id"],"")
    json.dump(res,open(OUT,'w'),indent=1)

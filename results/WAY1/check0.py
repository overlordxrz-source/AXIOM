import json, math, random, bisect, itertools, sys
from math import e, exp, log, sin, cos, factorial
OUT='/private/tmp/claude-501/s/723110316957/scratchpad/method1/check0.json'
random.seed(12345)
R=random.random

def simpson(f,a,b,n):
    h=(b-a)/n
    return h/3*sum((1 if i in (0,n) else 4 if i%2 else 2)*f(a+i*h) for i in range(n+1))
def bisect_root(f,a,b):
    fa=f(a)
    for _ in range(100):
        m=(a+b)/2
        if (f(m)>0)==(fa>0): a,fa=m,f(m)
        else: b=m
    return a

# ---- staking games
def way_stake(start,p,hi,lo,n=20,show=False):
    alive={0:1.0}; tot=0; maxalive=0
    hiP=hiC=loP=loC=0
    for r in range(1,n+1):
        new={}
        for w in range(r+1):
            c=(1-p)*alive.get(w,0)+p*alive.get(w-1,0)
            if c: new[w]=c
        for w in list(new):
            v=start*3**w/2**r
            if v>=hi or v<=lo:
                tot+=new[w]*v
                if v>=hi: hiP+=new[w]; hiC+=new[w]*v
                else: loP+=new[w]; loC+=new[w]*v
                del new[w]
        alive=new; maxalive=max(maxalive,len(alive))
    lp=sum(alive.values()); lc=sum(c*start*3**w/2**n for w,c in alive.items())
    if show: print('  maxalive',maxalive,'hi',hiP,hiC,'lo',loP,loC,'left',lp,lc,'total',tot+lc)
    return tot+lc
def sim_stake(start,p,hi,lo,N=1000000):
    s=0
    for _ in range(N):
        v=start
        for r in range(20):
            v = v*1.5 if R()<p else v*0.5
            if v>=hi or v<=lo: break
        s+=v
    return s/N

def w60(): return way_stake(18,.4,36,4.5,show=True)
def s60(): return sim_stake(18,.4,36,4.5)

# ---- 149
def w149():
    T23=lambda v,q:q*exp(3-v)
    T12=lambda v,q:q*(exp(3-v)-(2-v)*exp(2-v))
    def T01(v,q):
        s=1-v; return q*exp(s)*(e*e-e-e*s+s*s/2)
    q=bisect_root(lambda q:(1-T01(0,q))-simpson(lambda y:exp(y-1)*(1-T01(y,q)),0,1,200),0,0.5)
    qf=exp(-1)/(e**3-3*e**2+2*e-1/6)
    print('  q from steps',q,'formula',qf,18*q)
    return 18*q
def s149(N=3000000):
    x=0;lost=0;ex=random.expovariate
    for _ in range(N):
        x+=ex(1/18)
        if x>72: lost+=x-72; x=72
        x=max(x-18,0)
    return lost/N

def w101(): return way_stake(46,.4,92,11.5,show=True)
def s101(): return sim_stake(46,.4,92,11.5)

# ---- 133
def w133():
    both=allocc=0
    perms=list(itertools.permutations(range(5)))
    for order in perms:  # order[i] = time seat i (a..e) is called
        a,b,c,d,ee=order
        eb=b>a and b>c; ed=d>c and d>ee; ec=c>b and c>d
        if eb and ed: both+=1
        if not(eb or ec or ed): allocc+=1
    n=len(perms)
    print('  both',both,n,'all',allocc/n)
    return 5880*(both/n+allocc/n)
def s133(N=300):
    n=5880;tot=0
    for _ in range(N):
        order=list(range(n));random.shuffle(order)
        occ=bytearray(n)
        for i in order:
            if not(occ[i-1] and occ[(i+1)%n]): occ[i]=1
        tot+=sum(1 for i in range(n) if occ[i] and (occ[i-1]+occ[(i+1)%n])!=1)
    return tot/N

# ---- random sequential adsorption
def rsa(length,size,gap,n,reps):
    tot=0
    for _ in range(reps):
        L=[]
        for _ in range(n):
            x=R()*(length-size); i=bisect.bisect_left(L,x)
            if i>0 and x-L[i-1]<size+gap: continue
            if i<len(L) and L[i]-x<size+gap: continue
            L.insert(i,x)
        tot+=len(L)*size
    return tot/reps
def I(t): return simpson(lambda u:(1-exp(-u))/u if u else 1.0,0,t,max(6,2*int(t*8)+2)) if t else 0
def w24():
    F=lambda t:exp(-2*I(t))
    tend=1200*72/14364
    share=simpson(F,0,2,8)+simpson(F,2,6,8)+simpson(F,6,tend,2)
    print('  t',tend,'F1,3,6',F(1),F(3),F(6),'share',share,'nets',share*200.5)
    return share*200.5*36
def s24(): return rsa(14400,36,36,1200,3000)

# ---- robot-like walks
def way_quad(pkeep,N,unit):
    # match coefficients of T = A - k x^2 + m h x
    pt=1-pkeep
    a=2*(pt-pkeep); b=pkeep-pt   # hx coefficient of RHS = a*k + b*m
    # m = a k + b m ; k = 1 + m
    k=1/(1-a/(1-b)); m=k-1
    A=k*N*N-m*N
    print('  k',k,'m',m,'A',A)
    return A*unit
def sim_walk(pturn,N,unit,n=400000):
    tot=0
    for _ in range(n):
        x=0;h=1 if R()<.5 else -1;s=0
        while -N<x<N:
            if R()<pturn: h=-h
            x+=h;s+=1
        tot+=s
    return tot*unit/n
def w161(): return way_quad(.75,9,24)
def s161(): return sim_walk(.25,9,24)

# ---- gossip
def w51():
    x=bisect_root(lambda x:2040*log(1615/x)-(3332-2*x),1,1000); print('  x',x); return x
def s51(N=6000):
    n=2040;tot=0
    for _ in range(N):
        unheard=0
        for i in range(n-102):
            if R()>=1/6: unheard+=1
        k=102
        while k:
            if R()*n<unheard: unheard-=1;k+=1
            else: k-=1
        tot+=unheard
    return tot/N

# ---- 98
def w98():
    m=lambda r:(11/18+7/75)*r-(7/75)/r**4-(7/15)*r*log(r)
    print('  m2',m(2),'terms',(11/18+7/75)*2,(7/75)/16,(7/15)*2*log(2)); return 13*m(2)
def s98(N=1000000):
    t=0
    for _ in range(N):
        L=26.0
        while True:
            a,b=R(),R()
            if a>b:a,b=b,a
            L*=max(a,b-a,1-b)
            if L<=13: break
        t+=L
    return t/N

# ---- 67
def w67():
    q=1/(e+1); return 56*q
def s67(N=4000000):
    x=0;lost=0;ex=random.expovariate
    for _ in range(N):
        x+=ex(1/56)
        if x>112: lost+=x-112;x=112
        if x>=56:x-=56
    return lost/N

def w127(): return way_stake(88,.6,352,22,show=True)
def s127(): return sim_stake(88,.6,352,22)

# ---- order-when-empty stores
def sim_store(cap,dmax,order,thresh,lead,N=4000000):
    s=cap;due=None;miss=0
    for day in range(N):
        if due==day: s+=order;due=None
        d=R()*dmax
        if d>s: miss+=d-s;s=0
        else: s-=d
        if due is None and (s<thresh if thresh>0 else s<=0): due=day+lead
    return miss/N
def w140():
    u2=exp(2)*(1-(2-1)/e); print('  u2',u2); return 48-192/(u2+2)
def s140(): return sim_store(192,96,192,0,3)

# ---- 153
def w153():
    def waste(x,y): 
        m=min(y,1-x); return y/2+(x*y+(y*m-m*m/2))/2
    n=600
    c1=sum(waste((i+.5)/n,(j+.5)/n) for i in range(n) for j in range(n))/n/n
    first=.5*0+.5*c1
    second=simpson(lambda y:waste(0,y)*(1-y)/2,0,1,100)
    print('  c1',c1,'first',first,'second',second,(first+second)/2)
    return 26*(first+second)/2
def s153(N=4000000):
    x=y=0;w=0  # x yesterday's, y day-before's
    for _ in range(N):
        d=R()*52
        u=min(d,26);f=26-u;d-=u
        u=min(d,x);x-=u;d-=u
        u=min(d,y);y-=u
        w+=y
        y=x;x=f
    return w/N

# ---- 163 / 39
def S_series(t): return sum((-1)**(k+1)*t**k/(k*factorial(k)) for k in range(1,40))
def w163():
    t=1200/399
    F=lambda s:exp(-2*(simpson(lambda u:(1-exp(-u))/u if u else 1.0,0,s,6) if s else 0))
    share=simpson(F,0,t,12); print('  t',t,'share',share,share*18400); return share*18400
def s163(): return rsa(18400,46,0,1200,3000)

# ---- 145
def w145():
    E=e*e-e; need=E/2; miss=need-2+1; print('  E',E,need,miss,miss/(E+2)); return 128*miss/(E+2)
def s145(): return sim_store(256,128,256,0,3)

def w152(): return way_quad(.25,6,6)
def s152(): return sim_walk(.75,6,6)

# ---- 106
def w106():
    x=bisect_root(lambda x:2760*log(2622/x)-(1.5*(2622-x)+276),1,1800); print('  x',x); return x
def s106(N=5000):
    n=2760;tot=0
    for _ in range(N):
        unheard=n-138;k=[0]*138  # letdown counts of current spreaders
        while k:
            i=int(R()*len(k))
            if R()*n<unheard:
                unheard-=1
                if R()<.25: k.append(0)
            else:
                k[i]+=1
                if k[i]==2: k[i]=k[-1];k.pop()
        tot+=unheard
    return tot/N

def w39():
    t=1200*38/15162
    share=simpson(lambda s:exp(-2*S_series(s)),0,t,12); print('  t',t,'share',share,share*15200); return share*15200
def s39(): return rsa(15200,38,0,1200,3000)

# ---- 80
def w80():
    B=cos(.5)/4/(1-sin(.5)); g=lambda y:cos(y/2)/4+B*sin(y/2)
    p=.5-simpson(g,0,1,100); d=p/4+.25*simpson(lambda z:g(z)*(1-z)**2,0,1,100)
    print('  B',B,'p',p,'d',d); return 56*d
def s80(N=4000000):
    a=b=0;w=0  # a oldest
    for _ in range(N):
        d=R()*112;c=56
        u=min(d,a);a-=u;d-=u
        u=min(d,b);b-=u;d-=u
        u=min(d,c);c-=u
        w+=a
        a,b=b,c
    return w/N

# ---- 41
def w41():
    days=sum(1/factorial(n) for n in range(30)); left=2-days/2; short=2.5-left
    print('  left',left,'short',short,short/(5+days)); return 68*short/(5+days)
def s41(): return sim_store(136,68,136,68,6)

# ---- 166
def dens(x): return 18*x-6 if x<.5 else 6*(1-x)
def w166():
    s=simpson(lambda x:-log(x)*dens(x),1/3,.5,200)+simpson(lambda x:-log(x)*dens(x),.5,1,200)
    r=9*(1-11/18)/s; print('  s',s,r); return r
def s166(N=2000000):
    t=0
    for _ in range(N):
        L=54.0
        while True:
            a,b=R(),R()
            if a>b:a,b=b,a
            L*=max(a,b-a,1-b)
            if L<=9: break
        t+=L
    return t/N

# ---- 21
def w21():
    def pm(m,j): return exp(-m)*m**j/factorial(j)
    P=[]
    for n in range(6):
        m=2 if n==0 else 1
        row=[0]*6
        free=5 if n==0 else 6-n
        base=0 if n==0 else n-1
        for j in range(free):
            row[min(base+j,5)]+=pm(m,j)
        row[min(base+free,5)]+=1-sum(pm(m,j) for j in range(free))
        P.append(row)
    pi=[1/6]*6
    for _ in range(3000): pi=[sum(pi[i]*P[i][j] for i in range(6)) for j in range(6)]
    c=[]
    for n in range(6):
        m=2 if n==0 else 1
        D=56 if n==0 else 28
        present=1 if n==0 else n
        free=6-present
        c.append(present*D+28*sum(sum((j-k)*pm(m,j) for j in range(k+1,60)) for k in range(1,free+1)))
    tot=sum(a*b for a,b in zip(pi,c)); print('  pi',[round(v,4) for v in pi],'c',[round(v,2) for v in c],tot); return tot
def s21(N=2000000):
    from collections import deque
    ex=random.expovariate
    t=0;q=deque();end=None;tot=0;cnt=0;na=ex(1/28)
    while cnt<N:
        if end is None or na<end:
            t=na;na=t+ex(1/28)
            if len(q)<6:
                dur=56 if not q else 28
                q.append((t,dur))
                if end is None: end=t+dur
        else:
            t=end;a,_=q.popleft();tot+=t-a;cnt+=1
            end=t+q[0][1] if q else None
    return tot/cnt

# ---- 13
def w13():
    a=1/64;b=a*cos(.5)/(1-sin(.5));q=.5-32*(a*sin(.5)+b*(1-cos(.5)))
    w=4*q+512*(2*a*(.5-sin(.5))+b*(.25-2+2*cos(.5))); print('  b',b,'q',q,w); return w
def s13(N=4000000):
    a=b=0;w=0
    for _ in range(N):
        d=R()*32;c=16
        u=min(d,a);a-=u;d-=u
        u=min(d,b);b-=u;d-=u
        u=min(d,c);c-=u
        w+=a
        a,b=b,c
    return w/N

def w48(): return way_quad(.25,6,35)
def s48(): return sim_walk(.75,6,35)

ORDER=[60,149,101,133,24,161,51,98,67,127,140,153,163,145,152,106,39,80,41,166,21,13,48]
NOTES={}  # id -> (false_step, unclear), filled after reading the output
try: NOTES={int(k):v for k,v in json.load(open(OUT.replace('check0.json','check0_notes.json'))).items()}
except FileNotFoundError: pass

if __name__=='__main__':
    res=[]
    def save():
        json.dump(res,open(OUT,'w'),indent=1)
    for n,i in enumerate(ORDER,1):
        print(i,flush=True)
        w=globals()['w%d'%i](); s=globals()['s%d'%i]()
        fs,un=NOTES.get(i,('',''))
        res.append({"id":i,"way_gives":round(w,4),"simulated":round(s,4),"false_step":fs,"unclear":un})
        print('  RESULT way',w,'sim',s,'rel',(w-s)/s,flush=True)
        if n%5==0: save()
    save()

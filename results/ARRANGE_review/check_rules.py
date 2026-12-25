"""Own test of the 18 (arm 0) or 17 (arm 2) found rules.  No code of arrange.cpp used.  python3 check_rules.py ARMFILE"""
import re,sys,random,itertools
NO=None
def add(a,b): return NO if a is NO or b is NO else a+b
def mul(a,b): return NO if a is NO or b is NO else a*b
def mx(a,b): return b if a is NO else a if b is NO else max(a,b)
def mn(a,b): return b if a is NO else a if b is NO else min(a,b)
W={'add':add,'mul':mul,'max':mx,'min':mn,'els':lambda a,b:b if a is NO else a,'eq':lambda a,b:int(a==b)}
def parse(s):
    m=re.match(r'[\w\-]+',s); w=m.group(0); r=s[m.end():]
    if r[:1]=='(':
        a,r=parse(r[1:]); assert r[0]==','; b,r=parse(r[1:]); assert r[0]==')'; return (w,a,b),r[1:]
    return w,r
def ev(t,env,M):
    if isinstance(t,str):
        if t in env: return env[t]
        return NO if t=='none' else (int(t)%M if M else int(t))
    x=W[t[0]](ev(t[1],env,M),ev(t[2],env,M))
    return x%M if M and t[0] in('add','mul') and x is not NO else x
def num(s): return NO if s=='none' else int(s)
loops={}
for l in open('all26.txt'):
    if l[0]=='#' or '|' not in l: continue
    n,M,it,up=[z.strip() for z in l.split('|')]
    vs=[]
    for u in up.split(';'):
        m=re.match(r'\s*(\w+)=([\w\-]+):(.*)',u); vs.append((m[1],num(m[2]),parse(m[3].replace(' ',''))[0]))
    loops[n]=(int(M),[tuple(map(int,i.split(','))) for i in it.split(';')],vs)
found={}
for l in open(sys.argv[1]):
    p=[z.strip() for z in l.split('|')]
    if p[1]!='FOUND': continue
    cs=[(num(a),parse(b)[0]) for a,b in re.findall(r'\[c\d=([\w\-]+); (.*?)\]',p[7])]
    rs=dict((a,parse(b)[0]) for a,b in re.findall(r'(\w+)=(\S+)',p[8].replace('rule ','')))
    found[p[0]]=(cs,rs)
def run(n,xs):              # left to right, all values and the companions
    M,_,vs=loops[n]; cs=found[n][0]; v={a:i for a,i,_ in vs}; c=[i for i,_ in cs]
    for x in xs:
        env=dict(v); env['x']=x[0]
        if len(x)>1: env['y']=x[1]
        nc=[]
        for (i,e),o in zip(cs,c): env['v']=o; env['c']=v.get('c',0) if 'c' in v else 0; nc.append(ev(e,env,M))
        env.pop('v',None); env.update(v)
        v={a:ev(e,env,M) for a,_,e in vs}; c=nc
    return {**v,**{'c%d'%(k+1):z for k,z in enumerate(c)}}
def join(n,a,b):
    env={k+'_L':z for k,z in a.items()}; env.update({k+'_R':z for k,z in b.items()})
    return {k:ev(t,env,loops[n][0]) for k,t in found[n][1].items()}
# --- plain definitions written from the names, not from the loop text
def pre(x): return list(itertools.accumulate(x,initial=0))
D={'sum':lambda x:{'s':sum(x)},'min':lambda x:{'m':min(x)},'max':lambda x:{'m':max(x)},'length':lambda x:{'n':len(x)},'average':lambda x:{'s':sum(x),'n':len(x)},
'2nd-min':lambda x:{'s':sorted(x)[1] if len(x)>1 else NO},'mps':lambda x:{'p':max(pre(x))},'mts':lambda x:{'t':max(sum(x[i:]) for i in range(len(x)+1))},
'poly':lambda x:{'p':sum(a*3**i for i,a in enumerate(x))%10007},'is-sorted':lambda x:{'o':int(sorted(x)==x)},'atoi':lambda x:{'v':sum(a*10**i for i,a in enumerate(reversed(x)))%10007},
'dropwhile':lambda x:{'p':next((i for i,a in enumerate(x) if a!=0),len(x))},'balanced':lambda x:{'c':sum(x),'o':int(min(pre(x))>=0)},
'0*1*':lambda x:{'o':int('10' not in ''.join(map(str,x)))},'count-1s':lambda x:{'c':len(re.findall('1+',''.join(map(str,x))))},'line-sight':lambda x:{'v':int(x[-1]==max(x))},
'0after1':lambda x:{'r':int(bool(re.search('1.*0',''.join(map(str,x)))))}}
WIDE={'poly':range(10),'atoi':range(10),'balanced':(1,-1),'0*1*':(0,1),'count-1s':(0,1),'0after1':(0,1)}
def wide(n):
    if n=='hamming': return [(a,b) for a in range(4) for b in range(4)]
    return [(i,) for i in WIDE.get(n,range(-50,51))]
def cuts(xs,R,mode):
    n=len(xs)
    if mode=='uneven': k=R.choice([1,n-1]) if n>1 else 1; P=[xs[:k],xs[k:]]
    else:
        q=sorted(R.randrange(0 if mode=='empty' else 1,n+(mode=='empty')) for _ in range(min(R.randint(1,9),n-1 if n>1 else 1))) if n>1 else ([0,1] if mode=='empty' else [])
        q=[0]+q+[n]; P=[xs[a:b] for a,b in zip(q,q[1:])]
    return P if mode=='empty' else [p for p in P if p]
def fold(n,P,R):
    c=[run(n,p) for p in P]
    while len(c)>1: i=R.randrange(len(c)-1); c[i:i+2]=[join(n,c[i],c[i+1])]
    return c[0]
if __name__=='__main__':
    R=random.Random(20261225); print('%-11s %-22s %-22s %-22s %-20s %s'%('loop','listed items, uneven','listed, many cuts','wide items, both','small wide, all pairs','empty pieces allowed (listed items)')); first={}
    for n in found:
        M,it,vs=loops[n]; own=[a for a,_,_ in vs]; out=[]; ex={}
        def trial(pool,mode,N,key):
            bad=0
            for _ in range(N):
                xs=[R.choice(pool) for _ in range(R.choice([1,2,3,5,7,13,33,100,257]))]
                if R.random()<.3: xs=sorted(xs)
                if R.random()<.2 and n not in('hamming',): xs=[R.choice(pool)]*len(xs)
                t=run(n,xs)
                if n in D:
                    d=D[n]([x[0] for x in xs]); assert all(t[k]==z for k,z in d.items()),(n,xs,t,d)
                P=cuts(xs,R,mode); g=fold(n,P,R)
                if any(g[k]!=t[k] for k in own):
                    bad+=1
                    if key not in ex or sum(map(len,P))<sum(map(len,ex[key][0])): ex[key]=(P,[k+': '+str(g[k])+' not '+str(t[k]) for k in own if g[k]!=t[k]])
            return f'{N-bad} of {N}'
        out.append(trial(it,'uneven',600,'listed')); out.append(trial(it,'many',600,'listed')); out.append(trial(wide(n),R.choice(['uneven','many']),1200,'wide'))
        sm=[x for x in wide(n) if all(-2<=q<=2 for q in x)]; L=[list(p) for k in range(1,4 if len(sm)<6 else 3) for p in itertools.product(sm,repeat=k)]
        S=[run(n,p) for p in L]; bad=tot=0
        for a,p in zip(S,L):
            for b,q in zip(S,L):
                tot+=1; g=join(n,a,b); t=run(n,p+q)
                if any(g[k]!=t[k] for k in own):
                    bad+=1
                    if 'pairs' not in ex or len(p+q)<sum(map(len,ex['pairs'][0])): ex['pairs']=([p,q],[k+': '+str(g[k])+' not '+str(t[k]) for k in own if g[k]!=t[k]])
        out.append(f'{tot-bad} of {tot}'); out.append(trial(it,'empty',600,'empty'))
        print('%-11s %-22s %-22s %-22s %-20s %s'%(n,*out))
        for k,(P,w) in ex.items(): print('      fails',k,':',' | '.join(str([x[0] if len(x)<2 else x for x in p]) for p in P)[:150],'->',w)

import sys; sys.argv=['x','../ARRANGE/arm0.txt']
from check_rules import *
import random
R=random.Random(3)
print('1. solutions by hand for two missed loops, inside the supplied words (2 companions, rules of at most 3 words); all pairs of non-empty pieces up to 6 items, then uneven long cuts')
H={'mss':([(0,'add(v,x)'),(0,'max(add(c1,x),v)')],{'t':'max(add(t_L,c1_R),t_R)','b':'max(max(b_L,b_R),add(t_L,c2_R))','c1':'add(c1_L,c1_R)','c2':'max(add(c1_L,c2_R),c2_L)'}),
'max-block-1':([(1,'mul(v,x)'),(0,'add(mul(c1,x),v)')],{'c':'add(mul(c_L,c1_R),c_R)','b':'max(max(b_L,b_R),add(c_L,c2_R))','c1':'mul(c1_L,c1_R)','c2':'add(mul(c1_L,c2_R),c2_L)'})}
def run2(n,xs):
    M,_,vs=loops[n]; cs=[(i,parse(e)[0]) for i,e in H[n][0]]; v={a:i for a,i,_ in vs}; c=[i for i,_ in cs]
    for x in xs:
        env=dict(v); env['x']=x; nv={a:ev(e,env,M) for a,_,e in vs}
        nc=[ev(cs[0][1],{**env,'v':c[0]},M),ev(cs[1][1],{**env,'v':c[1],'c1':c[0]},M)]; v,c=nv,nc
    return {**v,'c1':c[0],'c2':c[1]}
for n in H:
    rs={k:parse(t)[0] for k,t in H[n][1].items()}; it=[i[0] for i in loops[n][1]]
    def jn(a,b): env={k+'_L':z for k,z in a.items()}; env.update({k+'_R':z for k,z in b.items()}); return {k:ev(t,env,0) for k,t in rs.items()}
    L=[p for k in range(1,(4 if len(it)>2 else 6)+1) for p in itertools.product(it,repeat=k)]; S=[run2(n,p) for p in L]
    bad=sum(jn(a,b)!=run2(n,p+q) for a,p in zip(S,L) for b,q in zip(S,L)); lb=0
    for _ in range(300):
        x=[R.choice(it+[it[-1]]*3) for _ in range(300)]; k=R.randrange(1,300); lb+=jn(run2(n,x[:k]),run2(n,x[k:]))!=run2(n,x)
    print('  ',n,'wrong',bad,'of',len(L)**2,'| long',lb,'of 300')
print('2. plain table rival: effects numbered, one table "effect after effect"; 20 lists of 4096 items joined in pairs')
for n in ('min','max','2nd-min','is-sorted','0*1*','line-sight','0after1'):
    M,items,vs=loops[n]; nm=[a for a,_,_ in vs]
    def st(s,x): env=dict(zip(nm,s)); env['x']=x[0]; return tuple(ev(e,env,M) for _,_,e in vs)
    Q=[tuple(i for _,i,_ in vs)]
    for s in Q:
        for x in items:
            if st(s,x) not in Q: Q.append(st(s,x))
    ix={s:i for i,s in enumerate(Q)}; G=[tuple(ix[st(s,x)] for s in Q) for x in items]; F=list(dict.fromkeys(G))
    for f in F:
        for g in G:
            h=tuple(g[i] for i in f)
            if h not in F: F.append(h)
    fi={f:i for i,f in enumerate(F)}; T=[[fi[tuple(b[i] for i in a)] for b in F] for a in F]; ok=0
    for _ in range(20):
        w=[R.randrange(len(items)) for _ in range(4096)]; c=[fi[G[i]] for i in w]
        while len(c)>1: c=[T[c[i]][c[i+1]] if i+1<len(c) else c[i] for i in range(0,len(c),2)]
        s=run(n,[items[i] for i in w]); ok+=Q[F[c[0]][0]]==tuple(s[k] for k in nm)
    print('   %-10s effects %d, table %d entries, right %d of 20, one look-up per join against %d words'%(n,len(F),len(F)**2,ok,sum((lambda W:W(W,t))(lambda W,t:0 if isinstance(t,str) else 1+W(W,t[1])+W(W,t[2])) for t in found[n][1].values())))
print('3. is the answer alone of both pieces enough? (all lists up to 6 items)')
AN={'sum':'s','min':'m','max':'m','length':'n','average':None,'hamming':'d','2nd-min':'s','mps':'p','mts':'t','poly':'p','is-sorted':'o','atoi':'v','dropwhile':'p','balanced':None,'0*1*':'o','count-1s':'c','line-sight':'v','0after1':'r'}
need=[]
for n,a in AN.items():
    it=loops[n][1]; g=(lambda s:(s['s']/s['n'])) if n=='average' else (lambda s:int(s['c']==0 and s['o']==1)) if n=='balanced' else (lambda s,a=a:s[a])
    L=[list(p) for k in range(1,4) for p in itertools.product(it,repeat=k)]; A=[g(run(n,p)) for p in L]; seen={}; c=0
    for a1,p in zip(A,L):
        for b1,q in zip(A,L):
            z=g(run(n,p+q)); 
            if seen.setdefault((a1,b1),z)!=z: c=1
    if c: need.append(n)
print('   answer alone is not enough for',len(need),'of 18:',need)

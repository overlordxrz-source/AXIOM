"""Own simulation of one life. sim.py LANG BOOK HOW FIRST N OUT | sim.py check"""
import sys, numpy as np
SGN={'full':3,'wide':3,'equal':1}; MENU=[np.inf,30.,10.,3.,1.]; MU=[1.,.6,.3,.1]
G4=['k','end','leaf','op','i']; SZ=dict(k=3,end=2,leaf=4,op=5,i=4,n=3,d=5)
E=np.arange(88)                                        # numbers 0-3 leaf, 4-83 op, 84-87 cut; table index 88 = drop
isL=E<4; isO=(E>=4)&(E<84); isC=E>=84; op=np.where(isO,(E-4)//16,0); l1=np.where(isO,(E-4)//4%4,0); l2=np.where(isO,(E-4)%4,0)
def acttab(P):                                         # chance of each action under word chances P
    t=np.empty(89); t[:4]=P['k'][0]*P['end'][0]*P['leaf']; e=E[4:84]; t[4:84]=P['k'][0]*P['end'][1]*P['op'][op[e]]*P['leaf'][l1[e]]*P['leaf'][l2[e]]; t[84:88]=P['k'][1]*P['i']; t[88]=P['k'][2]; return t
def flat(ns,book):
    P={g:np.full(SZ[g],1/SZ[g]) for g in SZ}; P['o']=np.full(ns,1/ns); P['od']=np.full(ns*5,1/ns/5); return P
def kern(mu,fine):                                     # K[s,e]: stored action s redrawn gives e; row 89 = a place the stored rule does not have
    f=flat(1,'words'); base=acttab(f); K=np.zeros((90,89)); sl=lambda same,u:(1-mu)*same+mu*u; kd=np.array([0]*84+[1]*4+[2]); K[89]=base
    for s in range(89):
        for e in range(89):
            kp=sl(kd[s]==kd[e],1/3)
            if kd[s]!=kd[e]: K[s,e]=kp*base[e]*3
            elif kd[e]==2: K[s,e]=kp
            elif kd[e]==1: K[s,e]=kp*sl(s==e,1/4)
            elif not fine: K[s,e]=kp*sl(s==e,base[e]*3)
            else:
                a,b=s>=4,e>=4; r=sl(a==b,1/2)
                if a!=b: r*=1/80 if b else 1/4
                elif b: r*=sl(op[s]==op[e],1/5)*sl(l1[s]==l1[e],1/4)*sl(l2[s]==l2[e],1/4)
                else: r*=sl(s==e,1/4)
                K[s,e]=kp*r
    return K
KK={(m,f):kern(m,f) for m in MU for f in (0,1)}
class World:
    def __init__(w,lang):
        w.ns=SGN[lang]; R=np.load(f'/Users/overlord/Projects/AXIOM/scratch/maps/kinds_{lang}.npz')['rows']; w.K=[]
        for k in range(10):
            x=R[R[:,0]==k]; o,c,m,p=x[:,1],x[:,2],x[:,3]-1,x[:,4]; a=np.where(p>=1,x[:,5],88); b=np.where(p>=2,x[:,6],88); w.K.append((o,c,m,p,a,b,set(zip(o.tolist(),c.tolist(),p.tolist(),a.tolist(),b.tolist()))))
def cond(P,o,c,book): return P['od'][5*o+c] if book=='pair' else P['o'][o]*P['d'][c]
def chance(P,k,book):
    o,c,m,p,a,b,_=k; t=acttab(P); return cond(P,o,c,book)*P['n'][m]*np.where(p>=1,t[a],1.)*np.where(p>=2,t[b],1.)*t[88]
def echance(st,k,mu,fine,ns,book):
    o,c,m,p,a,b,_=k; so,sc,sm,sa=st; K=KK[mu,fine]; sl=lambda same,u:(1-mu)*same+mu*u; s=[sa[j] if j<len(sa) else 89 for j in range(3)]
    q=sl((o==so)&(c==sc),1/ns/5) if book=='pair' else sl(o==so,1/ns)*sl(c==sc,1/5)
    acts=[np.where(p>=1,a,88),np.where(p>=2,b,88),np.full(len(p),88)]; q=q*sl(m==sm,1/3)
    for j in range(3): q=q*np.where(p>=j,K[s[j]][acts[j]],1.)
    return q
def count(ns,o,c,m,acts):
    C={g:np.zeros(SZ[g]) for g in SZ}; C['o']=np.zeros(ns); C['od']=np.zeros(ns*5); C['o'][o]=C['d'][c]=C['od'][5*o+c]=C['n'][m]=1
    for e in acts:
        if e==88: C['k'][2]+=1
        elif e>=84: C['k'][1]+=1; C['i'][e-84]+=1
        elif e<4: C['k'][0]+=1; C['end'][0]+=1; C['leaf'][e]+=1
        else: C['k'][0]+=1; C['end'][1]+=1; C['op'][op[e]]+=1; C['leaf'][l1[e]]+=1; C['leaf'][l2[e]]+=1
    return C
def mixp(F,tot,S,groups):
    P=dict(F)
    for g in groups:
        s=S[g] if isinstance(S,dict) else S
        if np.isfinite(s): P[g]=(F[g]*s+tot[g])/(s+tot[g].sum())
    return P
def tots(fs): return {g:sum(f[g] for f in fs) for g in fs[0]}
def scores(fs,F,groups):
    T=tots(fs); sc={g:np.zeros(5) for g in groups}
    for x in fs:
        r={g:T[g]-x[g] for g in T}
        for i,s in enumerate(MENU):
            P=mixp(F,r,s,groups)
            for g in groups: sc[g][i]+=x[g]@np.log(P[g])
    return sc
ARMS=['fresh','everything','whole','parts','hedge','edit','editw','wholemix','partsmix','editmix','editwmix','hedgewhole','editwfloor','R+whole','R+parts','R+edit','R+editw','R+wholemix','R+editwmix']
def pickmu(store,fine,ns,book):
    v=[]
    for z in MU:
        t=0.
        for j,s in enumerate(store):
            a=[e for e in s[3] if e!=88]; row=(np.array([s[0]]),np.array([s[1]]),np.array([s[2]]),np.array([len(a)]),np.array([(a+[88,88])[0]]),np.array([(a+[88,88])[1]]),None)
            t+=np.log(np.mean([echance(u,row,z,fine,ns,book)[0] for i,u in enumerate(store) if i!=j]))
        v.append(t)
    return MU[int(np.argmax(v))]
def life(w,book,how,seed):
    r0=np.random.default_rng([seed,77]); ns=w.ns; F=flat(ns,book); groups=(['od'] if book=='pair' else ['o','d'])+['n']+G4
    ex=[0]+[1]*3+[2]*3+[3]*3; go=[0]+[0,1,2]*3
    if how=='random': order=list(r0.permutation(10))
    else: key=ex if how=='exits' else go; bl=list(r0.permutation(sorted(set(key)))); order=[k for b in bl for k in r0.permutation([i for i in range(10) if key[i]==b])]
    out={}
    for arm in ARMS:
        r=np.random.default_rng([seed,78]); replay=arm.startswith('R+'); a=arm[2:] if replay else arm; fs,store,bill=[],[],[]
        for k in order:
            X=w.K[k]; q=None; P=F; extra=0; done=None
            if replay:
                seen=[]
                for s in reversed(store):
                    b=[e for e in s[3] if e!=88]; key=(s[0],s[1],len(b),*(b+[88,88])[:2])
                    if key in seen: continue
                    seen.append(key); extra+=1
                    if key in X[6]: done=s; break
            if done is not None: bill.append(extra); fs.append(fs[store.index(done)]); store.append(done); continue
            if fs and a!='fresh':
                T=tots(fs)
                if a in('everything','hedge'): P=mixp(F,T,10.,groups)
                elif a in('whole','parts','hedgewhole') and len(fs)>1:
                    sc=scores(fs,F,groups); P=mixp(F,T,{g:MENU[int(np.argmax(sc[g]))] for g in groups} if a=='parts' else MENU[int(np.argmax(sum(sc.values())))],groups)
                elif a=='wholemix': Ps=[mixp(F,T,s,groups) for s in MENU]; q=np.mean([chance(p,X,book) for p in Ps],0)
                elif a=='partsmix':                     # per group: average of the word chances over the menu
                    Ps=[mixp(F,T,s,groups) for s in MENU]; P={g:np.mean([p[g] for p in Ps],0) for g in F}
                elif a in('edit','editw','editwfloor') and len(store)>1: fi=int(a!='edit'); mu=pickmu(store,fi,ns,book); q=np.mean([echance(s,X,mu,fi,ns,book) for s in store],0); q=(q+chance(F,X,book))/2 if a=='editwfloor' else q
                elif a in('editmix','editwmix'): q=np.mean([echance(s,X,mu,int(a=='editwmix'),ns,book) for s in store for mu in MU],0)
            if q is None: q=chance(P,X,book)
            if a in('hedge','hedgewhole'): q=(q+chance(F,X,book))/2
            bill.append(extra+1/q.sum()); i=int(np.searchsorted(np.cumsum(q),r.random()*q.sum())); i=min(i,len(q)-1)
            acts=([int(X[4][i]),int(X[5][i])][:X[3][i]])+[88]; full=list(acts)
            if a=='wholemix' and fs: P=Ps[2]
            t=acttab(P); t=t/t.sum()
            while len(full)<X[2][i]+1: full.append(int(r.choice(89,p=t)))
            fs.append(count(ns,X[0][i],X[1][i],X[2][i],full)); store.append((int(X[0][i]),int(X[1][i]),int(X[2][i]),acts))
        out[arm]=bill
    return order,out
def check():
    g=np.random.default_rng(900123); worst=0
    for lang in ('equal','full','wide'):
        w=World(lang); ns=w.ns
        for book in ('words','pair'):
            F=flat(ns,book); print(lang,book,'fresh 1 in',[round(1/chance(F,X,book).sum()) for X in w.K]); X=w.K[2]; i=5; st=(int(X[0][i]),int(X[1][i]),2,[int(z) for z in (X[4][i],X[5][i])][:X[3][i]]+[88])
            for fi in (0,1):
                print('   mu=1 equals fresh, fine',fi,max(abs(1-echance(st,Y,1.,fi,ns,book).sum()/chance(F,Y,book).sum()) for Y in w.K)<1e-9,end=' ')
            for target in (2,1):                         # real redrawing, word by word
                Y=w.K[target]; q=echance(st,Y,.3 if target==2 else .6,1,ns,book).sum(); mu=.3 if target==2 else .6; n=60000 if target==2 else 400000; h=0; rr=lambda: g.random()<mu
                def num(s=None):
                    if s is None: return int(g.integers(4)) if g.random()<.5 else 4+int(g.integers(80))
                    en=int(g.integers(2)) if rr() else int(s>=4)
                    if en!=int(s>=4): return 4+int(g.integers(80)) if en else int(g.integers(4))
                    if not en: return int(g.integers(4)) if rr() else s
                    x=s-4; O,A,B=x//16,x//4%4,x%4; O=int(g.integers(5)) if rr() else O; A=int(g.integers(4)) if rr() else A; B=int(g.integers(4)) if rr() else B; return 4+16*O+4*A+B
                if target==1: n=120000
                for _ in range(n):
                    if book=='pair': o,c=(int(g.integers(ns)),int(g.integers(5))) if rr() else st[:2]
                    else: o=int(g.integers(ns)) if rr() else st[0]; c=int(g.integers(5)) if rr() else st[1]
                    m=int(g.integers(3)) if rr() else st[2]; ac=[]
                    for j in range(m+1):
                        s=st[3][j] if j<len(st[3]) else None; ks=None if s is None else 2 if s==88 else 1 if s>=84 else 0
                        kk=int(g.integers(3)) if s is None or rr() else ks
                        e=88 if kk==2 else (84+int(g.integers(4)) if kk!=ks or rr() else s) if kk==1 else num(s if kk==ks else None); ac.append(e)
                    if 88 in ac: b=ac[:ac.index(88)]; h+=len(b)<3 and (o,c,len(b),*(b+[88,88])[:2]) in Y[6]
                z=(h/n-q)/np.sqrt(q/n); worst=max(worst,abs(z)); print(f'| target {target} exact {q:.5f} drawn {h/n:.5f} z {z:+.1f}',end=' ')
            print(flush=True)
    print('worst z',worst)
if __name__=='__main__':
    if sys.argv[1]=='check': check(); sys.exit()
    lang,book,how,a,n,out=sys.argv[1:]; w=World(lang)
    with open(out,'w') as fh:
        for s in range(int(a),int(a)+int(n)):
            o,b=life(w,book,how,s)
            for arm in ARMS: print(lang,book,how,s,arm,','.join(map(str,o)),*(f'{z:.3f}' for z in b[arm]),file=fh,flush=True)

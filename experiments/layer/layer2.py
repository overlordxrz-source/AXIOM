"""LAYER1, second version of the test, after two fresh agents attacked the first (layer1.py, kept as it was; objections in results/LAYER1/check).   research/preregistrations/LAYER1.md
families SORTED.json           close pairs and kinds from the two sorters -> results/LAYER1/families.json
run OUT [n]                    the test on the real states (i2_plain.npy, i2_names.npy), n lots
world NAME SEED STRENGTH [n]   the same program on made-up states"""
import json,os,sys,random,collections,math
os.environ.setdefault('VECLIB_MAXIMUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, layer1 as L
from layer1 import O,J,cos,roots,twins
STEPS=(0,8,15,22,29,36,43); DIMS=(64,256); LAM=(.03,.1,.4,.8); SPLITS=4; TOP=5
def matching(k):
    """division k of the ten tenths into five pairs; no pair comes twice in the nine possible divisions"""
    return [(9,k)]+[((k+i)%9,(k-i)%9) for i in range(1,5)]
def frame(fam=None):
    """situations with law, field, family, tenth, kind, entries of the collectors; which pairs are right"""
    X,C,laws,lost,N=L.material(); P=json.load(open(O+'plan.json')); assert P['situations']==[{k:x[k] for k in P['situations'][0]} for x in X]; n=len(X); law=np.array([x['law'] for x in X]); F=sorted({x['field'] for x in X}); field=np.array([F.index(x['field']) for x in X])
    fam=fam or json.load(open(O+'families.json')); family=np.array(fam['family']); kinds=[np.array(k) for k in fam['kinds']]
    M=J('KNOWN1/merged.json'); W=J('KNOWN1/mix_key.json'); src={str(i):{str(x['n']):x for x in J(f'KNOWN1/links_{i}.json')} for i in(1,2,3)}; at=collections.defaultdict(list); [at[L.norm(x['name'])].append(x['i']) for x in X]; E=[set() for _ in X]
    for m in M:
        w=W[m['id']]
        if w['who'] in src:
            for s in 'ab': [E[i].add(m['id']) for i in at[L.norm(src[w['who']][w['src']]['side_'+s])]]
    sib=(law[:,None]==law[None])&(field[:,None]!=field[None]); right=sib&np.array([[not N[a]&N[b] and not E[a]&E[b] for b in range(n)] for a in range(n)])
    r=random.Random(20270150); size=collections.Counter(family[law].tolist()); o=sorted(size); r.shuffle(o); o.sort(key=lambda f:-size[f]); load=[0]*10; ten={}
    for f in o: t=min(range(10),key=lambda i:load[i]); ten[f]=t; load[t]+=size[f]
    return dict(X=X,C=C,N=N,law=law,field=field,family=family,tenth=np.array([ten[f] for f in family[law]]),kinds=kinds,right=right,sib=sib,load=load)
def lot(G,j):
    """partners by lot: inside each field and tenth the laws change places; all wordings of one law in one field move together; the same lot serves every fold"""
    g=np.random.default_rng([20270151,j]); sh=G['law'].copy()
    for t in range(10):
        for f in np.unique(G['field']):
            k=np.where((G['tenth']==t)&(G['field']==f))[0]
            if len(k): u,b=np.unique(G['law'][k],return_inverse=True); sh[k]=u[g.permutation(len(u))][b]
    return sh
def spread(Z,law,field,same=False):
    """spread of the differences between partners: same law and OTHER field (same=True: same field, that is rewordings). A law of n situations weighs n-1"""
    A=((law[:,None]==law[None])&((field[:,None]==field[None]) if same else (field[:,None]!=field[None]))).astype(float); np.fill_diagonal(A,0); u,n=np.unique(law,return_inverse=True); k=np.bincount(n); p=np.bincount(n,A.sum(1)); A*=(np.where(p>0,(k-1)/np.maximum(p,1),0))[n][:,None]; return Z.T@(A.sum(1)[:,None]*Z-A@Z)/A.sum()
def one(a):
    sp,fo,nsh,G=a; law,field,ten,N,right,sib=(G[k] for k in('law','field','tenth','N','right','sib')); pairs=matching(sp); te=np.where(np.isin(ten,pairs[fo]))[0]; ends=[i for i in te if right[i].any()]; tr=np.array([i for i in np.where(~np.isin(ten,pairs[fo]))[0] if not twins(N,i,ends)]); inner=[np.isin(ten[tr],p) for k,p in enumerate(pairs) if k!=fo]
    lt,ft=law[tr],field[tr]; other=field[te][:,None]!=field[te][None]; ok=right[np.ix_(te,te)]; pool=other&(~sib[np.ix_(te,te)]|ok); q=np.where(ok.any(1))[0]
    def rank(M,pl=pool,rt=ok):
        Z=np.where(pl,M,-np.inf)[q]; b=np.where(rt[q],Z,-np.inf).max(1)[:,None]; return 1+(Z>b).sum(1)+.5*((Z==b)&pl[q]&~rt[q]).sum(1)
    def score(M):
        D=dict(rank=rank(M))
        for i,k in enumerate(G['kinds']):      # within the partner's own kind: share of wrong ones that lie behind a right one
            own=pool&(k[law[te]][:,None]==k[law[te]][None])&~ok; Z=M[q]; v=np.full(len(q),np.nan)
            for a in range(len(q)):
                w=Z[a][own[q[a]]]; r=Z[a][ok[q[a]]]
                if len(w): v[a]=np.mean([(w<x).mean()+.5*(w==x).mean() for x in r])
            D[f'kind{i}']=v
        return D
    def states(S,idx=None):
        B={}
        for s in range(S.shape[1]): A=S[tr,s].astype(np.float64); m,sd=A.mean(0),A.std(0)+1e-6; A=(A-m)/sd; w,V=np.linalg.eigh(A@A.T); k=np.argsort(-w)[:max(DIMS)]; P=A.T@V[:,k]/np.sqrt(w[k]); T=(S[te,s]-m)/sd; B[s]=(A@P,T@P,A,T)
        return B
    def quality(Z,k): s=cos(Z,Z); o=ft[k][:,None]!=ft[k][None]; m=(lt[k][:,None]==lt[k][None])&o; h=m.any(1); b=np.where(m,s,-9).max(1); rk=((s>b[:,None])&o&~m).sum(1)+1; u,n=np.unique(lt[k][h],return_inverse=True); return float(np.mean(np.bincount(n,(1/rk)[h])/np.bincount(n)))
    def fit(cov,B,steps):
        best=(-1,)
        for s in steps:
            Z=B[s][0]
            for d in DIMS:
                C=[roots(cov(Z[~v,:d],~v),LAM) for v in inner]
                for i,lam in enumerate(LAM):
                    x=float(np.mean([quality(Z[v,:d]@c[i],v) for c,v in zip(C,inner)]))
                    if x>best[0]: best=(x,s,d,lam)
        _,s,d,lam=best; Z,Y=B[s][:2]; R=roots(cov(Z[:,:d],np.ones(len(Z),bool)),[lam])[0]; return Y[:,:d]@R,best
    B=states(G['S']); inn=list(range(1,G['S'].shape[1])); out={}; ch={}
    def arm(n,cov,B,steps): Y,ch[n]=fit(cov,B,steps); out[n]=score(cos(Y,Y))
    true=lambda Z,k:spread(Z,lt[k],ft[k]); free=lambda Z,k:Z.T@Z/len(Z)
    def plain(n,B,steps): s=max(steps,key=lambda s:np.mean([quality(B[s][2][v],v) for v in inner])); ch[n]=(0,s,0,0); out[n]=score(cos(B[s][3],B[s][3]))
    arm('trained',true,B,inn); arm('untrained',free,B,inn); plain('only divided',B,inn); arm('trained step 0',true,B,[0]); arm('untrained step 0',free,B,[0]); arm('reworded',lambda Z,k:spread(Z,lt[k],ft[k],True),B,inn); out['words']=score(G['W'][np.ix_(te,te)]) if G.get('W') is not None else out['untrained step 0']
    if G.get('NM') is not None: B2=states(G['NM']); arm('names, trained',true,B2,inn); arm('names, untrained',free,B2,inn)
    # control 'law shown': half of the situations of each tested law may be learned from, the questions come from the other half
    g=np.random.default_rng([7,sp,fo]); half=np.zeros(len(te),bool)
    for l in np.unique(law[te]): k=np.where(law[te]==l)[0]; half[g.permutation(k)[:len(k)//2]]=1
    _,s,d,lam=ch['trained']; Z,Y=B[s][:2]; ZZ=np.vstack([Z[:,:d],Y[half,:d]]); ll=np.r_[lt,law[te][half]]; ff=np.r_[ft,field[te][half]]; free2=~half; rt=ok&free2[None]&free2[:,None]; pl=pool&free2[None]; use=rt[q].any(1)
    H={n:np.where(use,rank(M,pl,rt),np.nan) for n,M in(('law shown',cos(*(2*[Y[:,:d]@roots(spread(ZZ,ll,ff),[lam])[0]]))),('law not shown',cos(*(2*[Y[:,:d]@roots(spread(Z[:,:d],lt,ft),[lam])[0]]))))}
    for j in range(nsh): sh=lot(G,j)[tr]; arm(f'lot {j}',lambda Z,k:spread(Z,sh[k],ft[k]),B,inn)
    return te[q],out,ch,H,(len(tr),len(set(lt.tolist())),len(te),len(q),int(pool[q].sum(1).min()),int(pool[q].sum(1).max()))
def flip(d,group,n=20000):
    """one-sided; whole families change sign together, because their laws are not independent"""
    u,b=np.unique(group,return_inverse=True); s=np.bincount(b,d); g=np.random.default_rng(5); x=(g.integers(0,2,(n,len(s)))*2-1)@s; return (1+(x>=s.sum()-1e-9).sum())/(n+1)
def test(G,nsh,say=print,workers=4):
    T=[(s,f,nsh,G) for s in range(SPLITS) for f in range(5)]
    if workers>1:
        from multiprocessing import get_context
        with get_context('fork').Pool(workers) as P: Z=P.map(one,T,chunksize=1)
    else: Z=[one(t) for t in T]
    law,fam=G['law'],G['family']; arms=list(Z[0][1]); n=len(law)
    def table(get):
        s,c=np.zeros(n),np.zeros(n)
        for z in Z: v=get(z); k=~np.isnan(v); s[z[0][k]]+=v[k]; c[z[0][k]]+=1
        return np.where(c>0,s/np.maximum(c,1),np.nan)
    def per(v,only=None):
        k=~np.isnan(v)&(True if only is None else only); u=np.unique(law[k]); return u,np.array([v[k&(law==l)].mean() for l in u])
    hit={a:table(lambda z:(z[1][a]['rank']<=TOP).astype(float)) for a in arms}; u,t=per(hit['trained']); val={a:per(hit[a])[1] for a in arms}; say('training situations, laws, tested situations, questions, smallest and largest pool: from',tuple(map(min,zip(*[z[4] for z in Z]))),'to',tuple(map(max,zip(*[z[4] for z in Z]))),'| laws that decide',len(u),'in',len(set(fam[u].tolist())),'families')
    say('share of questions with a partner among the first five, averaged per law'); [say(f'  {a:18s}{val[a].mean():.3f}') for a in arms if not a.startswith('lot')]; s=[val[a].mean() for a in arms if a.startswith('lot')]
    if s: say('  partners by lot   %.3f, highest %.3f, spread %.3f'%(np.mean(s),max(s),np.std(s)))
    ps=(1+sum(x>=t.mean()-1e-12 for x in s))/(1+len(s))
    def two(a,b): y=val[a]-val[b]; w=np.unique(fam[u],return_inverse=True)[1]; se=np.sqrt((np.bincount(w,y-y.mean())**2).sum())/len(y); return flip(y,fam[u]),'%+.3f (95%% %+.3f to %+.3f), laws %d to %d'%(y.mean(),y.mean()-1.96*se,y.mean()+1.96*se,(y>1e-9).sum(),(y<-1e-9).sum())
    pu,pd=two('trained','untrained'),two('trained','only divided'); K=[]
    for i in range(len(G['kinds'])):
        k={a:per(table(lambda z:z[1][a][f'kind{i}'])) for a in('trained','untrained','only divided','words')}; uk=k['trained'][0]; K.append((k,max(flip(k['trained'][1]-k[b][1],fam[uk]) for b in('untrained','only divided'))))
    v1=max(ps,pu[0],pd[0])<=.05; lawly=v1 and max(k[1] for k in K)<=.05
    say(f'V1 against partners by lot p {ps:.3f}; against untrained {pu[1]}, p {pu[0]:.4f}; against only divided {pd[1]}, p {pd[0]:.4f} -> {"YES" if v1 else "not shown"}')
    for i,(k,p) in enumerate(K): say(f'   within the own kind, sorter {i+1} (.5 = by chance):',', '.join(f'{a} {v[1].mean():.3f}' for a,v in k.items()),f'| trained against the better proof of both: p {p:.4f}')
    say('   may be called LAW, not only the broad kind:','YES' if lawly else 'no')
    h={a:table(lambda z:np.where(np.isnan(z[3][a]),np.nan,(z[3][a]<=TOP).astype(float))) for a in('law shown','law not shown')}; uh,x=per(h['law shown']); _,y=per(h['law not shown']); say('control, the tested law shown in training: %.3f against %.3f when not shown, %d laws, p %.4f'%(x.mean(),y.mean(),len(uh),flip(x-y,fam[uh])))
    say('beside'); [say(f'   {a} against {b}: {two(a,b)[1]}, p {two(a,b)[0]:.4f}') for a,b in(('trained','words'),('untrained','words'),('only divided','words'),('trained','trained step 0'),('untrained','untrained step 0'),('trained step 0','untrained step 0'),('reworded','untrained'),('trained','reworded'))+((('names, trained','names, untrained'),) if 'names, trained' in arms else ())]
    say('   chosen by "trained" (quality, step, size, shrinkage):',collections.Counter(tuple(z[2]['trained'][1:]) for z in Z).most_common(4),'| "only divided", step:',collections.Counter(z[2]['only divided'][1] for z in Z).most_common(3)); return v1,lawly
def world(name,seed,a,G):
    """made-up states: loud fields and noise, a quiet shared part. WHO shares a place there:  nothing | copies: wordings of one law in one field | entry: what one author wrote down together | cousins: only laws of a family, each family in directions of its own | kinds: only the broad kind | open: law plain to all, nothing to learn | law"""
    g=np.random.default_rng(int(seed)); law,field,X=G['law'],G['field'],G['X']; n=len(law); D=600; a=float(a); loud=g.normal(size=(60,D)); quiet=g.normal(size=(24,D)); S=np.zeros((n,3,D),np.float32)
    def place(p,q=24): return g.normal(size=(p.max()+1,q))[p]
    for s in range(3):
        Z=g.normal(size=(n,24))*.5
        if name=='law': Z+=a*(s>0)*place(law)
        if name=='kinds': Z+=a*(s>0)*place(G['kinds'][0][law])
        if name=='copies': Z+=a*(s>0)*place(law*20+field)
        if name=='entry': Z+=a*(s>0)*place(G['entry'])
        S[:,s]=(place(field,60)*1.5+g.normal(size=(n,60))*2)@loud/8+Z@quiet/8+g.normal(size=(n,D))*.5
        if name=='cousins': S[:,s]+=a*(s>0)*g.normal(size=(G['family'].max()+1,D))[G['family'][law]]*np.isin(G['family'][law],G['many'])[:,None]
        if name=='open': S[:,s]+=a*(s>0)*g.normal(size=(law.max()+1,D))[law]
    return S
def prepare(G):
    c=collections.Counter(G['family'].tolist()); G['many']=[f for f,k in c.items() if k>1]; X=G['X']; e={}; E=np.arange(len(X))
    for c in G['C']: E[c['b']]=E[c['a']]
    G['entry']=E; return G
def families(p):
    R=json.load(open(p)); R=R.get('result',R) if isinstance(R,dict) else R; n=len(json.load(open(O+'plan.json'))['laws']); num=lambda s:int(str(s).strip().lstrip('L')); P=[{tuple(sorted((num(x['a']),num(x['b'])))) for x in r['pairs']} for r in R]; w=collections.Counter(x['law'] for x in L.material()[0])
    def join(S):
        f=list(range(n))
        def r(x):
            while f[x]!=x: x=f[x]
            return x
        for a,b in S: f[r(a)]=r(b)
        u=sorted({r(i) for i in range(n)}); return [u.index(r(i)) for i in range(n)]
    big=lambda f:max(sum(w[l] for l in range(n) if f[l]==k) for k in set(f))/sum(w.values()); either,both=join(P[0]|P[1]),join(P[0]&P[1]); use='either' if big(either)<=.2 else 'both'; f=either if use=='either' else both
    print('close pairs',[len(p) for p in P],'named by both',len(P[0]&P[1]),'by either',len(P[0]|P[1]),'| largest family, share of situations: either %.2f, both %.2f'%(big(either),big(both)),'| families',len(set(either)),len(set(both)),'-> used:',use); K=[]
    for r in R: d={num(x['law']):x['k'] for x in r['kind_of']}; assert sorted(d)==list(range(n)); K.append([d[i] for i in range(n)]); print('kinds',[(k['name'],K[-1].count(k['k'])) for k in r['kinds']])
    json.dump(dict(family=f,rule=use,kinds=K,pairs=[sorted(p) for p in P],kind_names=[r['kinds'] for r in R]),open(O+'families.json','w'))
def run(out,n=99):
    from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer
    from collections import Counter
    G=frame(); K=(0,8,15,22,29,36,42,43); at=[K.index(s) for s in STEPS]; g=lambda k:np.load(os.path.join(out,f'i2_{k}.npy'))[:,at]; G['S']=g('plain'); G['NM']=g('names') if os.path.exists(os.path.join(out,'i2_names.npy')) else None; V=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform(json.load(open(O+'texts.json'))); G['W']=(V@V.T).toarray(); test(G,int(n))
if __name__=='__main__':
    if sys.argv[1]=='world': G=prepare(frame()); G['S']=world(sys.argv[2],sys.argv[3],sys.argv[4],G); test(G,int((sys.argv[5:] or [19])[0]))
    else: {'families':families,'run':run}[sys.argv[1]](*sys.argv[2:])

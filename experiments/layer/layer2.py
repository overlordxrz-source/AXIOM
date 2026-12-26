"""LAYER1, third version of the test (the first is layer1.py; the second, in commit 893531a, was stopped by its own controls), after attacks by three fresh agents (results/LAYER1/check).   research/preregistrations/LAYER1.md
families SORTED.json           close pairs and kinds from the two sorters -> results/LAYER1/families.json
run OUT [n]                    the test on the real states (i2_plain.npy, i2_names.npy), n lots
world NAME SEED STRENGTH [n]   the same program on made-up states"""
import json,os,sys,random,collections,math
os.environ.setdefault('VECLIB_MAXIMUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, layer1 as L
from layer1 import O,J,cos,roots,twins
STEPS=(0,8,15,22,29,36,43); DIMS=(64,256); LAM=(.03,.1,.4,.8); POW=(.5,1,2,3); MIX=(.3,.6,1); PARTS=10; TOP=5; MARGIN=.035; UNIT='parts'      # what changes sign together in the tests: whole parts (their laws share one map and one pool) or single laws
CURVES=[(l,p) for l in LAM for p in POW]
def curves(S,which=CURVES):
    """directions of a spread matrix and, for every curve, how strongly each is weighed: share l of the mean spread is added, then spread to the power -p/2"""
    w,V=np.linalg.eigh(S); m=np.trace(S)/len(S); return V,[(np.maximum((1-l)*w+l*m,1e-9)/m)**(-p/2) for l,p in which]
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
    near=np.zeros((len(P['laws']),)*2,bool)
    for x in fam['pairs']:
        for a,b in x: near[a,b]=near[b,a]=a!=b
    return dict(X=X,C=C,N=N,law=law,field=field,family=family,tenth=np.array(fam['tenth'])[law],out=[set(d) for d in fam['left_out']],by=[{tuple(q) for q in x} for x in fam['pairs']],kinds=kinds,right=right,sib=sib,near=near)
def lot(G,j):
    """partners by lot: inside each field and tenth the laws change places; all wordings of one law in one field move together; the same lot serves every fold"""
    g=np.random.default_rng([20270151,j]); sh=G['law'].copy()
    for t in range(10):
        for f in np.unique(G['field']):
            k=np.where((G['tenth']==t)&(G['field']==f))[0]
            if len(k): u,b=np.unique(G['law'][k],return_inverse=True); sh[k]=u[g.permutation(len(u))][b]
    return sh
SMALL='a an the of in on at to for from by with as is are was were be been it its that this these those which when where while than then so but and or if each every one two more less most some any all only not no into over under between through until because after before per'.split()
def phrasing(T):
    """58 small words, length, length of words, signs, digits: how a text is worded, hardly what it says (after the third checker)"""
    import re; F=[]
    for t in T: w=re.findall(r"[a-z']+",t.lower()); c=collections.Counter(w); m=max(len(w),1); F.append([c[f]/m for f in SMALL]+[np.log(m),np.mean([len(x) for x in w]),t.count(',')/m,t.count('.')/m,t.count(';')/m,sum(ch.isdigit() for ch in t)/m])
    F=np.array(F); return (F-F.mean(0))/(F.std(0)+1e-9)
def lean(Z,A): return Z.T@(A.sum(1)[:,None]*Z-A@Z)/A.sum()
def spread(Z,law,field,same=False):
    """spread of the differences between partners: same law and OTHER field (same=True: same field, that is rewordings). A law of n situations weighs n-1"""
    A=((law[:,None]==law[None])&((field[:,None]==field[None]) if same else (field[:,None]!=field[None]))).astype(float); np.fill_diagonal(A,0); u,n=np.unique(law,return_inverse=True); k=np.bincount(n); p=np.bincount(n,A.sum(1)); return lean(Z,A*(np.where(p>0,(k-1)/np.maximum(p,1),0))[n][:,None])
def one(a):
    """one tested part. Every situation of a law that EITHER sorter calls a close relative of a law of this part is left out of everything (spread, directions, choices), and in every arm alike: seen by one arm only, relatives would give a false yes. The same inside, where step, size and shrinkage are chosen part by part"""
    fo,nsh,G=a; law,field,ten,N,right,sib,D=(G[k] for k in('law','field','tenth','N','right','sib','out')); te=np.where(ten==fo)[0]; ends=[i for i in te if right[i].any()]; al=np.array([i for i in np.where((ten!=fo)&~np.isin(law,list(D[fo])))[0] if not twins(N,i,ends)]); la,fa,ta=law[al],field[al],ten[al]; inner=[k for k in range(PARTS) if k!=fo]
    other=field[te][:,None]!=field[te][None]; same=sib[np.ix_(te,te)]; at={int(i):k for k,i in enumerate(te)}; card=[(c['card'],at[c['a']],at[c['b']]) for c in G['C'] if c['decides'] and c['a'] in at]; ok=right[np.ix_(te,te)]; pool=other&(~sib[np.ix_(te,te)]|ok); q=np.where(ok.any(1))[0]
    def rank(M,pl=pool,rt=ok):
        Z=np.where(pl,M,-np.inf)[q]; b=np.where(rt[q],Z,-np.inf).max(1)[:,None]; return 1+(Z>b).sum(1)+.5*((Z==b)&pl[q]&~rt[q]).sum(1)
    def score(M):
        R=dict(rank=rank(M))
        lt=law[te]; rivals={f'kind{i}':k[lt][:,None]==k[lt][None] for i,k in enumerate(G['kinds'])}; rivals['relatives']=G['near'][np.ix_(lt,lt)]
        for name,near in rivals.items():      # against wrong ones of the partner's own kind only, or of close relatives only: share of them that lie behind a right one
            own=pool&near&~ok; Z=M[q]; v=np.full(len(q),np.nan)
            for a in range(len(q)):
                w=Z[a][own[q[a]]]; r=Z[a][ok[q[a]]]
                if len(w): v[a]=np.mean([(w<x).mean()+.5*(w==x).mean() for x in r])
            R[name]=v
        w=np.full((len(card),2),np.nan)        # beside: the looked-up links, whose two sides one author wrote down together
        for i,(c,a,b) in enumerate(card):
            for z,(x,y) in enumerate(((a,b),(b,a))): p=other[x]&~same[x]; w[i,z]=1+(M[x][p]>M[x,y]).sum()+.5*(M[x][p]==M[x,y]).sum()
        R['card']=w; return R
    def states(S,out=None):
        """size of each component and the strongest directions: from all situations outside the part, without laws, the same for every arm"""
        B={}
        for s in range(S.shape[1]):
            X=S[:,s].astype(np.float64)
            if out is not None: E=np.hstack([out,np.ones((len(out),1))]); X=X-E@np.linalg.lstsq(E[al],X[al],rcond=None)[0]      # fitted on the learning situations only
            A=X[al]; m,sd=A.mean(0),A.std(0)+1e-6; A=(A-m)/sd; w,V=np.linalg.eigh(A@A.T); k=np.argsort(-w)[:max(DIMS)]; P=A.T@V[:,k]/np.sqrt(w[k]); T=(X[te]-m)/sd; B[s]=(A@P,T@P,A,T)
        return B
    val=[np.where(ta==k)[0] for k in inner]; use_in={k:(ta!=k)&~np.isin(la,list(D[k])) for k in inner}; use_in[None]=np.ones(len(al),bool)
    def aims(v):
        o=fa[v][:,None]!=fa[v][None]; m=(la[v][:,None]==la[v][None])&o; h=m.any(1); return o&~m,m,h,np.unique(la[v][h],return_inverse=True)[1]
    aim=[aims(v) for v in val]
    def quality(Z,k):
        """for one inner part: 1/place of the first right partner, summed over its laws, and how many laws"""
        wrong,m,h,n=aim[k]
        if not h.any(): return 0.,0
        s=cos(Z,Z); b=np.where(m,s,-9).max(1); rk=((s>b[:,None])&wrong).sum(1)+1; return float((np.bincount(n,(1/rk)[h])/np.bincount(n)).sum()),n.max()+1
    def fit(cov,B,steps,mix=MIX):
        """cov(Z, inner part or None) -> spread of partners; None: no laws. Every map starts from the spread of ALL situations; with laws it moves from there towards the spread of partners by a share m. Step, size, share and curve are chosen for every arm by the TRUE laws of the inner parts, so 'untrained' is tuned too"""
        def mixed(Z,k,ms):
            z=Z[use_in[k]]; t=z.T@z/len(z); w=None if cov is None else cov(Z,k); return [t] if w is None else [(1-m)*t+m*w*np.trace(t)/np.trace(w) for m in ms]
        best=(-1,)
        for s in steps:
            for d in DIMS:
                Z=B[s][0][:,:d]; q=np.zeros((1 if cov is None else len(mix),len(CURVES))); n=0
                for i,k in enumerate(inner):
                    for a,S in enumerate(mixed(Z,k,mix)):
                        V,c=curves(S); A=Z[val[i]]@V
                        for b,x in enumerate(c): y,u=quality(A*x,i); q[a,b]+=y
                    n+=u
                a,b=np.unravel_index(int(np.argmax(q)),q.shape)
                if q[a,b]/n>best[0]: best=(q[a,b]/n,s,d,0 if cov is None else mix[a],CURVES[b])
        _,s,d,m,c=best; V,x=curves(mixed(B[s][0][:,:d],None,[m])[0],[c]); return B[s][1][:,:d]@V*x[0],best
    def partners(lab,same=False):
        def cov(Z,k): m=use_in[k]; return spread(Z[m],lab[m],fa[m],same)
        return cov
    free=None
    B=states(G['S']); inn=list(range(1,G['S'].shape[1])); out={}; ch={}
    def arm(n,cov,B,steps): Y,ch[n]=fit(cov,B,steps); out[n]=score(cos(Y,Y))
    def plain(n,B,steps): s=max(steps,key=lambda s:sum(quality(B[s][2][v],i)[0] for i,v in enumerate(val))); ch[n]=(0,s,0,0); out[n]=score(cos(B[s][3],B[s][3]))
    arm('trained',partners(la),B,inn); arm('untrained',free,B,inn); plain('only divided',B,inn)
    for i,K in enumerate(G['kinds']):      # rivals for LAW: taught only by pairs of one broad kind, other law, other field
        kl=K[la]; A=((kl[:,None]==kl[None])&(la[:,None]!=la[None])&(fa[:,None]!=fa[None])).astype(float); arm(f'same kind {i+1}',lambda Z,k,A=A:lean(Z[use_in[k]],A[np.ix_(use_in[k],use_in[k])]),B,inn)
    if nsh<0: return te[q],out,ch,None,(0,)
    arm('trained step 0',partners(la),B,[0]); arm('untrained step 0',free,B,[0]); arm('reworded',partners(la,True),B,inn); out['words']=score(G['W'][np.ix_(te,te)]) if G.get('W') is not None else out['untrained step 0']
    # 'self-taught': nobody tells which belong together; partners are guessed: the three nearest of other fields under the untrained map, taken when the nearness is mutual
    _,s,d,_,c=ch['untrained']; Z=B[s][0][:,:d]; V,x=curves(Z.T@Z/len(Z),[c]); y=Z@V*x[0]; M=np.where(fa[:,None]!=fa[None],cos(y,y),-9); near=M>=np.sort(M,1)[:,-3][:,None]; guess=(near&near.T).astype(float); ch['guess']=float(guess[la[:,None]==la[None]].sum()/guess.sum()); arm('self-taught',lambda Z,k:lean(Z[use_in[k]],guess[np.ix_(use_in[k],use_in[k])]),B,inn)
    if G.get('NM') is not None: B2=states(G['NM']); arm('names, trained',partners(la),B2,inn); arm('names, untrained',free,B2,inn)
    if G.get('PH') is not None: B3=states(G['S'],G['PH']); arm('trained, phrasing out',partners(la),B3,inn); arm('untrained, phrasing out',free,B3,inn)
    # control 'law shown': half of the situations of each tested law may be learned from, the questions come from the other half
    g=np.random.default_rng([7,fo]); half=np.zeros(len(te),bool)
    for l in np.unique(law[te]): k=np.where(law[te]==l)[0]; half[g.permutation(k)[:len(k)//2]]=1
    _,s,d,m,c=ch['trained']; Z,Y=B[s][:2]; ZZ=np.vstack([Z[:,:d],Y[half,:d]]); ll=np.r_[la,law[te][half]]; ff=np.r_[fa,field[te][half]]; rt=ok&~half[None]&~half[:,None]; pl=pool&~half[None]; use=rt[q].any(1); H={}
    T=Z[:,:d].T@Z[:,:d]/len(Z)
    for n,S in(('law shown',spread(ZZ,ll,ff)),('law not shown',spread(Z[:,:d],la,fa))): V,x=curves((1-m)*T+m*S*np.trace(T)/np.trace(S),[c]); y=Y[:,:d]@V*x[0]; H[n]=np.where(use,rank(cos(y,y),pl,rt),np.nan)
    out['cards']=[c[0] for c in card]
    for j in range(nsh): arm(f'lot {j}',partners(lot(G,j)[al]),B,inn)
    return te[q],out,ch,H,(len(al),len(set(la.tolist())),len(te),len(q),int(pool[q].sum(1).min()),int(pool[q].sum(1).max()))
def flip(d,group,n=20000):
    """one-sided sign-flip test; what is in one group changes sign together. All sign patterns if there are few groups"""
    u,b=np.unique(group,return_inverse=True); s=np.bincount(b,d); k=len(s)
    if k<=12: x=(((np.arange(2**k)[:,None]>>np.arange(k))&1)*2-1)@s; return float((x>=s.sum()-1e-9).mean())
    g=np.random.default_rng(5); x=(g.integers(0,2,(n,k))*2-1)@s; return (1+(x>=s.sum()-1e-9).sum())/(n+1)
def test(G,nsh,say=print,workers=4):
    T=[(f,nsh,G) for f in range(PARTS)]
    if workers>1:
        from multiprocessing import get_context
        with get_context('fork').Pool(workers) as P: Z=P.map(one,T,chunksize=1)
    else: Z=[one(t) for t in T]
    law=G['law']; single=np.arange(law.max()+1); part=np.zeros(law.max()+1,int); part[law]=G['tenth']; fam,also=(part,single) if UNIT=='parts' else (single,part); arms=[a for a in Z[0][1] if a!='cards']; n=len(law)
    def table(get):
        s,c=np.zeros(n),np.zeros(n)
        for z in Z: v=get(z); k=~np.isnan(v); s[z[0][k]]+=v[k]; c[z[0][k]]+=1
        return np.where(c>0,s/np.maximum(c,1),np.nan)
    def per(v,only=None):
        k=~np.isnan(v)&(True if only is None else only); u=np.unique(law[k]); return u,np.array([v[k&(law==l)].mean() for l in u])
    hit={a:table(lambda z:1/z[1][a]['rank']) for a in arms}; five={a:table(lambda z:(z[1][a]['rank']<=TOP).astype(float)) for a in arms if not a.startswith('lot')}; u,t=per(hit['trained']); val={a:per(hit[a])[1] for a in arms}; say('training situations, laws, tested situations, questions, smallest and largest pool: from',tuple(map(min,zip(*[z[4] for z in Z]))),'to',tuple(map(max,zip(*[z[4] for z in Z]))),'| laws that decide',len(u))
    say('1 / place of the first right partner, averaged per law | share among the first five'); [say(f'  {a:18s}{val[a].mean():.3f} | {per(five[a])[1].mean():.3f}') for a in arms if not a.startswith('lot')]; s=[val[a].mean() for a in arms if a.startswith('lot')]
    if s: say('  partners by lot   %.3f, highest %.3f, spread %.3f'%(np.mean(s),max(s),np.std(s)))
    ps=(1+sum(x>=t.mean()-1e-12 for x in s))/(1+len(s))
    def two(a,b):
        y=val[a]-val[b]; w=np.unique(fam[u],return_inverse=True)[1]; k=w.max()+1; se=np.sqrt((np.bincount(w,y-y.mean())**2).sum()*k/(k-1))/len(y); t=2.262 if k==10 else 1.96
        return flip(y,fam[u]),'%+.3f (95%% %+.3f to %+.3f), laws %d to %d'%(y.mean(),y.mean()-t*se,y.mean()+t*se,(y>1e-9).sum(),(y<-1e-9).sum()),flip(y,also[u])
    pu,pd=two('trained','untrained'),two('trained','only divided'); K=[]
    for i in range(len(G['kinds'])):
        k={a:per(table(lambda z:z[1][a][f'kind{i}'])) for a in('trained','untrained','only divided','same kind 1','same kind 2','words') if a in arms}; uk=k['trained'][0]; K.append((k,{b:flip(k['trained'][1]-k[b][1],fam[uk]) for b in('untrained','only divided','same kind 1','same kind 2')}))
    y=val['trained']-val['untrained']; gain=y.mean(); least=min(y[fam[u]!=x].mean() for x in np.unique(fam[u])); pk=max(max(p.values()) for _,p in K); old=max(max(p['untrained'],p['only divided']) for _,p in K)
    if nsh<0: return dict(tr=t.mean(),un=val['untrained'].mean(),un5=per(five['untrained'])[1].mean(),gain=gain,least=least,pu=pu[0],pd=pd[0],kind=pk,kind_without_rivals=old,v1=bool(max(pu[0],pd[0])<=.05 and least>MARGIN),law=bool(max(pu[0],pd[0],pk)<=.05 and least>MARGIN))
    v1=max(ps,pu[0],pd[0])<=.05 and min(gain,least)>MARGIN; lawly=v1 and pk<=.05
    say(f'V1 against partners by lot p {ps:.3f}; against untrained {pu[1]}, p {pu[0]:.4f}; against only divided {pd[1]}, p {pd[0]:.4f} -> {"YES" if v1 else "not shown"}'); say(f'   sign tests by {UNIT}; by the other unit: against untrained p {pu[2]:.4f}, against only divided p {pd[2]:.4f}')
    say(f'   gain when any one part is left out: at least {least:+.3f} (must exceed {MARGIN}); gain by part:',' '.join('%+.3f'%y[fam[u]==x].mean() for x in np.unique(fam[u])))
    for i,(k,p) in enumerate(K): say(f'   within the own kind, sorter {i+1} (share of wrong ones behind a right one, .5 = by chance, {len(k["trained"][0])} laws):',', '.join(f'{a} {v[1].mean():.3f}' for a,v in k.items()),'| p of trained against',', '.join(f'{b} {v:.4f}' for b,v in p.items()))
    say('   kind only, all questions: '+', '.join(f'{b} against untrained {two(b,"untrained")[1]}, p {two(b,"untrained")[0]:.4f}' for b in('same kind 1','same kind 2')))
    k={a:per(table(lambda z:z[1][a]['relatives'])) for a in('trained','untrained','only divided','words')}; uk=k['trained'][0]; pr=max(flip(k['trained'][1]-k[b][1],fam[uk]) for b in('untrained','only divided')); say(f'   beside, against close relatives only (.5 = by chance, {len(uk)} laws):',', '.join(f'{a} {v[1].mean():.3f}' for a,v in k.items()),f'| p {pr:.4f}')
    say('   may be called LAW, not only the broad kind:','YES' if lawly else 'no')
    h={a:table(lambda z:np.where(np.isnan(z[3][a]),np.nan,1/z[3][a])) for a in('law shown','law not shown')}; uh,x=per(h['law shown']); _,y=per(h['law not shown']); say('control (insensitive), the tested law shown in training: %.3f against %.3f when not shown, %d laws, p %.4f'%(x.mean(),y.mean(),len(uh),flip(x-y,fam[uh])))
    say('beside'); [say(f'   {a} against {b}: {two(a,b)[1]}, p {two(a,b)[0]:.4f}') for a,b in(('trained','words'),('untrained','words'),('only divided','words'),('trained','trained step 0'),('untrained','untrained step 0'),('trained step 0','untrained step 0'),('reworded','untrained'),('trained','reworded'),('self-taught','untrained'),('trained','self-taught'))+((('names, trained','names, untrained'),) if 'names, trained' in arms else ())+((('trained, phrasing out','untrained, phrasing out'),('untrained','untrained, phrasing out')) if 'trained, phrasing out' in arms else ())]
    C={a:np.vstack([z[1][a]['card'] for z in Z]) for a in('trained','untrained','only divided','words')}; say('   the %d looked-up links (both sides written by one author), share of sides with the partner among the first five:'%len(C['words']),', '.join(f'{a} {(v<=TOP).mean():.3f}' for a,v in C.items()),'| 1/place:',', '.join(f'{a} {(1/v).mean():.3f}' for a,v in C.items()))
    say('   chosen by "trained" (step, size, share of partners, curve):',collections.Counter(tuple(z[2]['trained'][1:]) for z in Z).most_common(4),'| guessed partners that are right: %.2f'%np.mean([z[2]['guess'] for z in Z]),'| "untrained":',collections.Counter(tuple(z[2]['untrained'][1:]) for z in Z).most_common(3),'| "only divided", step:',collections.Counter(z[2]['only divided'][1] for z in Z).most_common(3)); return v1,lawly
def world(name,seed,a,G):
    """made-up states: loud fields and noise, a quiet shared part. WHO shares a place there:  nothing | copies: wordings of one law in one field | entry: what one author wrote down together | cousins: two close relatives share one place, nothing general to learn | kinds: only the broad kind | open: law plain to all, nothing to learn | law"""
    g=np.random.default_rng(int(seed)); law,field,X=G['law'],G['field'],G['X']; n=len(law); D=600; a=float(a); loud=g.normal(size=(60,D)); quiet=g.normal(size=(24,D)); S=np.zeros((n,3,D),np.float32)
    def place(p,q=24): return g.normal(size=(p.max()+1,q))[p]
    if name in('kmix','kmix0'):      # after the third checker: the broad kind hidden as in hkinds (.8) and the law itself plain to all; kmix0: without the kind
        K=np.unique(G['kinds'][0],return_inverse=True)[1][law]; M=g.normal(size=(D,D))/np.sqrt(D)*np.exp(-np.arange(D)/150)[:,None]; Q=g.normal(size=(96,D))/np.sqrt(D); P=place(law,D)
        for s in range(3): v=.64*(s>0)*(name=='kmix'); S[:,s]=(.5*place(field,D)+g.normal(size=(n,D))+a*(s>0)*P)@M+1.5*np.hstack([np.sqrt(v)*place(K)+np.sqrt(1-v)*g.normal(size=(n,24)),g.normal(size=(n,72))])@Q
        return S
    if name=='six':      # after the third checker: six kindred steps as in the real states, law plain to all but unevenly, nothing to learn
        base=lambda:g.normal(size=(D,D))/np.sqrt(D)*np.exp(-np.arange(D)/150)[:,None]; S=np.zeros((n,7,D),np.float32); P=place(law,D)*np.exp(.5*g.normal(size=law.max()+1))[law][:,None]; N0=.5*place(field,D)+g.normal(size=(n,D)); M,R=base(),base()
        for s in range(7): S[:,s]=(.8*N0+.6*(.5*place(field,D)+g.normal(size=(n,D)))+a*(0,.6,.8,.95,1,.9,.7)[s]*P)@(.8*M+.6*base())
        return S
    if name in('hidden','hkinds','hgroups'):      # what is shared sits in 24 directions exactly as loud as 72 others in which only the single situation counts: only pairs can tell which. shared: the law | only the broad kind (sorter 1) | only groups of about five laws, finer than the kinds
        r=np.random.default_rng([3,int(seed)]); K=G['kinds'][0]; who=dict(hidden=law,hkinds=np.unique(K,return_inverse=True)[1][law],hgroups=np.unique(K*10+r.integers(0,3,len(K)),return_inverse=True)[1][law])[name]
        v=a*a; M=g.normal(size=(D,D))/np.sqrt(D)*np.exp(-np.arange(D)/150)[:,None]; Q=g.normal(size=(96,D))/np.sqrt(D)
        for s in range(3): u=v*(s>0); S[:,s]=(.5*place(field,D)+g.normal(size=(n,D)))@M+1.5*np.hstack([np.sqrt(u)*place(who)+np.sqrt(1-u)*g.normal(size=(n,24)),g.normal(size=(n,72))])@Q
        return S
    if name=='cousins':      # after the second checker: noise, fields and places all spread in the same way, so that nothing general can be learned; two close relatives (each law at most one, pairs named by both sorters) share one place
        u=sorted(set.intersection(*G['by'])); random.Random(int(seed)).shuffle(u); pl=np.arange(law.max()+1); free=set(pl.tolist())
        for x,y in u:
            if x in free and y in free: pl[y]=x; free-={x,y}
        M=g.normal(size=(D,D))/np.sqrt(D)*np.exp(-np.arange(D)/150)[:,None]
        for s in range(3): S[:,s]=(.5*place(field,D)+g.normal(size=(n,D))+a*(s>0)*place(pl,D)[law])@M
        return S
    for s in range(3):
        Z=g.normal(size=(n,24))*.5
        if name=='law': Z+=a*(s>0)*place(law)
        if name=='kinds': Z+=a*(s>0)*place(G['kinds'][0][law])
        if name=='copies': Z+=a*(s>0)*place(law*20+field)
        if name=='entry': Z+=a*(s>0)*place(G['entry'])
        S[:,s]=(place(field,60)*1.5+g.normal(size=(n,60))*2)@loud/8+Z@quiet/8+g.normal(size=(n,D))*.5
        if name=='open': S[:,s]+=a*(s>0)*g.normal(size=(law.max()+1,D))[law]
    return S
def prepare(G):
    E=np.arange(len(G['X']))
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
    G=frame(); K=(0,8,15,22,29,36,42,43); at=[K.index(s) for s in STEPS]; g=lambda k:np.load(os.path.join(out,f'i2_{k}.npy'))[:,at]; G['S']=g('plain'); G['NM']=g('names'); assert len(G['S'])==len(G['NM'])==len(G['X']) and np.isfinite(G['S']).all() and np.isfinite(G['NM']).all(); T=json.load(open(O+'texts.json')); G['PH']=phrasing(T); V=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform(T); G['W']=(V@V.T).toarray(); test(G,int(n))
if __name__=='__main__':
    if sys.argv[1]=='world': G=prepare(frame()); G['S']=world(sys.argv[2],sys.argv[3],sys.argv[4],G); test(G,int((sys.argv[5:] or [19])[0]))
    else: {'families':families,'run':run}[sys.argv[1]](*sys.argv[2:])

"""LAYER1: can a small trained map on a frozen language model bring situations of the same law from different fields together, for laws it never saw?   research/preregistrations/LAYER1.md
make            situations, laws, writing calls -> results/LAYER1/
texts RAW.json  answers of the writers -> texts.json
states OUT      inner states of the open 3B model (/usr/bin/python3, mlx)
run OUT [n]     the test, n shuffles | planted SEED STRENGTH [n]: the same program on made-up states"""
import json,os,sys,re,random,collections,itertools,math
os.environ.setdefault('VECLIB_MAXIMUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'..','..','results',''); O=R+'LAYER1/'; sys.path[:0]=[os.path.join(H,'..','known'),os.path.join(H,'..','inner')]
STEPS=(0,8,15,22,29,36,43); DIMS=(64,256); LAM=(.1,.4,.8); SPLITS=4; FOLDS=5; INNER=3; TOP=5
J=lambda p:json.load(open(R+p)); norm=lambda t:re.sub(r'\W+',' ',t.lower()).strip()
def material():
    """links that both mergers call exact, free of reserved fields and of change over time; laws joined when either merger joins them; laws near a reserved field taken out whole"""
    from match1 import clean,stems,Q
    M={m['id']:m for m in J('KNOWN1/merged.json')}; W=J('KNOWN1/mix_key.json'); s2f=J('KNOWN1/second_to_first.json'); S={s2f[m['id']]:m for m in J('KNOWN1/merged_second.json')}
    L={str(i):{str(x['n']):x for x in J(f'KNOWN1/links_{i}.json')} for i in(1,2,3)}; k=J('KNOWN1/cards2/key.json'); bad={k['cards'][c]['label'] for c in list(k['out'])+list(k['arguable'])}
    good=lambda m:not m['reserved'] and not m['needs_time'] and m['own'] and m['exact'] and m['field_a']!=m['field_b']
    U=[i for i,m in M.items() if W[i]['who'] in L and good(m) and not S[i]['reserved'] and not S[i]['needs_time']]; p={}
    def f(x):
        p.setdefault(x,x)
        while p[x]!=x: x=p[x]
        return x
    for i in U: p[f('1'+M[i]['label'])]=f('2'+S[i]['label'])
    out={f('1'+b) for b in bad}; Z={}; card={}
    for i in U:
        g=f('1'+M[i]['label'])
        if g in out: continue
        x=L[W[i]['who']][W[i]['src']]
        for s in 'ab': Z.setdefault((g,norm(x['side_'+s])),dict(law=g,field=M[i]['field_'+s],name=x['side_'+s]))
    C=clean(); lost=[]
    for c in sorted({q['card'] for q in Q}):
        i=k['cards'][c]['entry']; g=f('1'+M[i]['label']); x=L[W[i]['who']][W[i]['src']]; a,b=(Z.get((g,norm(x['side_'+s]))) for s in 'ab')
        if a is None or b is None or a['field']==b['field']: lost.append(c); continue
        card[c]=(a,b,c in C)
    X=[v for _,v in sorted(Z.items(),key=lambda t:(t[0][0],t[0][1]))]; n=collections.Counter(x['law'] for x in X); X=[x for x in X if n[x['law']]>1]; laws=sorted({x['law'] for x in X})
    for i,x in enumerate(X): x.update(i=i,law=laws.index(x['law']))
    return X,[dict(card=c,a=a['i'],b=b['i'],law=a['law'],decides=d) for c,(a,b,d) in card.items()],laws,lost,[set(stems(x['name'])) for x in X]
def twins(N,a,B): return any(len(N[a]&N[b])*2>=len(N[a]|N[b])>0 for b in B)
def make():
    from match1 import HEAD,STYLE,js
    X,C,laws,lost,N=material(); r=random.Random(20270120); n=math.ceil(len(X)/13)
    while 1:
        o=list(range(len(X))); r.shuffle(o); B=[o[i::n] for i in range(n)]
        for _ in range(4000):
            w=[(b,x) for b in B for x in b if sum(X[y]['law']==X[x]['law'] for y in b)>1]
            if not w: break
            b,x=r.choice(w); c=r.choice(B); y=r.choice(c); b[b.index(x)],c[c.index(y)]=y,x
        if not w: break
    os.makedirs(O,exist_ok=True); json.dump(dict(situations=X,cards=C,laws=laws,batches=B),open(O+'plan.json','w'),ensure_ascii=False)
    P=[dict(id=f'w_{i+1}',prompt=HEAD%(len(b),STYLE['plain'])+'\n'.join(f"{j+1}. [{X[x]['field']}] {X[x]['name']}" for j,x in enumerate(b))) for i,b in enumerate(B)]; js(O+'write.js','short-descriptions',P)
    k=collections.Counter(x['law'] for x in X); print('situations',len(X),'laws',len(laws),'pairs from different fields',sum(a['law']==b['law'] and a['field']!=b['field'] for a,b in itertools.combinations(X,2)),'| cards',len(C),'that decide',sum(c['decides'] for c in C),'| cards lost',lost,'| calls',len(P)); print('situations per law',sorted(collections.Counter(k.values()).items())); print('fields',collections.Counter(x['field'] for x in X).most_common()); print(P[0]['prompt'])
def texts(raw):
    from match1 import rows
    d=json.load(open(O+'plan.json')); T={}
    for x in json.load(open(raw)):
        D=rows(x['text'])
        for j,q in enumerate(d['batches'][int(x['id'].split('_')[1])-1]):
            if D.get(j+1): T[q]=D[j+1]
    miss=[i for i in range(len(d['situations'])) if i not in T]; w=sorted(len(t.split()) for t in T.values()); print('texts',len(T),'missing',miss,'words',w[len(w)//10],w[len(w)//2],w[-len(w)//10]); assert not miss
    json.dump([T[i] for i in range(len(T))],open(O+'texts.json','w'),indent=0,ensure_ascii=False)
def states(out):
    import mlx.core as mx, numpy as np; from nb import load,states as S
    m,t,c=load(); b=[c['bos_token_id']]; T=json.load(open(O+'texts.json')); A=np.zeros((len(T),len(STEPS),c['hidden_size']),np.float32)
    for i,s in enumerate(T): h,_=S(m,b+t.encode(s,add_special_tokens=False).ids); A[i]=np.array(mx.stack([h[l][0,1:].astype(mx.float32).mean(0) for l in STEPS]))
    assert np.isfinite(A).all(); np.save(os.path.join(out,'layer1.npy'),A); print(A.shape,'largest value %.1f'%abs(A).max())
# ---- the test
import numpy as np
def split(laws,k,r): o=list(laws); r.shuffle(o); return [set(o[i::k]) for i in range(k)]
def roots(S,lams):
    """for every shrinkage lam the matrix that makes (1-lam) S + lam (mean spread) I round; the directions are the same for all lam"""
    w,V=np.linalg.eigh(S); return [V/np.sqrt((1-l)*w+l*np.trace(S)/len(S)) for l in lams]
def within(Z,law,field):
    """spread of the differences between partners: same law, DIFFERENT field only, so that two wordings of one situation teach nothing. A law of n situations weighs n-1, however many pairs it has"""
    A=((law[:,None]==law[None])&(field[:,None]!=field[None])).astype(float); u,n=np.unique(law,return_inverse=True); k=np.bincount(n); p=np.bincount(n,A.sum(1)); A*=(np.where(p>0,(k-1)/np.maximum(p,1),0))[n][:,None]; return Z.T@(A.sum(1)[:,None]*Z-A@Z)/A.sum()
def cos(A,B): A=A/np.linalg.norm(A,axis=1,keepdims=True); B=B/np.linalg.norm(B,axis=1,keepdims=True); return A@B.T
def quality(Z,law,field):
    """mean over laws of 1/rank of the best partner of the same law in another field; used only inside the training laws, to choose step, size and shrinkage"""
    s=cos(Z,Z); o=field[:,None]!=field[None]; same=(law[:,None]==law[None])&o; h=same.any(1); best=np.where(same,s,-9).max(1); rk=((s>best[:,None])&o&~same).sum(1)+1; q=(1/rk)[h]; l=law[h]; u,n=np.unique(l,return_inverse=True); return float(np.mean(np.bincount(n,q)/np.bincount(n)))
def one(a):
    """one split, one fold: everything is fitted and chosen on the training laws. Returns per arm the deciding queries found"""
    sp,fo,nsh,G=a; X,law,field,cards,N,F,W=G; r=random.Random(1000*sp+7); AT=split(range(law.max()+1),10,random.Random(4242)); test=set().union(*(AT[z] for z in split(range(10),FOLDS,r)[fo])); te=np.array([i for i in range(len(law)) if law[i] in test]); q=[(c[s],c[t],c['card'],c['decides']) for c in cards if c['law'] in test for s,t in('ab','ba')]
    ends={x for z in q for x in z[:2]}; tr=np.array([i for i in range(len(law)) if law[i] not in test and not twins(N,i,ends)]); lt,ft=law[tr],field[tr]; g=np.random.default_rng(1000*sp+fo); inner=[np.array([l in v for l in lt]) for v in split(sorted(set(lt.tolist())),INNER,r)]
    base={}
    for s in range(X.shape[1]):
        A=X[tr,s].astype(np.float64); m,sd=A.mean(0),A.std(0)+1e-6; A=(A-m)/sd; w,V=np.linalg.eigh(A@A.T); k=np.argsort(-w)[:max(DIMS)]; B=A.T@V[:,k]/np.sqrt(w[k]); base[s]=(A@B,((X[te,s]-m)/sd)@B)
    def fit(cov,steps):
        """cov(Z, rows) -> matrix. Chooses by the true laws of the inner folds, for every arm alike; only the matrix differs between the arms"""
        best=(-1,)
        for s in steps:
            Z=base[s][0]
            for d in DIMS:
                C=[roots(cov(Z[~v,:d],~v),LAM) for v in inner]
                for i,lam in enumerate(LAM):
                    x=float(np.mean([quality(Z[v,:d]@c[i],lt[v],ft[v]) for c,v in zip(C,inner)]))
                    if x>best[0]: best=(x,s,d,lam)
        _,s,d,lam=best; Z,Y=base[s]; return Y[:,:d]@roots(cov(Z[:,:d],np.ones(len(Z),bool)),[lam])[0],best
    at={x:i for i,x in enumerate(te)}
    def found(M):
        D={}
        for x,y,c,_ in q: p=[i for i,z in enumerate(te) if field[z]!=field[x] and (law[z]!=law[x] or z==y)]; v=M[at[x]]; D[c,x]=(sum(v[i]>v[at[y]] for i in p)+1,len(p))
        return D
    inn=list(range(1,X.shape[1])); allin=lambda Z,k:Z.T@Z/len(Z); out={}; ch={}
    def arm(n,cov,steps): Y,ch[n]=fit(cov,steps); out[n]=found(cos(Y,Y))
    arm('trained',lambda Z,k:within(Z,lt[k],ft[k]),inn); arm('untrained',allin,inn); arm('trained step 0',lambda Z,k:within(Z,lt[k],ft[k]),[0]); arm('untrained step 0',allin,[0]); out['words']=found(W[np.ix_(te,te)]) if W is not None else out['untrained step 0']
    best=max(inn,key=lambda s:quality((base[s][0]),lt,ft)); out['plain cosine']=found(cos(base[best][1],base[best][1]))
    for j in range(nsh):
        g=np.random.default_rng([j,31]); full=law.copy()
        for f in range(field.max()+1):
            for z in AT:
                k=np.array([i for i in range(len(law)) if field[i]==f and law[i] in z],int)
                if len(k): u,b=np.unique(law[k],return_inverse=True); full[k]=u[g.permutation(len(u))][b]
        sh=full[tr]
        arm(f'shuffled {j}',lambda Z,k:within(Z,sh[k],ft[k]),inn)
    return out,ch,(len(tr),len(te),len(q))
def flip(d,n=20000):
    """one-sided sign-flip test on per-law differences"""
    d=np.asarray(d); g=np.random.default_rng(5); s=(g.integers(0,2,(n,len(d)))*2-1)@d; return (1+(s>=d.sum()-1e-9).sum())/(n+1)
def test(G,nsh,say=print):
    from multiprocessing import get_context
    with get_context('fork').Pool(4) as P: Z=P.map(one,[(s,f,nsh,G) for s in range(SPLITS) for f in range(FOLDS)],chunksize=1)
    dec={c['card'] for c in G[3] if c['decides']}; arms=list(Z[0][0]); V={a:collections.defaultdict(list) for a in arms}; pool=[]
    for o,_,_ in Z:
        for a in arms:
            for (c,x),(rk,n) in o[a].items(): V[a][c].append(rk<=TOP); pool.append(n)
    val=lambda a,D:np.array([np.mean(V[a][c]) for c in sorted(D)]); every={c['card'] for c in G[3]}; say('training situations, tested situations, questions per fold: from',tuple(map(min,zip(*[z[2] for z in Z]))),'to',tuple(map(max,zip(*[z[2] for z in Z]))),'| pool %d to %d | by chance %.3f'%(min(pool),max(pool),float(np.mean([TOP/n for n in pool]))))
    say('laws that decide',len(dec),'| share of partners among the first five: deciding laws | all checked laws')
    for a in arms[:6]: say(f'  {a:18s}{val(a,dec).mean():.3f} | {val(a,every).mean():.3f}')
    T=val('trained',dec); s=[val(a,dec).mean() for a in arms if a.startswith('shuffled')]
    if s: say('  shuffled laws: mean %.3f, highest %.3f, sd %.3f'%(np.mean(s),max(s),np.std(s)))
    ps=(1+sum(x>=T.mean()-1e-12 for x in s))/(1+len(s)); pu,pw,p0=(flip(T-val(a,dec)) for a in('untrained','words','trained step 0'))
    say('V1 the map learns law and carries it to new laws: against shuffled laws p %.3f, against untrained p %.4f -> %s'%(ps,pu,'YES' if max(ps,pu)<=.05 else 'not shown')); say('V2 trained map against shared words: p %.4f -> %s | other way p %.4f'%(pw,'YES' if pw<=.05 else 'not shown',flip(val('words',dec)-T))); say('V3 inner states against word vectors, both trained: p %.4f -> %s | other way p %.4f'%(p0,'YES' if p0<=.05 else 'not shown',flip(val('trained step 0',dec)-T)))
    say('beside: trained word vectors against untrained ones p %.4f, against words p %.4f | per-law sd of trained minus untrained %.3f'%(flip(val('trained step 0',dec)-val('untrained step 0',dec)),flip(val('trained step 0',dec)-val('words',dec)),np.std(T-val('untrained',dec)))); say('chosen (inner quality, step, size, shrinkage), first split:',[tuple(round(float(y),3) for y in z[1]['trained']) for z in Z[:FOLDS]]); return max(ps,pu)<=.05
def frame():
    X,C,laws,lost,N=material(); F=sorted({x['field'] for x in X}); return X,np.array([x['law'] for x in X]),np.array([F.index(x['field']) for x in X]),C,N
def run(out,n=99):
    from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer
    X,law,field,C,N=frame(); T=json.load(open(O+'texts.json')); A=np.load(os.path.join(out,'layer1.npy')); assert len(A)==len(T)==len(X); W=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform(T); test((A,law,field,C,N,None,(W@W.T).toarray()),int(n))
def planted(seed,strength,n=19):
    """made-up states: loud field and noise directions, a quiet shared part in which every law has its own place. strength 0 = no law in the states"""
    X,law,field,C,N=frame(); g=np.random.default_rng(int(seed)); D=600; n_=len(law); loud=g.normal(size=(60,D)); quiet=g.normal(size=(24,D)); A=np.zeros((n_,3,D),np.float32)
    for s in range(3): A[:,s]=(g.normal(size=(field.max()+1,60))[field]*1.5+g.normal(size=(n_,60))*2)@loud/8+(float(strength)*g.normal(size=(law.max()+1,24))[law]*(s>0)+g.normal(size=(n_,24))*.5)@quiet/8+g.normal(size=(n_,D))*.5
    return test((A,law,field,C,N,None,None),int(n))
if __name__=='__main__': {'make':make,'texts':texts,'states':states,'run':run,'planted':planted}[sys.argv[1]](*sys.argv[2:])

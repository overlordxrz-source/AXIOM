"""INNER2: the review's finding on FRESH links: do the inner states of an untouched trained model, each component divided by its spread, bring situations of one law from different fields together better than shared words?
research/preregistrations/INNER2.md      states OUT (/usr/bin/python3, mlx) | score OUT | fake OUT (made-up states, to try the scoring)"""
import json,os,sys,random,re,itertools,collections
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'..','..','results',''); sys.path[:0]=[H,os.path.join(H,'..','known'),os.path.join(H,'..','layer')]
KEEP=(0,8,15,22,29,36,42,43); STEP=42; TOP=5
def words_mixed(T,k): r=random.Random(20270130+k); return [' '.join(r.sample(t.split(),len(t.split()))) for t in T]
def batch(m,ids,steps):
    """several texts at once: filled up at the END, so that under the causal mask no real token sees the filling. Average over the real tokens without the first"""
    import mlx.core as mx, mlx.nn as nn, numpy as np
    n=max(map(len,ids)); x=mx.array([i+[0]*(n-len(i)) for i in ids]); h=m.model.embed_tokens(x); mask=nn.MultiHeadAttention.create_additive_causal_mask(n).astype(h.dtype); w=mx.array([[0.]+[1.]*(len(i)-1)+[0.]*(n-len(i)) for i in ids])[:,:,None]; av=lambda h:(h.astype(mx.float32)*w).sum(1)/w.sum(1); S={0:av(h)}; l=0
    for _ in range(2):
        for f in m.model.layers:
            h=f(h,mask,None); l+=1
            if l in steps: S[l]=av(h)
        h=m.model.norm(h)
    y=mx.stack([S[s] for s in steps],1); mx.eval(y); return np.array(y)
def states(out):
    import numpy as np, time; from nb import load,states as one
    m,t,c=load(); b=[c['bos_token_id']]; T=json.load(open(R+'LAYER1/texts.json')); names=[x['name'] for x in json.load(open(R+'LAYER1/plan.json'))['situations']]; e=lambda s:b+t.encode(s,add_special_tokens=False).ids
    import mlx.core as mx
    x=[e(s) for s in T[:16]]; A=batch(m,x,KEEP); B=np.stack([np.stack([np.array(h[0,1:].astype(mx.float32).mean(0)) for h in [one(m,i)[0][s] for s in KEEP]]) for i in x]); d=[float(np.min([np.corrcoef(A[i,s],B[i,s])[0,1] for i in range(16)])) for s in range(len(KEEP))]; print('several at once against one by one, lowest correlation per step',[round(y,4) for y in d]); assert min(d)>.995
    for k,v,steps in [('plain',T,KEEP),('name',names,(STEP,))]+([('names',names,KEEP)] if os.environ.get('NAMES') else [])+[(f'mixed{j}',words_mixed(T,j),(STEP,)) for j in range(3)]:
        p=os.path.join(out,'i2_'+k+'.npy')
        if os.path.exists(p): print(k,'was there'); continue
        a=time.time(); I=[e(s) for s in v]; o=sorted(range(len(I)),key=lambda i:len(I[i])); A=np.zeros((len(I),len(steps),c['hidden_size']),np.float32)
        for i in range(0,len(o),8): g=o[i:i+8]; A[g]=batch(m,[I[j] for j in g],steps)
        assert np.isfinite(A).all() and (abs(A).sum((1,2))>0).all(); np.save(p+'.part.npy',A); assert os.path.getsize(p+'.part.npy')>A.nbytes; os.replace(p+'.part.npy',p); print(k,A.shape,'seconds %.0f'%(time.time()-a),flush=True)
def material():
    """fresh situations: not among the 206 used before and no twin of one of them. A question needs a partner: same law, other field, fresh, names without a common stem"""
    import numpy as np, layer1 as L; from match1 import Q,stems
    X,_,_,_,N=L.material(); old={L.norm(q['shown']) for q in Q}; ow=[set(stems(q['shown'])) for q in Q]; S=[x['i'] for x in X if L.norm(x['name']) not in old and not any(len(N[x['i']]&w)*2>=len(N[x['i']]|w)>0 for w in ow)]
    law=np.array([X[i]['law'] for i in S]); F=sorted({x['field'] for x in X}); f=np.array([F.index(X[i]['field']) for i in S]); other=f[:,None]!=f[None]; stem=np.array([[bool(N[a]&N[b]) for b in S] for a in S]); same=(law[:,None]==law[None]); right=same&other&~stem; pool=other&(~same|right); return S,law,f,right,pool
def score(out,fake=None):
    import numpy as np; from match1 import stems; from layer1 import flip; from sklearn.feature_extraction.text import TfidfVectorizer
    S,law,f,right,pool=material(); q=np.where(right.any(1))[0]; laws=np.unique(law[q]); n=len(S); print('fresh situations',n,'| questions',len(q),'| laws',len(laws),'| pool',pool[q].sum(1).min(),'to',pool[q].sum(1).max())
    def found(M,right=right,pool=pool):
        Z=np.where(pool,M,-np.inf)[q]; b=np.where(right[q],Z,-np.inf).max(1); return ((Z>b[:,None]).sum(1)<TOP).astype(float)
    per=lambda h:np.array([h[law[q]==l].mean() for l in laws])
    def sim(A,div=True):
        A=A.astype(np.float64); A=A-A.mean(0); A=A/(A.std(0)+1e-6) if div else A; A=A/np.linalg.norm(A,axis=1,keepdims=True); return A@A.T
    if fake is None:
        g=lambda k:np.load(os.path.join(out,f'i2_{k}.npy'),mmap_mode='r')[S]; T=json.load(open(R+'LAYER1/texts.json')); T=[T[i] for i in S]; P=g('plain'); at=KEEP.index(STEP); V=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform(T); W=(V@V.T).toarray(); mix=[g(f'mixed{j}')[:,0] for j in range(3)]; nm=g('name')[:,0]
    else:
        r=np.random.default_rng(int(fake)); z=r.normal(size=(law.max()+1,30))[law]; D=r.normal(size=(30,400)); st=lambda s:(s*z@D/6+r.normal(size=(n,400)))*np.where(np.arange(400)<3,80,1); P=np.stack([st(.3 if s==0 else .8) for s in KEEP],1); at=KEEP.index(STEP); W=sim(st(.4)); mix=[st(.4) for _ in range(3)]; nm=st(.2)
    W=W+np.random.default_rng(5).random(W.shape)*1e-9; M=sim(P[:,at]); H={'inside, divided':found(M),'shared words':found(W),'word vectors (step 0), divided':found(sim(P[:,0])),'inside, plain cosine':found(sim(P[:,at],False)),'inside, names only, divided':found(sim(nm))}; X=[found(sim(m)) for m in mix]; H['inside, mixed order, divided (mean of 3)']=sum(X)/3
    print('share of questions with a partner among the first five, averaged per law'); [print(f'  {k:42s}{per(h).mean():.3f}') for k,h in H.items()]; print('   the three mixings:',[round(float(per(x).mean()),3) for x in X])
    rng=np.random.default_rng(9); sh=[]
    for _ in range(200):
        l=law.copy()
        for v in np.unique(f): k=np.where(f==v)[0]; l[k]=l[rng.permutation(k)]
        s=l[:,None]==l[None]; o=f[:,None]!=f[None]; rr=s&o; Z=np.where(o,M,-np.inf); ok=rr.any(1); b=np.where(rr,Z,-np.inf).max(1); sh.append(float((((Z>b[:,None]).sum(1)<TOP)[ok]).mean()))
    by=np.mean([1-np.prod([1-TOP/(pool[i].sum()-j) for j in range(right[i].sum())]) for i in q]); print('control: laws dealt anew within each field %.3f (highest of 200 %.3f); by chance about %.3f'%(np.mean(sh),max(sh),by))
    I=sim(P[:,at]); a=P[:,at]-P[:,at].mean(0); b=mix[0]-mix[0].mean(0); a=a/a.std(0); b=b/b.std(0); a/=np.linalg.norm(a,axis=1,keepdims=True); b/=np.linalg.norm(b,axis=1,keepdims=True); c=b@a.T; print('control: a mixed text finds its own text among the first five: %d of %d'%(((c>np.diag(c)[:,None]).sum(1)<TOP).sum(),n))
    d=per(H['inside, divided'])
    for k,o,lim in(('(1) DECIDES: inside against shared words','shared words',.05),('(2) order: as written against mixed','inside, mixed order, divided (mean of 3)',.025),('(3) inner step against word vectors','word vectors (step 0), divided',.025)):
        y=d-per(H[o]); p,u=flip(y),flip(-y); se=y.std(ddof=1)/len(y)**.5; print(f'{k:44s} {y.mean():+.3f} (95% {y.mean()-1.96*se:+.3f} to {y.mean()+1.96*se:+.3f}), laws {(y>0).sum()} to {(y<0).sum()}, p {p:.5f} (limit {lim}) -> {"YES" if p<=lim else "not shown"}; other way p {u:.4f}')
    print('beside, divided, by step:',{s:round(float(per(found(sim(P[:,i]))).mean()),3) for i,s in enumerate(KEEP)}); big=np.bincount(law[q])[laws]; print('beside, laws with at most four questions (%d laws): inside %.3f, words %.3f'%((big<=4).sum(),d[big<=4].mean(),per(H['shared words'])[big<=4].mean()))
if __name__=='__main__': {'states':states,'score':score,'fake':lambda s:score(None,s)}[sys.argv[1]](*sys.argv[2:])

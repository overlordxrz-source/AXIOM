import numpy as np, json
from own import *
A={k:np.load(I+k+'.npy',mmap_mode='r') for k in('bare','plain','name','bare_mixed')}; J=json.load(open(I+'apple.json'))
z=lambda X:(X-X.mean(0))/(X.std(0)+1e-9); g=lambda k,l:z(np.array(A[k][:,l],dtype=float))
def full(X,Y): X=X/np.linalg.norm(X,axis=1,keepdims=True); Y=Y/np.linalg.norm(Y,axis=1,keepdims=True); return X@Y.T
wb,wp=place(tfidf(T['bare']))<=5,place(tfidf(T['plain']))<=5; sh=lambda t:f'{t[0]}-{t[1]} p {t[2]:.4f}'; n=lambda h:int(h[decs].sum())
M=full(g('bare',42),g('bare',42)); own=full(g('bare',42),g('plain',42)); print('divided by spread, step 42: bare text finds its own plain text',int(((own>np.diag(own)[:,None]).sum(1)<5).sum()),'of 206')
rng=np.random.default_rng(1); w=[]
for _ in range(500):
    c=0
    for q in range(N): p=rng.choice(np.flatnonzero(oth[q]&~right[q])); c+=(np.where(oth[q],M[q],-9)>M[q,p]).sum()<5
    w.append(c)
print('wrong partner by lot, 500 draws: average %.1f most %d of 206'%(np.mean(w),max(w)))
top=np.argsort(-np.where(oth,M,-9),1)[:,:5]; c=np.bincount(top.ravel(),minlength=N); print('how often one text is picked: most',c.max(),'| texts never picked',int((c==0).sum()),'| registered cosine: most',np.bincount(np.argsort(-np.where(oth,cos(np.array(A['bare'][:,42],dtype=float)),-9),1)[:,:5].ravel()).max())
# links permuted: partner sides reassigned among links, count found
R=(np.where(oth,M,-9)); obs=n(place(M)<=5); cnt=[]
first=[links[c][0] for c in dec]; second=[links[c][1] for c in dec]
for _ in range(500):
    s=rng.permutation(second); k=0
    for a,b in zip(first,s):
        if oth[a,b]: k+=((R[a]>M[a,b]).sum()<5)+((R[b]>M[b,a]).sum()<5)
    cnt.append(k)
print('observed',obs,'| links reassigned by lot, 500 draws: average %.1f most %d'%(np.mean(cnt),max(cnt)))
h={}
for k in('bare','plain','name','bare_mixed'):
    for l in(0,1,42): h[k,l]=place(cos(g(k,l)))<=5
print('divided by spread, sides of 158:',{f'{k} step {l}':n(v) for (k,l),v in h.items()})
print('step 42 against step 0, both divided, bare',sh(links_test(h['bare',42],h['bare',0])),'| plain',sh(links_test(h['plain',42],h['plain',0])),'| step 0 divided against words, bare',sh(links_test(h['bare',0],wb)),'| step 42 divided against plain cosine',sh(links_test(h['bare',42],place(cos(np.array(A['bare'][:,42],dtype=float)))<=5)))
for v in('sentence','context'):
    for k,wk in(('bare',wb),('plain',wp)):
        X=np.array(J[v][k]); a=place(cos(z(X)))<=5; print('macOS',v,k,'plain cosine',n(place(cos(X))<=5),'divided',n(a),'against words',sh(links_test(a,wk)),'| step 42 divided against it',sh(links_test(h[k,42],a)))
def tfm(L):
    from sklearn.feature_extraction.text import TfidfVectorizer
    return TfidfVectorizer(analyzer=words,sublinear_tf=True).fit_transform(L).toarray()
for k,wk in(('bare',wb),('plain',wp)):
    X=tfm(T[k]); c=place(cos(X))<=5; d=place(cos(z(X)))<=5; print('words',k,'as registered',n(wk),'centred',n(c),'divided by spread',n(d),'| step 42 divided against divided words',sh(links_test(h[k,42],d)),'against centred words',sh(links_test(h[k,42],c)))
dv=np.array(devs); print('the 48 choice sides: words',int(wb[dv].sum()),'inside plain cosine',int((place(cos(np.array(A['bare'][:,42],dtype=float)))<=5)[dv].sum()),'inside divided',int(h['bare',42][dv].sum()))
fn=np.zeros(N,bool); fn[json.load(open(P+'MATCH1/found_names.json'))]=1; fb=np.zeros(N,bool); fb[json.load(open(P+'MATCH1/found.json'))['reader bare']]=1
print('inside divided, bare',n(h['bare',42]),'reader names',n(fn),'reader bare',n(fb),'| reader names against inside',sh(links_test(fn,h['bare',42])),'| reader bare against inside',sh(links_test(fb,h['bare',42])))
b=np.array([sum(int(h['bare',42][i])-int(wb[i]) for i in links[c]) for c in dec]); t=b[rng.integers(0,79,(20000,79))].sum(1)/1.58; print('divided minus words: %.1f points, 95%% %.1f to %.1f'%(b.sum()/1.58,*np.percentile(t,[2.5,97.5])))

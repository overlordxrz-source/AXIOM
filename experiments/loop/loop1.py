"""LOOP1: find a far relative, throw out false ones, solve with it.  Rules: research/preregistrations/LOOP1.md
share O4 O5 OLD: how often is a true relative among the first five (only the total is printed)"""
import json,os,sys,random; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,'..','inner'),os.path.join(H,'..','known'),os.path.join(H,'..','layer')]
import inner2 as I; R=I.R; F=R+'LOOP1/'; F4=R+'INNER4/'; F5=R+'INNER5/'; K=I.KEEP.index(29)
def table():
    """one row per situation of INNER4's merged laws"""
    M=json.load(open(F4+'merged.json'))['laws']; U=[x['id'] for x in json.load(open(F4+'union.json'))]; return M,[dict(law=k,field=s['field'],name=s['name'],id=s['id'],at=U.index(s['id'])) for k,l in enumerate(M) for s in l['situations']]
def orders(o4,o5,old):
    """for every situation as a problem: candidates (other fields) in the order of step 29, of shared words; true relatives. Same rules as INNER5"""
    import numpy as np; from match1 import stems; from sklearn.feature_extraction.text import TfidfVectorizer
    M,X=table(); at=[x['at'] for x in X]; law=np.array([x['law'] for x in X]); fld=np.array([x['field'] for x in X]); N=[set(stems(x['name'])) for x in X]; T=[json.load(open(F4+'texts.json'))[i] for i in at]; Q=[json.load(open(F5+'questions.json'))[i] for i in at]
    sd=np.load(old+'/i2_plain.npy',mmap_mode='r')[I.material()[0]].astype(float).std(0)[K]+1e-6; L=np.load(o4+'/i3_plain.npy')[at,K].astype(float); A=np.load(o5+'/i5_questions.npy')[at,K].astype(float); z=lambda B:(lambda b:b/np.linalg.norm(b,axis=1,keepdims=True))((B-B.mean(0))/sd)
    V=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit(T+Q); S={'step 29':z(A)@z(L).T,'words':(V.transform(Q)@V.transform(T).T).toarray()}
    other=fld[:,None]!=fld[None]; stem=np.array([[bool(a&b) for b in N] for a in N]); same=law[:,None]==law[None]; right=same&other&~stem; pool=other&(~same|right)
    return M,X,right,pool,{k:[[int(j) for j in np.argsort(-s[i],kind='stable') if pool[i,j]] for i in range(len(X))] for k,s in S.items()}
def share(*a):
    import numpy as np; M,X,right,pool,O=orders(*a); q=[i for i in range(len(X)) if right[i].any()]; laws=sorted({X[i]['law'] for i in q}); per=lambda h:np.mean([np.mean([h[i] for i in q if X[i]['law']==l]) for l in laws])
    print('questions',len(q),'laws',len(laws))
    for k,o in O.items():
        for n in(1,3,5,10): print(k,'true relative among the first',n,'%.2f'%per({i:float(right[i][o[i][:n]].any()) for i in q}))
    g=np.random.default_rng(0)
    for n in(1,3,5,10): print('blind, first',n,'%.2f'%per({i:np.mean([right[i][g.permutation(np.where(pool[i])[0])[:n]].any() for _ in range(300)]) for i in q}))
def draw():
    """one situation per law by lot, blind to its place in any order; not among INNER5's marked texts; needs a far relative"""
    from match1 import stems; M,X=table(); r=random.Random(20261227); bad=set(json.load(open(F5+'told.json'))); Q=json.load(open(F5+'questions.json')); N=[set(stems(x['name'])) for x in X]; W=[]
    for l in range(len(M)):
        c=[i for i,x in enumerate(X) if x['law']==l and x['at'] not in bad and any(y['law']==l and y['field']!=x['field'] and not N[i]&N[j] for j,y in enumerate(X))]
        if c: i=r.choice(c); W.append(dict(n=l+1,row=i,field=X[i]['field'],situation=X[i]['name'],description=Q[X[i]['at']],rule=M[l]['rule']))
    r.shuffle(W); json.dump(W,open(F+'drawn.json','w'),ensure_ascii=False,indent=1)
    for k in(0,1): json.dump([{a:w[a] for a in('n','field','situation','description','rule')} for w in W[k::2]],open(F+f'write_{k+1}.json','w'),ensure_ascii=False,indent=1)
    print(len(W),'situations')
if __name__=='__main__': globals()[sys.argv[1]](*sys.argv[2:])

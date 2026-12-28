"""One-to-one matching of far notes. No case IDs, version numbers or topic labels in the features."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linear_sum_assignment
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize

source=Path('results/HOLE1')
def load(name):
    return json.loads((source/(name+'.json')).read_text())

far=load('far')
story=load('stories')
keys=[(x['kind'],x['version']) for x in far]
near={(x['kind'],x['version']):x['text'] for x in load('notes')}
texts=np.array([[near[k] for k in keys],
                [f"{story[k]['story']} {story[k]['rules'][v]} {story[k]['later']}" for k,v in keys],
                [x['text'] for x in far]])
states=np.load('results/BRIDGE29/source/three1.npy').reshape(3,38,4,-1).astype(float)
topics=np.array([k for k,v in keys])
groups=sorted(set(topics))
assert len(groups)==12 and len(set(keys))==38 and np.isfinite(states).all()
folds=np.array([groups.index(k)%3 for k in topics])
rng=np.random.default_rng(29)

def z(m):
    return (m-m.mean())/max(1e-10,m.std())

def matrix(rows,cols,view):
    # All transformations are label-free within a single retrieved batch.
    n=len(rows)
    scores=[]
    for opts in [dict(analyzer='word',ngram_range=(1,2),stop_words='english'),
                 dict(analyzer='char_wb',ngram_range=(3,5))]:
        a=TfidfVectorizer(**opts).fit_transform(np.r_[texts[view,rows],texts[2,cols]])
        scores.append((a[:n]@a[n:].T).toarray())
    for i in range(4):
        a,b=states[view,rows,i],states[2,cols,i]
        a=a-a.mean(0); b=b-b.mean(0)
        sd=np.vstack([a,b]).std(0)+1e-6
        scores.append(normalize(a/sd)@normalize(b/sd).T)
    return np.stack([z(m) for m in scores],axis=-1)

def features(X):
    return np.concatenate([X,X-X.mean(1,keepdims=True),X-X.mean(0,keepdims=True)],axis=2)

def assignment(scores):
    return linear_sum_assignment(scores,maximize=True)[1]

def fit(Xs,answers):
    diffs=[]
    for X,correct in zip(Xs,answers):
        r,c=np.where(np.arange(len(X))[None,:]!=correct[:,None])
        diffs.append(X[r,correct[r]]-X[r,c])
    d=np.concatenate(diffs)
    return np.linalg.solve(d.T@d/len(d)+.1*np.eye(d.shape[1]),d.mean(0))

def batch(rows):
    cols=rng.permutation(rows)
    gold=np.array([np.flatnonzero(cols==i)[0] for i in rows])
    assert np.array_equal(cols[gold],rows)
    return rows,cols,gold,[matrix(rows,cols,v) for v in range(2)]

def fixed(X):
    return dict(word=X[:,:,0],char=X[:,:,1],lex=X[:,:,:2].mean(2),
                layer0=X[:,:,2],layer29=X[:,:,5],fusion=X[:,:,[0,1,5]].mean(2))

def observe(summary,b,learned=None):
    rows,cols,gold,xs=b
    for v,X in enumerate(xs):
        scores=fixed(X)
        if learned:
            for name,(indices,w) in learned.items():
                scores[name]=features(X[:,:,indices])@w
        for name,S in scores.items():
            entry=summary.setdefault(name,np.full((2,2,38),-1,dtype=int))
            for j,selected in enumerate((S.argmax(1),assignment(S))):
                entry[v,j,rows]=cols[selected]

def summarize(summary):
    means={}
    print("method independent(A B mean) joint(A B mean) delta")
    for name,p in summary.items():
        assert (p>=0).all()
        hits=p==np.arange(38)
        per=np.stack([hits[:,:,topics==k].mean(2) for k in groups],axis=-1)
        m=per.mean(2)
        means[name]=m
        print(name,*[round(x,4) for a in m.T for x in [*a,a.mean()]],round(m[:,1].mean()-m[:,0].mean(),4))
    return means

def evaluate():
    batches=[batch(np.flatnonzero(folds==f)) for f in range(3)]
    result={}
    for i,b in enumerate(batches):
        rr,cc,gold,_=b
        anchor=np.eye(len(rr))[np.argsort(gold)].T
        assert np.array_equal(assignment(anchor),gold)
        assert not np.any(assignment(np.roll(anchor,1,axis=1))==gold)
        train=[other for j,other in enumerate(batches) if j!=i]
        assert all(not set(topics[rr]) & set(topics[t[0]]) for t in train)
        learned={}
        for name,ids in [('learned',list(range(6))),('lexlearn',[0,1]),('hiddenlearn',[2,3,4,5]),('wrong',list(range(6)))]:
            parts=[]; labels=[]
            for rows,cols,key,xs in train:
                y=key.copy()
                if name=='wrong':
                    for topic in sorted(set(topics[rows])):
                        idx=np.flatnonzero(topics[rows]==topic)
                        y[idx]=np.roll(key[idx],1)
                    assert not (y==key).any()
                for X in xs:
                    parts.append(features(X[:,:,ids]))
                    labels.append(y)
            learned[name]=(ids,fit(parts,labels))
        observe(result,b,learned)
    print("HELD BATCHES")
    m=summarize(result)
    d=m['fusion'][:,1]-m['fusion'][:,0]
    print('joint gate',bool(d.mean()>=.05 and min(d)>0))
    rival=max([*fixed(batches[0][3][0]),'lexlearn'],key=lambda x:m[x][:,1].mean())
    d=m['learned'][:,1]-m[rival][:,1]
    print('learn gate',rival,bool(d.mean()>=.05 and min(d)>0))
    full={}
    observe(full,batch(np.arange(38)))
    print("ALL 38")
    summarize(full)
    return {'held':result,'all':full}

if __name__=='__main__':
    data=evaluate()
    path=Path('results/BRIDGE29/matches.json')
    with path.open('x') as out:
        json.dump(data,out,default=lambda v:v.tolist())

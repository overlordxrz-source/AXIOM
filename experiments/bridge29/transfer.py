"""Cross-corpus retrieval. Run from repository root."""
import numpy as np
from pathlib import Path
import json,re
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS,TfidfVectorizer
from match import batch,fit,features,topics,folds

def train(wrong):
    parts=[]; labels=[]
    for f in range(3):
        rows,cols,y,xs=batch(np.flatnonzero(folds==f))
        if wrong:
            for topic in set(topics[rows]):
                a=topics[rows]==topic
                y[a]=np.roll(y[a],1)
            assert not (cols[y]==rows).any()
        for X in xs:
            parts.append(features(X[:,:,2:]))
            labels.append(y)
    return fit(parts,labels)

def stems(t):
    return [re.sub(r'(ations?|ings?|ed|es|s|ly|al|ity)$','',w) if len(w)>5 else re.sub('s$','',w)
            for w in re.findall('[a-z]{3,}',t.lower()) if w not in ENGLISH_STOP_WORDS]
def read(n):
    return json.loads((Path('results')/n).read_text())
def mean(x,ids):
    return np.mean([x[ids==k].mean() for k in np.unique(ids)])
def report(M,mask,right,idx,law):
    best=np.where(right,M,-np.inf).max(1)
    delta=M-best[:,None]
    ties=np.abs(delta)<1e-12
    before=((delta>=1e-12)&mask).sum(1)
    pos=(ties&right).sum(1)
    neg=(ties&mask&~right).sum(1)
    ranks=1+before+neg/(1+pos)
    top=(before==0)*pos/np.maximum(1,pos+neg)
    agg=lambda x:mean(x[idx],law[idx])
    return np.array([agg(ranks),np.exp(agg(np.log(ranks))),agg(top)])
def adjust(s,pool):
    top=np.sort(np.where(pool,s,-np.inf),axis=0)[-10:]
    assert np.isfinite(top).all()
    return s-.5*top.mean(0)
if __name__=='__main__':
    data=np.load('results/FARORDER/scores.npz')
    M=data['batch']; prior=data['prior']; at=data['at']
    meta=[(i,x) for i,grp in enumerate(read('INNER4/merged.json')['laws']) for x in grp['situations']]
    law=np.array([i for i,x in meta]); field=np.array([x['field'] for i,x in meta])
    names=[set(stems(x['name'])) for i,x in meta]
    other=field[:,None]!=field[None,:]
    diff=np.array([[not(a&b) for b in names] for a in names])
    pool=other&diff
    same=law[:,None]==law
    right=pool&same
    eligible=right.any(1)&~np.isin(at,read('INNER5/told.json'))
    strict=eligible&data['low']
    assert (eligible.sum(),strict.sum())==(206,110)
    Q,L=([texts[i] for i in at] for texts in (read('INNER5/questions.json'),read('INNER4/texts.json')))
    v=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit(Q+L)
    word=(v.transform(Q)@v.transform(L).T).toarray()
    for ix,target in [(eligible,6.6),(strict,9.4)]:
        check=report(prior,other&(~same|diff),right,ix,law)
        print('archive',ix.sum(),check.round(4))
        assert abs(check[0]-target)<.1
    assert np.allclose(report(right.astype(float),pool,right,eligible,law),1)
    assert report(-right.astype(float),pool,right,eligible,law)[0]>100
    learned=features(M)@train(False)
    wrong=features(M)@train(True)
    fixed={'prior29':prior,'batch29':M[:,:,3],'step8':M[:,:,1],'mean4':M.mean(2),'words':word}
    arms=dict(**fixed,learned=learned,wrong=wrong,
              discount29=adjust(prior,pool),discountLearn=adjust(learned,pool),
              shuffle=prior[np.random.default_rng(29).permutation(len(prior))])
    scores={}
    print('mean tries, geometric tries, top one | all then strict')
    for key,s in arms.items():
        scores[key]=np.array([report(s,pool,right,ix,law) for ix in [eligible,strict]])
        print(key,*scores[key].ravel().round(5))
    ref=min(fixed,key=lambda k:scores[k][1,1])
    ratios=scores['learned'][:,1]/scores[ref][:,1]
    print('reference',ref,'ratios',ratios,'gate',bool(ratios[1]<=.90 and ratios[0]<1 and (scores['learned'][:,1]<scores['wrong'][:,1]).all()))

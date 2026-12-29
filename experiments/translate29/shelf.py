"""Simulate a single scored job per possible break. All scores from pre-existing data."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'bridge29'))
import numpy as np
from transfer import stems,read,TfidfVectorizer
from scipy.optimize import linear_sum_assignment
from scipy.sparse.csgraph import minimum_spanning_tree

def plan(score,force_assignment):
    n=len(score)
    # Force assignment by making its disjoint edges first in Kruskal's order.
    weight=score-score.min()+1
    if force_assignment:
        weight[linear_sum_assignment(score,maximize=True)]+=weight.max()
    a=np.zeros((2*n,2*n))
    a[:n,n:]=-weight
    tree=minimum_spanning_tree(a).toarray()[:n,n:]!=0
    assert tree.sum()==2*n-1
    if force_assignment:
        assert tree[linear_sum_assignment(score,maximize=True)].all()
    return tree

def job(n,truth,getrow):
    left=list(range(n-1))
    order=left+list(range(n,2*n))+[n-1]
    out=set()
    cost=work=0
    while order:
        if len(order)==1 and len(out)<=1:
            if len(out)==1:
                out.add(order.pop())
            break
        i=order.pop(0)
        cost+=1
        if i in truth:
            out.add(i)
            if len(out)==1 and i<n-1:
                guess=n+int(getrow(i).argmax())
                work+=n
                order.remove(guess)
                order.append(guess)
    assert out==truth
    return cost-(2*n-1),work

def evaluate(score,gold):
    r=len(gold)
    bills=np.array([job(r,{i,r+j},score.__getitem__) for i,j in enumerate(gold)])
    extra,work=bills.mean(0)
    assert work==r-1 and round(r*extra)==sum(score[:-1].argmax(1)!=gold[:-1])
    return extra

def catalogue(seed):
    rng=np.random.default_rng(seed)
    q=[]; l=[]
    for group in np.unique(labels[low]):
        i=rng.choice(np.flatnonzero(low&(labels==group)))
        j=rng.choice(np.flatnonzero((labels==group)&allowed[i]))
        q.append(i)
        l.append(j)
    q=rng.permutation(q); l=rng.permutation(l)
    n=len(q)
    assert n==42 and len(set(q)|set(l))==2*n
    right=labels[q,None]==labels[l]
    assert np.all(right.sum(1)==1) and np.all(right.sum(0)==1)
    gold=right.argmax(1)
    idx=np.ix_(q,l)
    score=prior[idx]
    vec=TfidfVectorizer(analyzer=stems,sublinear_tf=True)
    lib=vec.fit_transform([L[at[i]] for i in l])
    word=(vec.transform([Q[at[i]] for i in q])@lib.T).toarray()
    graph=within[np.ix_(l,l)]
    np.fill_diagonal(graph,-np.inf)
    near=np.argsort(-graph,axis=1)[:,:3]
    assert np.all(near!=np.arange(n)[:,None])
    smooth=(score+score[:,near].mean(2))/2
    scramble=np.random.default_rng(1000+seed).permutation(n)
    methods=dict(prior=score,word=word,zero=batch[idx][:,:,0],blend=batch[idx].mean(2),
                 smooth=smooth,shuffled=score[:,scramble],oracle=right)
    result={k:evaluate(v,gold) for k,v in methods.items()}
    for mode,name in [(False,'tree'),(True,'assign')]:
        result[name]=1-(plan(score,mode)&right).sum()/n
    return result

if __name__=='__main__':
    data=np.load('results/FARORDER/scores.npz')
    meta=[(i,x) for i,grp in enumerate(read('INNER4/merged.json')['laws']) for x in grp['situations']]
    labels=np.array([i for i,x in meta]); field=np.array([x['field'] for i,x in meta])
    names=[set(stems(x['name'])) for i,x in meta]
    allowed=(field[:,None]!=field[None,:])&np.array([[not(a&b) for b in names] for a in names])
    at=data['at']; Q=read('INNER5/questions.json'); L=read('INNER4/texts.json')
    prior=data['prior']; batch=data['batch']; low=data['low']
    within=np.load('results/FOLLOWLINK/library.npy')
    assert low.sum()==110
    runs=[]
    for seed in range(129,149):
        d=catalogue(seed)
        if not runs: print('seed and final checks saved of 42:',*d)
        print(seed,*[round((1-v)*42) for v in d.values()])
        runs.append(d)
    means={k:np.array([d[k] for d in runs]) for k in d}
    assert max(means['oracle'])==0 and means['shuffled'].mean()>=.5
    blind=(41/42)**2
    print('unaided excess',round(blind,6))
    print('method success | scores | priced excess | price ceiling vs unaided')
    for k,v in means.items():
        scores=42**2 if k in ['tree','assign'] else 41
        m=v.mean()
        print(k,round(1-m,6),scores,round(m+.001*scores,6),round((blind-m)/scores,7))
    p=means['prior']+.041
    rivals=[means[k]+.041 for k in ('word','zero','blend')]+[np.full_like(p,blind)]
    gaps=np.array(rivals)-p
    wins=sum((gaps>0).all(0))
    print('wins',wins,'gaps',gaps.mean(1).round(5),'gate',bool(wins>=16 and min(gaps.mean(1))>=.1))
    for k in ('tree','assign'):
        gap=p.mean()-means[k].mean()
        print(k,'reuse beats uncached local above',round(1.764/gap,4) if gap>0 else 'never')

"""Use paid confirmations to change priority. No gold-label access in scoring."""
import numpy as np
from transfer import read, stems, adjust, TfidfVectorizer

def standardized(score,pool):
    a=adjust(score,pool)
    return (a-a[pool].mean())/a[pool].std()

def policy(base,pool,ask,support=None):
    n,m=pool.shape
    rep=np.arange(n+m)
    no=np.zeros((n+m,n+m),bool)
    score=np.where(pool,base,-np.inf)
    paid=[]
    while True:
        candidates=np.flatnonzero(np.isfinite(score))
        if not len(candidates):
            break
        for e in candidates[np.argsort(-score.ravel()[candidates],kind='stable')]:
            i,j=divmod(int(e),m)
            a,b=rep[i],rep[n+j]
            score[i,j]=-np.inf
            if a==b or no[a,b]:
                continue
            yes=ask(i,j)
            paid.append((i,j,yes))
            if not yes:
                no[a,b]=no[b,a]=True
                continue
            rep[rep==b]=a
            no[a]|=no[b]
            no[:,a]=no[a]
            if support is not None:
                rows=np.flatnonzero(rep[:n]==a)
                boost=support[rep[n:]==a].max(0)
                score[rows]=np.where(np.isfinite(score[rows]),np.maximum(score[rows],boost),-np.inf)
                break
    a,b=rep[:n,None],rep[None,n:]
    assert ((a==b)|no[a,b]|~pool).all()
    return paid,a==b

def evaluate(seed,expected):
    rng=np.random.default_rng(seed)
    q=rng.permutation(np.flatnonzero(data['low']))[:55]
    lib=rng.permutation(np.setdiff1d(np.arange(210),q))
    r=np.ix_(q,lib)
    pool=allowed[r]
    base=standardized(data['prior'][r],pool)
    other=~np.eye(len(lib),dtype=bool)
    support=standardized(library[np.ix_(lib,lib)],other)
    lex=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit_transform([L[at[i]] for i in lib])
    word=standardized((lex@lex.T).toarray(),other)
    p=np.random.default_rng(1000+seed).permutation(len(lib))
    guessed=np.where(pool,base,-np.inf).argmax(1)
    # A guessed seed remains a candidate itself, including its self-similarity.
    fixed=np.maximum(base,support[guessed])
    methods=dict(plain=(base,None),guessed=(fixed,None),shuffled=(base,support[np.ix_(p,p)]),
                 word=(base,word),confirmed=(base,support))
    truth=law[q,None]==law[lib]
    counts={}
    for name,(score,feedback) in methods.items():
        paid,pred=policy(score,pool,lambda i,j:truth[i,j],feedback)
        assert np.array_equal(pred[pool],truth[pool])
        assert len(paid)>=expected['ideal']
        if feedback is None:
            vals=[score[i,j] for i,j,_ in paid]
            assert all(a>=b for a,b in zip(vals,vals[1:]))
            assert vals[0]==score[pool].max()
        counts[name]=len(paid)
    assert counts['plain']==expected['discount']
    return dict(floor=expected['ideal'],**counts)

if __name__=='__main__':
    data=np.load('results/FARORDER/scores.npz')
    meta=[(i,x) for i,grp in enumerate(read('INNER4/merged.json')['laws']) for x in grp['situations']]
    law=np.array([i for i,x in meta]); field=np.array([x['field'] for i,x in meta])
    names=[set(stems(x['name'])) for i,x in meta]
    allowed=(field[:,None]!=field[None,:])&np.array([[not(a&b) for b in names] for a in names])
    at=data['at']; L=read('INNER4/texts.json')
    library=np.load('results/FOLLOWLINK/library.npy')
    log=np.genfromtxt('results/LINKBILL/bill.log',names=True,max_rows=20,dtype=int)
    runs=[]
    for row in log:
        d=evaluate(int(row['seed']),row)
        if not runs: print('seed',*d)
        print(row['seed'],*d.values())
        runs.append(d)
    s={k:np.array([d[k] for d in runs]) for k in d}
    for k in d:
        print(k,'mean',s[k].mean(),'excess',(s[k]-s['floor']).mean())
    rivals=list(d)[1:-1]
    g=s['confirmed']
    wins=sum(np.logical_and.reduce([g<s[k] for k in rivals]))
    print('wins',wins,'gate',bool(wins>=16 and all(g.mean()<=.95*s[k].mean() for k in rivals)))

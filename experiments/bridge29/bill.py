"""LINKBILL. Only run() may inspect labels during search, once per paid check."""
import numpy as np
from scipy.sparse.csgraph import connected_components
from transfer import read, stems, adjust, TfidfVectorizer

def certificate(n, edges, gold):
    a=np.zeros((n,n),dtype=bool)
    for (i,j),yes in zip(edges,gold):
        if yes:
            a[i,j]=True
    c,p=connected_components(a,directed=False)
    pairs={tuple(sorted((p[i],p[j]))) for (i,j),yes in zip(edges,gold) if not yes}
    return n-c,len(pairs)

def run(n,edges,order,oracle):
    rep=list(range(n))
    unequal=[set() for _ in rep]
    paid=[]
    for e in order:
        i,j=edges[e]
        a,b=rep[i],rep[j]
        if a==b or b in unequal[a]:
            continue
        yes=oracle(e)
        paid.append((i,j,yes))
        if yes:
            rep=[a if x==b else x for x in rep]
            unequal[a].update(unequal[b])
            for t in unequal[b]:
                unequal[t].remove(b)
                unequal[t].add(a)
            unequal[b].clear()
        else:
            unequal[a].add(b)
            unequal[b].add(a)
    for i,j in edges:
        assert rep[i]==rep[j] or rep[j] in unequal[rep[i]]
    return paid

def test(edges,n,gold,orders):
    pos,neg=certificate(n,edges,gold)
    out={}
    for name,order in orders.items():
        paid=run(n,edges,order,gold.__getitem__)
        # Independent reconstruction from the bill alone.
        m=np.zeros((n,n),bool)
        for i,j,yes in paid:
            m[i,j]=yes
        _,p=connected_components(m,directed=False)
        assert sum(y for i,j,y in paid)==pos
        no={tuple(sorted((p[i],p[j]))) for i,j,y in paid if not y}
        assert len(no)==neg
        assert all((p[i]==p[j])==y and (y or tuple(sorted((p[i],p[j]))) in no)
                   for (i,j),y in zip(edges,gold))
        out[name]=len(paid)
    assert out['ideal']==pos+neg and out['reverse']==pos+sum(~gold)
    return out

def trial(seed):
    rng=np.random.default_rng(seed)
    q=rng.permutation(np.flatnonzero(data['low']))[:55]
    lib=rng.permutation(np.setdiff1d(np.arange(210),q))
    assert len(set(q)|set(lib))==210 and len(q)==55
    r=np.ix_(q,lib)
    pool=allowed[r]
    u,v=np.where(pool)
    edges=list(zip(u.tolist(),(v+len(q)).tolist()))
    x=[Q[at[i]] for i in q]
    y=[L[at[i]] for i in lib]
    lex=TfidfVectorizer(analyzer=stems,sublinear_tf=True).fit(x+y)
    word=(lex.transform(x)@lex.transform(y).T).toarray()
    score=data['prior'][r]
    desc=lambda x:np.argsort(-x[pool],kind='stable')
    orders=dict(global29=desc(score),row29=np.lexsort((-score[pool],u)),
                discount=desc(adjust(score,pool)),word=desc(word),
                step0=desc(data['batch'][:,:,0][r]),random=rng.permutation(len(u)))
    truth=law[q[u]]==law[lib[v]]
    orders.update(ideal=np.argsort(~truth),reverse=np.argsort(truth))
    bill=test(edges,210,truth,orders)
    assert bill['reverse']>bill['ideal']
    return dict(edges=len(u),empty=sum(~(pool & (law[q,None]==law[lib])).any(1)),**bill)

if __name__=='__main__':
    toy=test([(0,2),(0,3),(1,2),(1,3)],4,np.array([True,False,True,False]),
             dict(ideal=[0,2,1,3],reverse=[1,3,0,2]))
    assert toy==dict(ideal=3,reverse=4)
    data=np.load('results/FARORDER/scores.npz')
    meta=[(i,x) for i,grp in enumerate(read('INNER4/merged.json')['laws']) for x in grp['situations']]
    law=np.array([i for i,x in meta]); field=np.array([x['field'] for i,x in meta])
    names=[set(stems(x['name'])) for i,x in meta]
    allowed=(field[:,None]!=field[None,:])&np.array([[not(a&b) for b in names] for a in names])
    at=data['at']; Q=read('INNER5/questions.json'); L=read('INNER4/texts.json')
    assert data['low'].sum()==110 and len(set(at))==210
    runs=[]
    for seed in range(29,49):
        d=trial(seed)
        if not runs: print('seed',*d)
        print(seed,*d.values())
        runs.append(d)
    s={k:np.array([d[k] for d in runs]) for k in d}
    for k in list(d)[2:]:
        print(k,'mean',s[k].mean(),'vs floor',round(s[k].mean()/s['ideal'].mean(),5))
    g=s['global29']
    rivals=['word','step0','random']
    wins=sum(np.logical_and.reduce([g<s[k] for k in rivals]))
    print('wins',wins,'gate',bool(wins>=16 and all(g.mean()<=.85*s[k].mean() for k in rivals)),
          'row gate',bool(g.mean()<=.95*s['row29'].mean()))

"""Sensitivity of the batch result to label-free candidate discounts."""
from match import np, topics, groups, batch, folds, fixed, assignment, json, Path

saved=json.loads(Path('results/BRIDGE29/matches.json').read_text())
for tag,batches in [('held',[batch(np.flatnonzero(folds==i)) for i in range(3)]),('all',[batch(np.arange(38))])]:
    for key in ['fusion','layer29']:
        hits=np.full((2,6,38),np.nan)
        for rows,cols,y,xs in batches:
            n=len(rows)
            i=np.arange(n)
            for view,X in enumerate(xs):
                S=fixed(X)[key]
                opt=assignment(S)
                assert np.array_equal(cols[opt],np.array(saved[tag][key][view][1])[rows])
                assert np.array_equal(cols[S.argmax(1)],np.array(saved[tag][key][view][0])[rows])
                hits[view,5,rows]=opt==y
                other=np.where(np.eye(n,dtype=bool)[:,:,None],-np.inf,S[None,:,:]).max(1)
                for k,offset in enumerate([0,S.mean(0),.5*np.sort(S,axis=0)[-10:].mean(0),.5*S.max(0),.5*other]):
                    a=S-offset
                    if k<4:
                        assert abs(S[i,assignment(a)].sum()-S[i,opt].sum())<1.e-10
                    top=a.max(1,keepdims=True)-a<=1.e-12
                    hits[view,k,rows]=top[i,y]/top.sum(1)
        assert np.isfinite(hits).all()
        m=np.mean([hits[:,:,topics==t].mean(2) for t in groups],axis=0)
        print(tag,key,'A B mean')
        for name,s in zip(['raw','center','top10','best','other','joint'],m.T):
            print(name,*s.round(6),round(s.mean(),6))
        diff=m[:,-1]-m[:,m[:,:-1].mean(0).argmax()]
        print('gap',round(diff.mean(),6),'passes',bool(diff.mean()>=.05 and min(diff)>0))

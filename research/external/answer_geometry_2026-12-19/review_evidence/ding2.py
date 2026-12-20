import numpy as np,ding,an
A=np.load('ding.npy');ck=np.load(an.W0/'arithmetic_1000.npz')['ck'].tolist();fb=A[:,:,15];no=8
t=[]
for s in range(40):
    q=(fb[s]>=.5).argmax();t.append(ck[q-1]+(ck[q]-ck[q-1])*(.5-fb[s,q-1])/(fb[s,q]-fb[s,q-1]))
t=np.array(t);print('time to 50% with feedback',t.mean().round(1),'sd',t.std().round(1),t.min().round(1),t.max().round(1))
rng=np.random.default_rng(4);SP=[rng.permutation(40) for _ in range(50)]
plant=(t-t.mean())/t.std()+rng.normal(size=40)
for c in (10,15,20,25,30):
    q=ck.index(c);X=A[:,q,:14];S=dict(output=X[:,:no],hidden=X[:,no:],both=X,both_plus_planted=np.c_[X,plant],pc1_only=X[:,[8]],trainloss_only=X[:,[6]],one_only=X[:,[4]]);out={}
    for k,Z in S.items():
        out[k]=np.array([1-((t[P[20:]]-ding.fit(Z[P[:20]],t[P[:20]],Z[P[20:]]))**2).sum()/((t[P[20:]]-t[P[:20]].mean())**2).sum() for P in SP])
    print(c,{k:np.median(v).round(3) for k,v in out.items()},'both>output share',(out['both']>out['output']).mean(),'planted>both',(out['both_plus_planted']>out['both']).mean())

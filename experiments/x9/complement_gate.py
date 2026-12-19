"""POST HOC, after the linear fusion came out null: could a combiner that learns WHEN to trust the net do better? Boosted trees on
all margins (scaled per task), antisymmetrised by adding each question reversed, cross-fitted over rules (two halves). 16 and 64 answers.
Forecast (.15): adding the net gains >= 0.5 points at 16 answers in all 3 seeds. Positive control: adding the full vote."""
import numpy as np; from sklearn.ensemble import HistGradientBoostingClassifier as H
import sys; sys.path.insert(0,'experiments/x9'); import complement as K
for ci,c in ((1,16),(2,64)):
    o={}
    for s in (0,1,2):
        r=np.load(f'results/X9/complement_{s}.npz'); g=r['K']=='grammar'; M=r['M'][g][:,ci].astype(float); Y=r['Y'][g]; h=np.arange(len(Y))%2
        for n,use in (('base',['logs','expert','pool']),('net',['logs','expert','pool','net']),('untrained',['logs','expert','pool','untrained']),('full',['logs','expert','pool','full'])):
            m=M[:,[K.ARMS.index(u) for u in use]]; X=np.moveaxis(m/(np.sqrt((m**2).mean(-1,keepdims=True))+1e-9),1,-1); a=[]
            for k in (0,1):
                A,y=X[h!=k].reshape(-1,len(use)),Y[h!=k].ravel(); f=H(max_iter=150,learning_rate=.05,max_leaf_nodes=15,min_samples_leaf=100,random_state=0).fit(np.r_[A,-A],np.r_[y,~y]); B=X[h==k].reshape(-1,len(use)); p=f.predict_proba(B)[:,1]-f.predict_proba(-B)[:,1]; a.append(np.mean(np.where(p==0,.5,(p>0)==Y[h==k].ravel())))
            o.setdefault(n,[]).append(100*np.mean(a))
    print(c,'answers: base',np.round(o['base'],2),*[f'| adding {n}: {np.mean(np.subtract(o[n],o["base"])):+.2f} per seed {np.round(np.subtract(o[n],o["base"]),2)}' for n in ('net','untrained','full')])

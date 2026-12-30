# own learner, fixed before any look: ExtraTrees, 40 trees, leaf 40, half the features, seed 5
import sys; exec(open('/private/tmp/claude-501/s/723110316957/scratchpad/tables/tw/rev2/common.py').read())
import time; t0=time.time(); world,name,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
T=L if world=='real' else Z[:,10:].mean(1); Y=T-T.mean(1,keepdims=True); zn=z[:,:n].mean(1)
X={'tries':zn,'both':np.c_[B,zn],'mixed':np.c_[B[shuf],zn]}[name].astype(np.float32);P=np.zeros_like(Y)
for f in fields:
    te,tr=g==f,g!=f
    P[te]=ExtraTreesRegressor(n_estimators=40,min_samples_leaf=40,max_features=0.5,random_state=5,n_jobs=1).fit(X[tr],Y[tr],sample_weight=w[tr]).predict(X[te])
np.save(R+f'et_{world}_{name}{n}.npy',np.bincount(Q['t'],T[N,P.argmin(1)],minlength=M)/per);print(world,name,n,round(time.time()-t0,1),flush=True)

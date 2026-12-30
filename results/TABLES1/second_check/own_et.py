import sys, time, pickle, numpy as np, warnings
warnings.filterwarnings('ignore'); sys.dont_write_bytecode = True
ROOT='/private/tmp/claude-501/s/723110316957/scratchpad/tables/'
sys.path.insert(0,'/Users/overlord/Projects/AXIOM-claude/experiments/TABLES1')
import os; os.chdir(ROOT)
from load import load
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.linear_model import Ridge
FILES={'A':'freshc0.pkl,freshc1.pkl','B':'widec0.pkl,widec1.pkl','C':'secondscored.pkl'}
sl, mode, learner = sys.argv[1], sys.argv[2], sys.argv[3]; t0=time.time()
meta,Q,G=load(FILES[sl]); G=np.array(G); tab=Q['t']; g=G[tab]; L=Q['L']; M=len(meta); N=len(L); fields=sorted(set(G)); W=L.shape[1]
Y=L-L.mean(1,keepdims=True)
_,inv=np.unique(tab*10+Q['q'],return_inverse=True)
TT=np.stack([np.bincount(inv,Q['T'][:,k])/np.bincount(inv) for k in range(W)],1)[inv]
R=np.nan_to_num(np.c_[Q['B'],Q['BT']],posinf=1e6,neginf=-1e6)
S=Q['T']+TT
TR=np.c_[Q['T'],TT,Q['T']-Q['T'].mean(1,keepdims=True),S-S.min(1,keepdims=True)]
nq=np.bincount(tab,minlength=M)
def weights(ix):
    used=np.unique(tab[ix]); c={f:(G[used]==f).sum() for f in fields}
    w=np.array([1/nq[t]/c[G[t]] for t in tab[ix]]); return w/w.mean()
def fit(X,tr,te,ans):
    w=weights(tr)
    if learner=='trees':
        m=ExtraTreesRegressor(n_estimators=60,min_samples_leaf=20,max_features=0.5,n_jobs=4,random_state=int(os.environ.get("ETSEED","7"))).fit(X[tr],Y[ans],sample_weight=w)
    else:
        mu=X[tr].mean(0); sd=X[tr].std(0)+1e-9; X=np.clip((X-mu)/sd,-4,4)
        m=Ridge(alpha=1000.).fit(X[tr],Y[ans],sample_weight=w)
    return m.predict(X[te]).argmin(1)
table=lambda v: np.bincount(tab,v,minlength=M)/nq
fm=lambda v: np.mean([v[G==f].mean() for f in fields])
def boot(d,groups,seed=11,n=4000):
    r=np.random.default_rng(seed); return np.mean([d[i][r.integers(len(i),size=(n,len(i)))].mean(1) for i in groups],0)
def cmp(name,p,base):
    a=table(L[np.arange(N),p]); b=table(L[np.arange(N),base]); d=b-a; ix=[np.where(G==f)[0] for f in fields]
    q=np.quantile(boot(d,ix),[.025,.975]); print(f'{sl} {learner} {name}: saves {100*fm(d)/fm(b):+.2f}% [{100*q[0]/fm(b):+.2f}, {100*q[1]/fm(b):+.2f}] loss {fm(a):.4f} vs {fm(b):.4f} helped {sum(d[i].mean()>0 for i in ix)}/{len(fields)}',flush=True)
rng=np.random.default_rng(2024)
if mode=='p5':
    trial=S.argmin(1); arms={'both':np.c_[R,TR],'trialonly':TR,'relshuffled':np.c_[R[rng.permutation(N)],TR]}
    want=sys.argv[4].split(','); P={}
    for k in want:
        X=arms['both' if k=='ansshuffled' else k]; p=np.zeros(N,int)
        for f in fields:
            te=np.where(g==f)[0]; tr=np.where(g!=f)[0]; ans=rng.permutation(tr) if k=='ansshuffled' else tr
            p[te]=fit(X,tr,te,ans)
        P[k]=p; cmp(f'P5 {k} vs trial',p,trial)
        if k=='ansshuffled': print('   share of most common pick', round(np.bincount(p).max()/N,3))
    if 'both' in P and 'trialonly' in P: cmp('both vs trialonly',P['both'],P['trialonly'])
    print(M,'tables',N,'questions')
else:
    own=np.zeros(N,int); oth=np.zeros(N,int); D=[]; big=[f for f in fields if (G==f).sum()>=150]
    for f in big:
        T=rng.permutation(np.where(G==f)[0])
        for k in range(5):
            test=T[k::5]; mine=np.setdiff1d(T,test); n=len(mine)
            others=[rng.permutation(np.where(G==h)[0]) for h in fields if h!=f]
            pick=[]; i=0
            while len(pick)<n:
                for o in others:
                    if i<len(o) and len(pick)<n: pick.append(o[i])
                i+=1
            te=np.where(np.isin(tab,test))[0]
            for ids,dst in ((mine,own),(np.array(pick),oth)):
                tr=np.where(np.isin(tab,ids))[0]; dst[te]=fit(R,tr,te,tr)
        a=table(L[np.arange(N),own])[T]; b=table(L[np.arange(N),oth])[T]; D.append((a,b))
        print(f'  {f} {len(T)} own {a.mean():.4f} other {b.mean():.4f} saves {100*(b-a).mean()/b.mean():+.2f}%')
    d=[b-a for a,b in D]; m=np.mean([b.mean() for a,b in D])
    r=np.random.default_rng(11); bs=np.mean([x[r.integers(len(x),size=(4000,len(x)))].mean(1) for x in d],0)
    print(f'{sl} {learner} P4: own field saves {100*np.mean([x.mean() for x in d])/m:+.2f}% [{100*np.quantile(bs,.025)/m:+.2f}, {100*np.quantile(bs,.975)/m:+.2f}] fields {len(big)}')
print('seconds',round(time.time()-t0,1))

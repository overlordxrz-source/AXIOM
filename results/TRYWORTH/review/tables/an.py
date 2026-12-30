exec(open('/private/tmp/claude-501/s/723110316957/scratchpad/tables/tw/rev2/common.py').read())
ix=[np.where(G==f)[0] for f in fields]
def boot(tab,unit=None,seed=12345,B_=4000):
    # tab: M x k per-table values; field-weighted mean, redraws of units inside fields
    r=np.random.default_rng(seed);out=[];pt=np.mean([tab[i].mean(0) for i in ix],0);acc=0
    for i in ix:
        if unit is None: s=tab[i];n=np.ones(len(i))
        else:
            u,iv=np.unique(unit[i],return_inverse=True);s=np.zeros((len(u),tab.shape[1]));np.add.at(s,iv,tab[i]);n=np.bincount(iv).astype(float)
        d=r.integers(len(n),size=(B_,len(n)));acc=acc+s[d].sum(1)/n[d].sum(1)[:,None]
    return np.vstack([pt,acc/len(ix)])
def q(x): return '%.4f [%.4f, %.4f]'%(x[0],*np.quantile(x[1:],[.025,.975]))
for k in (1,2,3,4):
    print('meta',k,'unique',len(set(str(m[k]) for m in meta)),'of',M)
paper=np.unique([str(m[3]) for m in meta],return_inverse=True)[1]
def report(tag,T,seed=12345,unit=None):
    # T columns: H1 real,H10 real,H1 reh,H10 reh
    S=boot(T,unit,seed);a,b,c_,d=S.T;df=b/a-d/c_
    print(tag,'\n  H1r',q(a),'H10r',q(b),'\n  H1h',q(c_),'H10h',q(d),'\n  LEFTr',q(b/a),'LEFTh',q(d/c_),'\n  diff',q(df),'P(<=0) %.4f'%(df[1:]<=0).mean(),'H10r-H10h',q(b-d),'nonpos H1',(a[1:]<=0).sum())
    return S
E={f'{w_}_{n}':np.load(R+f'et_{w_}_{n}.npy') for w_ in ('real','rehearsal') for n in ('tries1','both1','mixed1','tries10','both10')}
T=np.stack([E[w_+'_tries%d'%n]-E[w_+'_both%d'%n] for w_ in ('real','rehearsal') for n in (1,10)],1)
for nm,m in [('ALL',None)]: report('ET own learner',T)
report('ET clustered by meta3',T,unit=paper)
C=np.stack([E[w_+'_tries1']-E[w_+'_mixed1'] for w_ in ('real','rehearsal')],1);S=boot(C);print('ET control real',q(S[:,0]),'reh',q(S[:,1]))
print('ET mean loss',{k:round(float(np.mean([v[i].mean() for i in ix])),4) for k,v in E.items()})
for p,nm in enumerate('ABC'):
    keep=part==p;sav=ix; ix=[i[keep[i]] for i in sav if keep[i].any()];report('ET slice '+nm,T);ix=sav
# ridge, author's feature recipe, used for the attacks
def bend(tr):
    b=QuantileTransformer(n_quantiles=min(100,int(tr.sum())),random_state=0).fit(B[tr]).transform(B);return np.c_[b,np.maximum(b-.5,0),np.maximum(b-.85,0)].astype(np.float32)
H={f:bend(g!=f) for f in fields}
def run(target,zz,use=None):
    use=np.ones(len(L),bool) if use is None else use
    Y=target-target.mean(1,keepdims=True);out={}
    for n in (1,10):
        zn=zz[:,:n].mean(1)
        for name in ('tries','both'):
            P=np.zeros_like(Y)
            for f in fields:
                te,tr=(g==f)&use,(g!=f)&use;A=np.c_[H[f],zn] if name=='both' else zn
                s=StandardScaler().fit(A[tr]);P[te]=Ridge(alpha=1000).fit(s.transform(A[tr]),Y[tr],sample_weight=w[tr]).predict(s.transform(A[te]))
            cnt=np.bincount(Q['t'][use],minlength=M);out[name,n]=np.bincount(Q['t'][use],target[N[use],P[use].argmin(1)],minlength=M)/np.maximum(cnt,1)
    return np.stack([out['tries',1]-out['both',1],out['tries',10]-out['both',10]],1)
def rooms_(target,use=None):
    use=np.ones(len(L),bool) if use is None else use
    cnt=np.bincount(Q['t'][use],minlength=M)
    win=np.zeros_like(target)
    Y=target-target.mean(1,keepdims=True)
    for f in fields: win[g==f]=np.average(Y[(g!=f)&use],0,weights=w[(g!=f)&use])
    v=np.bincount(Q['t'][use],target[N[use],win[use].argmin(1)]-target[use].min(1),minlength=M)/cnt
    return float(np.mean([v[i].mean() for i in ix]))
reh=Z[:,10:].mean(1);real=run(L,z);rh=run(reh,z);R4=np.c_[real,rh]
for s in (1,2,3,4,5): S=report(f'ridge rebuilt, seed {s}',R4,seed=s) if s==1 else boot(R4,seed=s);d=S[:,1]/S[:,0]-S[:,3]/S[:,2];print(' seed',s,'H10r',q(S[:,1]),'diff',q(d))
S=boot(R4,paper);print('ridge clustered: H1r',q(S[:,0]),'H10r',q(S[:,1]),'diff',q(S[:,1]/S[:,0]-S[:,3]/S[:,2]))
rr,rh_=rooms_(L),rooms_(reh);S=boot(R4);print('room real %.4f reh %.4f'%(rr,rh_),'H10/room diff',q(S[:,1]/rr-S[:,3]/rh_))
# noise: rehearsal target = one later try only
for k in (10,11,12,13,14):
    one=run(Z[:,k],z);S=boot(np.c_[real,one]);print('single later try',k+1,'LEFTh',q(S[:,3]/S[:,2]),'diff',q(S[:,1]/S[:,0]-S[:,3]/S[:,2]))
# other hiding: features (tries, relations) from hiding q, rehearsal target from hiding 1-q of the same question
key={(t,j,m):i for i,(t,j,m) in enumerate(zip(Q['t'],Q['j'],Q['q']))}
oth=np.array([key.get((t,j,1-m),-1) for t,j,m in zip(Q['t'],Q['j'],Q['q'])]);use=oth>=0
print('paired rows',use.sum(),'of',len(L),'tables without any',int((np.bincount(Q['t'][use],minlength=M)==0).sum()))
has=np.bincount(Q['t'][use],minlength=M)>0;sav=ix;ix=[i[has[i]] for i in sav if has[i].any()]
same=run(reh,z,use);cross=run(reh[np.where(use,oth,0)],z,use);rp=run(L,z,use)
for nm,x in [('same hiding',same),('other hiding',cross),('real, paired rows',rp)]:
    S=boot(x);print(nm,'H1',q(S[:,0]),'H10',q(S[:,1]),'LEFT',q(S[:,1]/S[:,0]))
S=boot(np.c_[rp,cross]);print('real minus other-hiding rehearsal LEFT diff',q(S[:,1]/S[:,0]-S[:,3]/S[:,2]))

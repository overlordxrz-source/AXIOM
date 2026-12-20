import an,numpy as np
from multiprocessing import Pool
from scipy.stats import spearmanr
OUTF=['acc6','margin6','pright6','loss6','one','two','trainloss','rho_mean6']
HID=['pc1_rho1','pc1_share','centre_rho','pc1_rho6','ridge_rho6','nearest6']
def f(s):
    z=np.load(an.W0/f'arithmetic_{s}.npz');T=z['T'];ck=z['ck'];A=[]
    a,u=np.where(T>=0);y1=T[a,u];a2,u2,b2,v2,c2=an.X.train_rows(T);pa=[an.paths(T,6,s,t) for t in (1,2)];iu=np.triu_indices(21,1)
    for q in range(len(ck)):
        E,U,W,V=[z[n][q] for n in 'EUWV'];f1=np.tanh(E[a]@W+U[u]);f2=np.tanh(np.tanh(E[a2]@W+U[b2*0+u2])@W+U[v2])
        hs=[]
        for st,mv in pa:
            h=E[st[:,0]]
            for o in mv.T:h=np.tanh(h@W+U[o])
            hs.append(h)
        h=hs[0];y=pa[0][0][:,-1];l=h@V;p=an.sm(l);ps=np.sort(l,1);i=np.arange(2100)
        ax=np.linalg.svd(f1-f1.mean(0),full_matrices=False);sh=ax[1][0]**2/(ax[1]**2).sum();ax=ax[2][0]
        if np.corrcoef(f1@ax,y1)[0,1]<0:ax=-ax
        C=np.stack([f1[y1==k].mean(0) for k in range(21)]);dc=np.sqrt(((C[:,None]-C[None])**2).sum(2))
        hr=E[pa[0][0][:,0]]
        for j,o in enumerate(pa[0][1].T):
            hr=np.tanh(hr@W+U[o]); 
            if j<5: hr=E[(hr@V).argmax(1)]
        A.append([(l.argmax(1)==y).mean(),(ps[:,-1]-ps[:,-2]).mean(),p[i,y].mean(),-np.log(p[i,y]+1e-300).mean(),((f1@V).argmax(1)==y1).mean(),((f2@V).argmax(1)==c2).mean(),z['loss'][q],spearmanr(p@an.k,y)[0],
          abs(spearmanr(f1@ax,y1)[0]),sh,spearmanr(iu[1]-iu[0],dc[iu])[0],spearmanr(h@ax,y)[0],spearmanr(an.ridge(f1,y1.astype(float))(h),y)[0],(((h[:,None]-C[None])**2).sum(2).argmin(1)==y).mean(),
          ((hs[1]@V).argmax(1)==pa[1][0][:,-1]).mean(),((hr@V).argmax(1)==y).mean()])
    return np.array(A)
def fit(X,y,Xt):
    mu,sd=X.mean(0),X.std(0)+1e-9;X=(X-mu)/sd;Xt=(Xt-mu)/sd;ym=y.mean();best=None
    for lam in 10.**np.arange(-1,4.1,.5):
        S=np.linalg.inv(X.T@X+lam*np.eye(X.shape[1]))@X.T;h=(X*S.T).sum(1);e=(((y-ym-X@(S@(y-ym)))/(1-np.minimum(h+1/len(y),.95)))**2).mean()
        if best is None or e<best[0]:best=(e,S@(y-ym))
    return Xt@best[1]+ym
if __name__=='__main__':
    with Pool(2) as p:A=np.array(p.map(f,range(1000,1040)))
    np.save('ding.npy',A);ck=np.load(an.W0/'arithmetic_1000.npz')['ck'].tolist();no=len(OUTF)
    print('step '+' '.join(OUTF+HID+['acc6_panel2','feedback6']))
    for q in range(len(ck)):print(ck[q],A[:,q].mean(0).round(3).tolist(),'sd acc',A[:,q,14].std().round(3))
    acc=A[:,:,14];fin=acc[:,-3:].mean(1);ta=np.array([ck[(acc[s]>=fin[s]/2).argmax()] for s in range(40)]);print('half-time steps',np.sort(ta).tolist(),'final',np.sort(fin.round(3)).tolist())
    print('largest single 5-step gain / final per seed',np.round(np.sort(np.diff(acc[:,:20],axis=1).max(1)/fin),2).tolist())
    rng=np.random.default_rng(4);SP=[rng.permutation(40) for _ in range(50)]
    sets=dict(output=list(range(no)),hidden=list(range(no,no+6)),both=list(range(no+6)))
    def rep(nm,R):
        print(nm,{k:np.median(v).round(3) for k,v in R.items()},'both-output median',np.median(np.array(R['both'])-R['output']).round(3),'share>0',np.mean(np.array(R['both'])>R['output']))
    for c in (10,15,20,25,30):
        q=ck.index(c)
        for nm,y in (('A halftime from step',ta.astype(float)),('A2 final accuracy from step',fin)):
            R={k:[] for k in sets}
            for P in SP:
                tr,te=P[:20],P[20:]
                for k,ix in sets.items():
                    e=fit(A[tr][:,q,ix],y[tr],A[te][:,q,ix]);R[k].append(1-((y[te]-e)**2).sum()/((y[te]-y[tr].mean())**2).sum())
            rep(f'{nm} {c}',R)
    qs=[ck.index(c) for c in range(10,61,5)];R={k:[] for k in sets};R['shuffledhidden']=[]
    for P in SP:
        tr,te=P[:20],P[20:];G=np.stack([acc[:,q+3]-acc[:,q] for q in qs],1) ;F=np.stack([A[:,q,:no+6] for q in qs],1)
        g=G-G[tr].mean(0);F=(F-F[tr].mean(0))/(F[tr].std(0)+1e-9);base=(g[te]**2).sum()
        for k,ix in sets.items():
            e=fit(F[tr][:,:,ix].reshape(-1,len(ix)),g[tr].ravel(),F[te][:,:,ix].reshape(-1,len(ix)));R[k].append(1-((g[te].ravel()-e)**2).sum()/base)
        Fs=F.copy();Fs[:,:,no:]=F[rng.permutation(40)][:,:,no:];ix=sets['both'];e=fit(Fs[tr][:,:,ix].reshape(-1,len(ix)),g[tr].ravel(),Fs[te][:,:,ix].reshape(-1,len(ix)));R['shuffledhidden'].append(1-((g[te].ravel()-e)**2).sum()/base)
    rep('B next-15-step gain, step means removed',R)

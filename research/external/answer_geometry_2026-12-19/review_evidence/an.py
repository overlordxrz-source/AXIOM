import sys,numpy as np,json
import experiment as X
from pathlib import Path
from multiprocessing import Pool
from scipy.stats import spearmanr,rankdata
from scipy.optimize import minimize
N=21;k=np.arange(N);W0=Path(__file__).resolve().parent/'w'
def paths(T,d,seed,tag):
    rng=np.random.default_rng([18021,d,seed,tag]); inv=[np.argwhere(T==i) for i in range(N)]
    st=np.zeros((2100,d+1),int); st[:,-1]=np.repeat(k,100); mv=np.empty((2100,d),int)
    for j in reversed(range(d)):
        for i in range(N):
            w=np.where(st[:,j+1]==i)[0]; st[w,j],mv[w,j]=inv[i][rng.integers(len(inv[i]),size=len(w))].T
    return st,mv
def ridge(A,y):
    mu,ym=A.mean(0),y.mean(); U,s,Vt=np.linalg.svd(A-mu,full_matrices=False); b=U.T@(y-ym); best=None
    for lam in np.logspace(-5,2,29)*(s**2).mean():
        f=s**2/(s**2+lam); r=(y-ym-U@(f*b))/(1-1/len(y)-(U**2)@f); e=(r**2).mean()
        if best is None or e<best[0]: best=(e,lam)
    w=Vt.T@(s/(s**2+best[1])*b); return lambda B:(B-mu)@w+ym
def sm(l,T=1.):
    z=l/T; z=z-z.max(1,keepdims=True); p=np.exp(z); return p/p.sum(1,keepdims=True)
def med(p):
    c=p.cumsum(1); i=(c>=.5).argmax(1); r=np.arange(len(p)); return i-.5+(.5-(c[r,i]-p[r,i]))/p[r,i]
def run(a):
    world,seed=a; z=np.load(W0/f'{world}_{seed}.npz'); T=z['T']; E,U,W,V=[z[n][-1] for n in 'EUWV']
    s,m=np.where(T>=0); y1=T[s,m].astype(float); f1=np.tanh(E[s]@W+U[m]); l1=f1@V
    mu=f1.mean(0); sv=np.linalg.svd(f1-mu,full_matrices=False); ax=sv[2][0]
    if np.corrcoef((f1-mu)@ax,y1)[0,1]<0: ax=-ax
    C=np.stack([f1[y1==i].mean(0) for i in range(N)])
    def fwd(st,mv):
        h=E[st[:,0]]
        for o in mv.T:h=np.tanh(h@W+U[o])
        return h
    st,mv=paths(T,6,seed,1); h=fwd(st,mv); l=h@V; y=st[:,-1]; g=l.argmax(1); bad=g!=y
    stc,mvc=paths(T,6,seed,2); hc=fwd(stc,mvc); lc=hc@V; yc=stc[:,-1]   # calibration pool
    pick=np.random.default_rng([seed,5]).choice(2100,200,replace=False)
    # pairs
    I,J=[],[]
    for q in range(N):
        ids=np.flatnonzero(bad&(g==q)); i,j=np.triu_indices(len(ids),1); I.append(ids[i]);J.append(ids[j])
    I=np.concatenate(I);J=np.concatenate(J); t=y[I]!=y[J]; I,J=I[t],J[t]; sg=np.sign(y[I]-y[J])
    order=lambda v:float(.5+.5*(np.sign(np.round(v[I]-v[J],12))*sg).mean())
    p=sm(l); R={}; P={}
    Vc=V-V.mean(1,keepdims=True); Q=np.linalg.svd(Vc,full_matrices=False); Q=Q[0][:,Q[1]>1e-9*Q[1][0]]
    inn=Q@(Q.T@ax); P['axis_visible_share']=float(inn@inn)
    sc=dict(PC1=h@ax,PC1_visible_part=h@inn,PC1_invisible_part=h@(ax-inn),mean_T1=p@k,median_T1=med(p))
    for TT in (.25,.5,2,3,4,6,8,12,16,32): sc[f'mean_T{TT}']=sm(l,TT)@k; 
    for TT in (2,4,8): sc[f'median_T{TT}']=med(sm(l,TT))
    sc['logit_sum(T=inf)']=(l-l.mean(1,keepdims=True))@k
    Ts=np.logspace(-2,1.5,60); nll=lambda L,Y,TT:-np.log(sm(L,TT)[np.arange(len(Y)),Y]+1e-300).mean()
    T1=Ts[np.argmin([nll(l1,y1.astype(int),TT) for TT in Ts])]; T6=Ts[np.argmin([nll(lc[pick],yc[pick],TT) for TT in Ts])]
    P['T_cal_onemove']=float(T1);P['T_cal_six200']=float(T6)
    sc['mean_Tcal_onemove']=sm(l,T1)@k; sc['mean_Tcal_six200']=sm(l,T6)@k
    pr=p.copy(); pr[np.arange(2100),g]=0; pr/=pr.sum(1,keepdims=True); sc['mean_excl_top']=pr@k
    up=(p*(k>g[:,None])).sum(1);dn=(p*(k<g[:,None])).sum(1); sc['log_tail_ratio']=np.log((up+1e-30)/(dn+1e-30))
    ent=-(p*np.log(p+1e-300)).sum(1); sc['entropy_adj_mean']=g+(p@k-g)/np.maximum(ent,1e-6)
    lc1=l1-l1.mean(1,keepdims=True); cen=lambda L:L-L.mean(1,keepdims=True)
    rh=ridge(f1,y1); rl=ridge(lc1,y1); rp=ridge(np.log(sm(l1)+1e-12),y1)
    sc['ridge_h_onemove']=rh(h); sc['ridge_logits_onemove']=rl(cen(l))
    sc['PC1_of_logits']=None
    vt=np.linalg.svd(lc1-lc1.mean(0),full_matrices=False)[2][0]
    if np.corrcoef(lc1@vt,y1)[0,1]<0: vt=-vt
    sc['PC1_of_logits']=cen(l)@vt
    h_inv=lambda H:H-(H@Q)@Q.T
    sc['ridge_h_six200']=ridge(hc[pick],yc[pick].astype(float))(h); sc['ridge_logits_six200']=ridge(cen(lc)[pick],yc[pick].astype(float))(cen(l))
    sc['ridge_h_six2100']=ridge(hc,yc.astype(float))(h); sc['ridge_logits_six2100']=ridge(cen(lc),yc.astype(float))(cen(l))
    sc['ridge_invisible_six2100']=ridge(h_inv(hc),yc.astype(float))(h)if 0 else ridge(h_inv(hc),yc.astype(float))(h_inv(h))
    val=np.array([1,2,3,-1,-2,-3])
    if world=='scrambled':
        val=np.array([np.mean([T[q,o]-q for q in range(N) if T[q,o]>=0]) for o in range(6)])
    sc['start']=st[:,0]+0.;sc['start+first2']=st[:,0]+val[mv[:,:2]].sum(1);sc['start+signs']=st[:,0]+2*np.sign(val[mv]).sum(1);sc['last_move']=val[mv[:,-1]]+0.;sc['last2']=val[mv[:,-2:]].sum(1)
    sc['sum_moves_only']=val[mv].sum(1)+0.;sc['start+all_moves']=st[:,0]+val[mv].sum(1)
    sc['CTRL_truth']=y+0.;sc['CTRL_random_dir']=h@np.random.default_rng(seed).normal(size=48);sc['CTRL_noise']=np.random.default_rng(seed).normal(size=2100)
    for a_,v_ in sc.items(): R['order:'+a_]=order(np.asarray(v_,float))
    P['pairs']=len(I);P['wrong']=int(bad.sum())
    # order-free matching
    r=np.arange(2100); ds=((h[:,None]-C[None])**2).sum(2)
    for nm,S in (('logits',l),('centres',-ds)):
        d=S[I,y[I]]+S[J,y[J]]-S[I,y[J]]-S[J,y[I]]; R['match:'+nm]=float((d>0).mean()+.5*(d==0).mean())
    # numeric read-outs on number scale
    pc1n=np.polynomial.polynomial.polyfit(f1@ax,y1,1); n_pc=pc1n[0]+pc1n[1]*(h@ax)
    reads=dict(argmax=g+0.,mean=p@k,pc1=n_pc,ridge_h=sc['ridge_h_onemove'],ridge_logits=sc['ridge_logits_onemove'],ridge_h_six200=sc['ridge_h_six200'],ridge_logits_six200=sc['ridge_logits_six200'])
    for a_,v_ in reads.items():
        v_=np.clip(v_,0,20); R['acc_round:'+a_]=float((np.round(v_)==y).mean()); R['mae_wrong:'+a_]=float(np.abs(v_-y)[bad].mean())
        if a_!='argmax': R['dir_wrong:'+a_]=float((np.sign(v_-g)==np.sign(y-g))[bad].mean())
    A=np.c_[np.ones(2100),st[:,0],val[mv]]
    for a_ in ('pc1','mean','argmax'):
        b=np.linalg.lstsq(A,reads[a_],rcond=None)[0]; P['lin_R2:'+a_]=float(1-((reads[a_]-A@b)**2).sum()/((reads[a_]-reads[a_].mean())**2).sum()); P['lin_w:'+a_]=b[1:].tolist()
        if a_=='pc1': R['order:leaky_sum_fit_to_PC1']=order(A@b); R['order:PC1_residual_after_leaky_sum']=order(reads[a_]-A@b)
    # step-by-step tracking of PC1 read-out
    hh=E[st[:,0]]; tr=[]
    for q,o in enumerate(mv.T):
        hh=np.tanh(hh@W+U[o]); yy=st[:,q+1]; tr.append([float(spearmanr(hh@ax,yy)[0]),float(((hh@V).argmax(1)==yy).mean()),float((np.round(np.clip(pc1n[0]+pc1n[1]*(hh@ax),0,20))==yy).mean())])
    P['track']=tr
    gcc=lc.argmax(1); sc_=np.array([np.sign((yc-gcc)[(gcc==q)&(gcc!=yc)].sum()) if ((gcc==q)&(gcc!=yc)).any() else 1 for q in range(N)])
    R['dir_wrong:CTRL_guess_alone']=float((sc_[g]==np.sign(y-g))[bad].mean())
    # second guesses
    def attempts(S,nm):
        S=S.copy(); S[r,g]=-np.inf; rk=1+(S>S[r,y][:,None]).sum(1)+.5*((S==S[r,y][:,None]).sum(1)-1); R['second:'+nm]=float((rk[bad]<=1).mean()+0*1); R['attempts:'+nm]=float(rk[bad].mean())
    def feats(hx,lx,hidden):
        pp=sm(lx); F=[cen(lx)/5]
        rs=[pp@k,rl(cen(lx)),ridge(cen(lc)[pick],yc[pick].astype(float))(cen(lx))]
        if hidden==2: rs+=[pc1n[0]+pc1n[1]*(hx@ax)]
        if hidden==1: rs+=[pc1n[0]+pc1n[1]*(hx@ax),rh(hx),ridge(hc[pick],yc[pick].astype(float))(hx)]
        for q in rs:
            dd=np.abs(k[None]-q[:,None]); F+=[-dd/5,-(dd/5)**2]
        return np.stack(F,2)
    attempts(l,'output_order'); attempts(-ds,'centres')
    for a_,v_ in reads.items():
        if a_!='argmax': attempts(-np.abs(k[None]-v_[:,None])+1e-9*l,'near_'+a_)
    attempts(np.random.default_rng(1).random(l.shape),'CTRL_random')
    attempts(-np.abs(k[None]-g[:,None])+1e-9*l,'near_the_wrong_guess')
    gc=lc.argmax(1); 
    for nm,hid in (('fit_output_only',0),('fit_output+PC1',2),('fit_output+hidden',1)):
        F=feats(hc[pick],lc[pick],hid); wr=gc[pick]!=yc[pick]; F=F[wr]; Y=yc[pick][wr]; G=gc[pick][wr]; q=np.arange(len(Y))
        def L(w):
            S=F@w; S[q,G]=-1e9; S-=S.max(1,keepdims=True); pp=np.exp(S); Z=pp.sum(1,keepdims=True); pp/=Z
            return -np.log(pp[q,Y]+1e-300).sum()+.5*(w@w), -(F[q,Y]-(pp[:,:,None]*F).sum(1)).sum(0)+w
        w=minimize(L,np.zeros(F.shape[2]),jac=True,method='L-BFGS-B').x
        attempts(feats(h,l,hid)@w,nm)
    R['attempts_diff:hidden_over_output_fit']=R['attempts:fit_output_only']-R['attempts:fit_output+hidden']; R['attempts_diff:PC1_over_output_fit']=R['attempts:fit_output_only']-R['attempts:fit_output+PC1']
    R['diff:mean_minus_start']=R['order:mean_T1']-R['order:start']; R['diff:h2100_minus_logits2100']=R['order:ridge_h_six2100']-R['order:ridge_logits_six2100']; R['diff:h200_minus_logits200']=R['order:ridge_h_six200']-R['order:ridge_logits_six200']
    return dict(world=world,seed=seed,R=R,P=P)
if __name__=='__main__':
    jobs=[('arithmetic',s) for s in range(1000,1040)]+[('scrambled',s) for s in range(1000,1020)]
    if len(sys.argv)>1: jobs=jobs[:1]+jobs[-1:]; out=[run(j) for j in jobs]
    else:
        with Pool(2) as p: out=p.map(run,jobs,chunksize=1)
        json.dump(out,open(Path(__file__).resolve().parent/'an.json','w'))
    rng=np.random.default_rng(0)
    for w in ('arithmetic','scrambled'):
        o=[x for x in out if x['world']==w]; print('=====',w,len(o))
        base=np.array([x['R']['order:PC1'] for x in o]); bi=rng.integers(len(o),size=(10000,len(o)))
        for key in o[0]['R']:
            v=np.array([x['R'][key] for x in o]); ci=np.percentile(v[bi].mean(1),[2.5,97.5]); e=''
            if key.startswith('order'):
                d=base-v; c=np.percentile(d[bi].mean(1),[2.5,97.5]); e=f'  PC1-this {d.mean():+.4f} [{c[0]:+.4f},{c[1]:+.4f}] PC1 wins {int((d>0).sum())}/{len(o)}'
            if key.startswith('attempts'):
                d=np.array([x['R']['attempts:output_order'] for x in o])-v; c=np.percentile(d[bi].mean(1),[2.5,97.5]); e=f'  saved vs output order {d.mean():+.3f} [{c[0]:+.3f},{c[1]:+.3f}]'
            print(f'{key:42s} {v.mean():.4f} [{ci[0]:.4f},{ci[1]:.4f}]{e}')
        for key in o[0]['P']: print(key,np.round(np.mean([x['P'][key] for x in o],0),3).tolist())

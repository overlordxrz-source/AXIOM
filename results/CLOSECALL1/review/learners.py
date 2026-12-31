# point 1b: what the scores of fit.py are worth, with finer beliefs. learners.py SCORES.npz
import sys,time; sys.path.insert(0,'experiments/CLOSECALL1')
import numpy as np, closejudge as J
from multiprocessing import Pool
from scipy.stats import spearmanr
D=J.D; c=1e-3; HB=.05; STEP=.04
def job(a): return J.costs(a,c)
def bil(P,todo,idx):
    """todo: list of (name,race,files,belief)"""
    res=np.array(P.map(job,[x[3] for x in todo],8)); out={}
    for (n,j,k,_),r in zip(todo,res): out.setdefault(n,np.full(idx.shape,np.nan))[k,j]=r[idx[k,j]]
    return out
def look(name,j,s,tr,te,i,w,pool,h=HB,side=False):
    q=np.round(s[te]/STEP).astype(int); z=[]
    for v in np.unique(q):
        g=w[tr]*(np.exp(-((s[tr]-v*STEP)/h)**2/2)+1e-4); b=J.spread(i[tr],g); z.append((name,j,te[q==v],b if side else J.size_only(b,pool)))
    return z
if __name__=='__main__':
    t0=time.time(); d,t,f,text,R=J.load('deciding'); F=np.unique(f); fi=np.searchsorted(F,f); idx=np.round(d*100).astype(int)+100; z=np.load(sys.argv[1]); S,O,half=z['S'],z['O'],z['half']; n=len(d); y=np.abs(d)
    w=np.zeros(n)
    for a in range(15): w[fi==a]=1/(fi==a).sum()
    names={'wide kernel':lambda A:A[0,...,:6],'narrow+wide kernel mean':lambda A:A[:2,...,:6].mean(0),'boosted stumps':lambda A:A[2,...,:6],'mean of three':lambda A:A[...,:6].mean(0),'d foretold, then its size':lambda A:np.abs(A[...,6:].mean(0)),'both added':lambda A:(A[...,:6].mean(0)+np.abs(A[...,6:].mean(0)))/2}
    print('how well scores rank |d| (Spearman); own kind never used in training'); todo=[]
    allq=np.arange(n)
    for nm,g in names.items():
        A=g(S); s=A[fi,allq]; within=np.array([[spearmanr(s[fi==a,j],y[fi==a,j])[0] if y[fi==a,j].std()>0 else np.nan for a in range(15)] for j in range(6)]); mean_k=lambda v,j: [v[fi==a,j].mean() for a in range(15)]
        B=g(O); so=B[np.where(half,1,0)*0+(~half).astype(int),allq]  # score made by the other half
        wo=np.array([[spearmanr(so[(fi==a),j],y[(fi==a),j])[0] if y[fi==a,j].std()>0 else np.nan for a in range(15)] for j in range(6)])
        print(f'{nm:28s} across: all files',np.mean([spearmanr(s[:,j],y[:,j])[0] for j in range(6)]).round(2),'between kind means',np.mean([spearmanr(mean_k(s,j),mean_k(y,j))[0] for j in range(6)]).round(2),'inside kinds',np.nanmean(within).round(2),'| own kind known: all',np.mean([spearmanr(so[:,j],y[:,j])[0] for j in range(6)]).round(2),'inside kinds',np.nanmean(wo).round(2),flush=True)
        for j in range(6):
            i=idx[:,j]
            for a in range(15): tr=np.flatnonzero(fi!=a); te=np.flatnonzero(fi==a); todo+=look('other kinds: '+nm,j,A[a][:,j],tr,te,i,w,J.spread(i[tr],w[tr]))
            for h in (0,1):
                tr=np.flatnonzero(half==h); te=np.flatnonzero(half!=h); todo+=look('own kind in training: '+nm,j,B[h][:,j],tr,te,i,w,J.spread(i[tr],w[tr]))
    rng=np.random.default_rng(5)
    for j in range(6):
        i=idx[:,j]; 
        for a in range(15): tr=np.flatnonzero(fi!=a); te=np.flatnonzero(fi==a); todo.append(('none',j,te,J.spread(i[tr],w[tr])))
        for h in (0,1):
            tr=np.flatnonzero(half==h); te=np.flatnonzero(half!=h); todo.append(('none, half',j,te,J.spread(i[tr],w[tr]))); B=names['mean of three'](O)[h][:,j]
            for a in range(15):
                tk=tr[fi[tr]==a]; ek=te[fi[te]==a]; o=np.where(fi[tr]==a,1.,.02)*w[tr]; pool=J.spread(i[tr],o); todo.append(('told the kind',j,ek,pool)); w2=np.where(fi==a,1.,.02)*w; todo+=look('told the kind + look',j,B,tr,ek,i,w2,pool)
        # how good must a sign be: |d| read with an error, same finer beliefs, other kinds only
        for e in (.02,.05,.07,.1,.15,.25):
            s=y[:,j]+rng.normal(0,e,n)
            for a in range(15): tr=np.flatnonzero(fi!=a); te=np.flatnonzero(fi==a); todo+=look(f'other kinds: |d| with error {e}',j,s,tr,te,i,w,J.spread(i[tr],w[tr]),max(.02,e/3))
    print('plans',len(todo),flush=True)
    with Pool(6) as P: out=bil(P,todo,idx)
    W=[np.flatnonzero(fi==a) for a in range(15)]; near=y<=.1
    def sh(a,b,dr): A=np.array([out[a][k].mean(0) for k in dr]).mean(0); B=np.array([out[b][k].mean(0) for k in dr]).mean(0); C=np.array([((out[b]-out[a])*near)[k].mean(0) for k in dr]).mean(0); return 1-A/B, C/B
    draws=[[rng.choice(W[g],len(W[g])) for g in rng.integers(0,15,15)] for _ in range(500)]
    for a in out:
        if a in ('none','none, half'): continue
        b='none' if a.startswith('other') else 'told the kind' if a=='told the kind + look' else 'none, half'; p,cl=sh(a,b,W); bs=np.array([sh(a,b,x)[0].mean() for x in draws]); bc=np.array([sh(a,b,x)[1].mean() for x in draws])
        print(f'{a:52s} against {b:14s} saves {100*p.mean():+5.1f} [{100*np.quantile(bs,.025):+.1f},{100*np.quantile(bs,.975):+.1f}] close {100*cl.mean():+.1f} [{100*np.quantile(bc,.025):+.1f},{100*np.quantile(bc,.975):+.1f}] |',(100*p).round(1))
    print(round(time.time()-t0),'s')

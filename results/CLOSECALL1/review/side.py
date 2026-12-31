# point 5: who wins
import sys,time; sys.path.insert(0,'experiments/CLOSECALL1')
import numpy as np, closejudge as J
from multiprocessing import Pool
from scipy.stats import spearmanr, binom
from learners import job, bil
T0=['high letters','zero bytes','A-z','white space','distinct letters','entropy','commonest share','same as last','same as 2 back','same as 4 back','mean step','mean value']; TN=['mean '+a for a in T0]+['sd '+a for a in T0]+['file size']
if __name__=='__main__':
    t0=time.time(); d,t,f,text,R=J.load('deciding'); F=np.unique(f); fi=np.searchsorted(F,f); idx=np.round(d*100).astype(int)+100; n=len(d); w=np.zeros(n)
    for a in range(15): w[fi==a]=1/(fi==a).sum()
    print('correlation of d between races\n',np.corrcoef(d.T).round(2)); print('Spearman of d with distinct letters / entropy',[(R[j],spearmanr(d[:,j],t[:,4])[0].round(2),spearmanr(d[:,j],t[:,5])[0].round(2)) for j in range(6)])
    todo=[]; four={}
    for j in range(6):
        i=idx[:,j]
        for a in range(15):
            tr=np.flatnonzero(fi!=a); te=np.flatnonzero(fi==a); pool=J.spread(i[tr],w[tr]); todo.append(('none',j,te,pool))
            for q in (False,True):
                k=tr[text[tr]==q]; e=te[text[te]==q]
                if len(e): todo.append(('text or not, with side',j,e,J.spread(i[k],w[k])))
            for v in range(25):
                cut=np.quantile(t[tr,v],np.arange(1,8)/8); A=np.searchsorted(cut,t[tr,v]); B=np.searchsorted(cut,t[te,v])
                for q in np.unique(B): k=tr[A==q]; todo.append((v,j,te[B==q],J.spread(i[k],w[k]) if len(k) else pool))
            for h in range(5): b=pool*binom.pmf(h,4,J.PW); four[(j,a,h)]=b/b.sum()
    with Pool(6) as P: out=bil(P,todo,idx); r4=dict(zip(four,P.map(job,list(four.values()),4)))
    b=np.zeros(d.shape)
    for (j,a,h),r in r4.items(): k=fi==a; b[k,j]+=binom.pmf(h,4,J.PW[idx[k,j]])*r[idx[k,j]]
    out['the race itself run free on 4 places']=b
    km=lambda b: np.array([b[fi==a].mean(0) for a in range(15)]).mean(0); s={a:100*(1-km(out[a])/km(out['none'])) for a in out if a!='none'}
    for a in ('text or not, with side','the race itself run free on 4 places'): print(f'{a:40s}',s[a].mean().round(1),s[a].round(1))
    for a in sorted(range(25),key=lambda a:-s[a].mean())[:8]: print(f'single trait {TN[a]:28s}',s[a].mean().round(1),s[a].round(1))
    for j in (1,5): o=sorted(range(25),key=lambda a:-s[a][j])[:4]; print('best single for',R[j],[(TN[a],s[a][j].round(1)) for a in o])
    print(round(time.time()-t0),'s')

# point 6: registered judge without near-copies; point 1: is the ranking of |d| across kinds real?
import sys; sys.path.insert(0,'experiments/CLOSECALL1'); sys.path.insert(0,'results/CLOSECALL1/review')
import numpy as np, closejudge as J
from multiprocessing import Pool
from scipy.stats import spearmanr
from robust import p
if __name__=='__main__':
    d,t,f,text,R=J.load('deciding'); F=np.unique(f); fi=np.searchsorted(F,f); z=np.load(sys.argv[2]); sh=z['C']/np.maximum(z['nm'],1)[:,None]; sh=np.maximum(sh,sh.T); keep=[]
    for i in range(len(f)):
        if not keep or sh[i,keep].max()<=.5: keep.append(i)
    k=np.array(keep); print('kept after dropping files sharing over half their marks',len(k),dict(zip(map(str,F),np.bincount(fi[k]).tolist())))
    S=np.load(sys.argv[1])['S'][:2,...,:6].mean(0)[fi,np.arange(len(f))]; y=np.abs(d); C=np.array([[spearmanr(S[fi==a,j],y[fi==a,j])[0] if y[fi==a,j].std()>0 else 0 for j in range(6)] for a in range(15)])
    rng=np.random.default_rng(1); m=C.mean(1); print('inside kinds, learned on others: per kind',m.round(2),'mean',m.mean().round(2),'95%',np.quantile([rng.choice(m,15).mean() for _ in range(4000)],[.025,.975]).round(2),'per race',C.mean(0).round(2))
    with Pool(6) as P: p('registered judge without near-copies',J.judge(P,d[k],t[k],f[k],text[k],boot=300))

from common import *
import scipy.linalg as sl
CLEAN={"dynamic programming","simulated annealing","Monte Carlo chain","variational inference","linear programming","semidefinite programming","Kalman filter","EM algorithm","Gaussian process","principal components","genetic algorithm"}
def balance(gr,t):
    w=np.zeros(len(t))
    for h in np.unique(gr):
        if ((gr==h)&t).sum()>=5:
            for v in (True,False):
                k=(gr==h)&(t==v)
                if k.any(): w[k]=1/k.sum()
    return w*200/w.sum() if w.sum() else w
def newton(A,t,w,l2=1.,p0=None,it=12):
    """weighted logistic regression, ridge on slopes, free intercept"""
    k=w>0; A=np.c_[A[k],np.ones(k.sum(),np.float32)].astype(np.float64); t=t[k].astype(float); w=w[k]; d=A.shape[1]
    R=np.full(d,l2); R[-1]=1e-8; p=np.zeros(d) if p0 is None else p0.copy()
    for _ in range(it):
        z=A@p; q=1/(1+np.exp(-z)); g=A.T@(w*(q-t))+R*p; s=np.sqrt(w*q*(1-q)); B=A*s[:,None]; Hh=B.T@B; Hh[np.diag_indices(d)]+=R
        st=sl.cho_solve(sl.cho_factor(Hh),g); p-=st
        if np.abs(st).max()<1e-3: break
    return p
def ci(vals,M,rng=np.random.default_rng(5),f=lambda a:a.mean(0),B=4000):
    vals=np.asarray(vals); M=np.asarray(M); ms=np.unique(M); G=[vals[M==m] for m in ms]
    return np.quantile([f(np.concatenate([G[j] for j in rng.integers(0,len(ms),len(ms))])) for _ in range(B)],[.025,.975],axis=0)
def cases(g,y):
    for h in np.unique(g):
        for m in np.unique(y):
            if ((g==h)&(y==m)).sum()>=30 and ((g!=h)&(y==m)).sum()>=60: yield h,m
def cols(D): return tuple(np.array([d[j] for d in D]) for j in (1,2,4))

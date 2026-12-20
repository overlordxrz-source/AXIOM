import json,sys,numpy as np; from scipy import stats
T=sys.argv[1]; R=sum([json.load(open(f'{T}/trans_{q}.json')) for q in('012','345')],[]); N=list(R[0][3]); X=np.zeros((len(N),9,6,12,12))
for s,i,j,e in R:
    for k,n in enumerate(N): X[k,:,s,i,j]=X[k,:,s,j,i]=e[n]
off=1-np.eye(12); m=X.sum((-1,-2))/132
C=['match']+[f'{l}:{g}' for l in('proj','own') for g in('new','old','far','x10')]; print(f'{"":22s}',*[f'{c:>9s}' for c in C])
for k,n in enumerate(N): print(f'{n:22s}',*[f'{v:9.1f}' for v in m[k].mean(1)])
def ci(v): h=stats.t.ppf(.975,5)*stats.sem(v); return f'{v.mean():+.2f} [{v.mean()-h:+.2f},{v.mean()+h:+.2f}] {(v>0).sum()}/6'
def two(D):
    g=np.random.default_rng(3); o=[]
    for _ in range(5000): w=np.bincount(g.integers(12,size=12),minlength=12); W=np.outer(w,w)*off; o.append((D[g.integers(6,size=6)].mean(0)*W).sum()/W.sum())
    return np.percentile(o,[2.5,97.5]).round(1)
for a,b in(('true','none'),('true metric','none metric'),('true','none metric'),('true','gw'),('true','gw both ways'),('true','gw+isomap+pca both'),('true','ref')):
    for c in range(9):
        D=X[N.index(a),c]-X[N.index(b),c]; print(f'{a} - {b:20s} {C[c]:9s}',ci(m[N.index(a),c]-m[N.index(b),c]),'| with families',two(D))

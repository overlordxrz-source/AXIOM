"""Can the reader settle A, N1, N2 on tables of realistic size?  Invented tables only (dev copies: the real shape of the development family, repeated on separate companions).  python3 -B big.py LIMIT NAMES"""
import sys,time; sys.dont_write_bytecode=True
import numpy as np, pairs_read_copy as P
lim=float(sys.argv[1]); names=sys.argv[2:]; D='../../scratch/pairs_v3/'
def order(seed,n,K,s,up,hub=0):
    """n kinds of companion; each has a few finer ones that also do its job (chains followed); a loop needs a and b: every finer a with every finer b is valid"""
    R=np.random.default_rng(seed); par=[[] for _ in range(n)]
    for a in range(n): par[a]=[int(x) for x in R.choice(n,R.poisson(up),replace=False) if x>a]
    clo=[None]*n
    for a in reversed(range(n)): clo[a]=set([a]).union(*[clo[b] for b in par[a]]) if par[a] else {a}
    w=1/np.arange(1,n+1)**s; pr=R.permutation(n); q=np.empty(n); q[pr]=w; q/=q.sum(); sol=[]
    while len(sol)<K:
        a,b=(int(x) for x in R.choice(n,2,replace=False,p=q))
        if R.random()<hub: a=int(pr[0])
        t={(min(x,y),max(x,y)) for x in clo[a] for y in clo[b] if x!=y}
        if t: sol.append(t)
    return sol
def dev(m,share,seed=1):
    C,G,E,L=P.read(D+'dev_gen.txt',[D+'dev_count.txt']); R=np.random.default_rng(seed); s=[x[1] for x in L.values() if x[0]==2]; sol=[]
    for c in range(m):
        for t in s:
            if R.random()<share**c: sol.append({(a+33*c,b+33*c) for a,b in t})
    return sol,[g+33*c for c in range(m) for g in G]
T={'dev5':lambda:dev(5,1),'dev3':lambda:dev(3,.7),'dev2':lambda:dev(2,.9),'spread3000':lambda:(order(1,109,3000,1,.4),None),'steep1000':lambda:(order(3,109,1000,1.8,.5),None),'steep3000':lambda:(order(4,109,3000,2.0,.6),None),
 'small500':lambda:(order(6,109,500,1.2,.5),None),'hub3000':lambda:(order(2,109,3000,1,.4,.6),None),'dense1500':lambda:(order(5,60,1500,1.3,1.2),None)}
for n in names or T:
    sol,g=T[n](); g=g or list(range(167)); gs=[{tuple(sorted((g[a],g[b]))) for a,b in s} for s in sol]; k=[len(s) for s in sol]; print('%s: loops %d, valid pairs per loop mean %.0f most %d, luck %.4f, different pair sets %d'%(n,len(sol),np.mean(k),max(k),np.mean(k)/13861,len({frozenset(s) for s in sol})),flush=True)
    t=time.time(); a=P.disjoint(sol,lim); print('   A  %s  %.0f s'%(a,time.time()-t),flush=True)
    for kind in ('pairs','parts'): t=time.time(); q=P.left(gs,kind,limit=lim)[:2]; print('   %s %s  %.0f s'%('N1' if kind=='pairs' else 'N2',q,time.time()-t),flush=True)
print('done')

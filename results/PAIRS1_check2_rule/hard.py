"""Harder invented tables: many valid pairs per loop (luck .002 to .012), true numbers near the floors.  python3 -B hard.py LIMIT NAMES"""
import sys,time; sys.dont_write_bytecode=True
import numpy as np, pairs_read_copy as P
lim=float(sys.argv[1]); names=sys.argv[2:]; g=[]
for l in open('../../scratch/pairs_v3/wide_gen.txt'):
    if l[:2]=='G ': g.append(int(l.split()[2]))
def noisy(seed,K,s,mx,p,hub=0,n=167):      # as in solver_time.py / the first checker: substitutes at random, on the 167 companions with the REAL groups
    R=np.random.default_rng(seed); fin=[sorted(set(int(x) for x in R.choice(n,R.integers(0,mx),replace=False))|{a}) for a in range(n)]; w=1/np.arange(1,n+1)**s; q=R.permutation(w); q/=q.sum(); sol=[]
    top=int(np.argmax(q))
    for _ in range(K):
        a,b=(int(x) for x in R.choice(n,2,replace=False,p=q))
        if R.random()<hub and b!=top: a=top
        sol.append({(min(x,y),max(x,y)) for x in fin[a] for y in fin[b] if x!=y and R.random()<p}|{(min(a,b),max(a,b))})
    return sol
T={'n1':lambda:noisy(1,500,1.0,12,.5),'n2':lambda:noisy(2,1000,1.3,20,.6),'n3':lambda:noisy(3,3000,1.0,12,.5),'n4':lambda:noisy(4,3000,1.5,24,.7),'n5':lambda:noisy(5,800,1.7,30,.5),'n6':lambda:noisy(6,2000,2.0,20,.8,.3)}
for n in names or T:
    sol=T[n](); gs=[{tuple(sorted((g[a],g[b]))) for a,b in s} for s in sol]; k=[len(s) for s in sol]; print('%s: loops %d, valid pairs per loop mean %.0f most %d, luck %.4f, different pair sets %d'%(n,len(sol),np.mean(k),max(k),np.mean(k)/13861,len({frozenset(s) for s in sol})),flush=True)
    t=time.time(); a=P.disjoint(sol,lim); print('   A  %s  %.0f s'%(a,time.time()-t),flush=True)
    for kind in ('pairs','parts'): t=time.time(); q=P.left(gs,kind,limit=lim)[:2]; print('   %s %s  %.0f s'%('N1' if kind=='pairs' else 'N2',q,time.time()-t),flush=True)
print('done')

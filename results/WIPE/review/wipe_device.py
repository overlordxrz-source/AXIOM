"""WIPE, step 1: is the measuring device right on systems whose answer is known?  Design and rules: research/designs/WIPE.md.  python3 experiments/wipe_device.py [lives [version]]   version 2: a renaming of its own for every renamed problem, new draws, two more systems"""
import sys,numpy as np
m,L=8,6; M=m**L; W=np.stack(np.unravel_index(np.arange(M),(m,)*L),1); DIF=np.array([len(set(r)) for r in np.sort(W,1).tolist()]); SH=2.**-np.arange(m); SH/=SH.sum(); H=m**(L//2)
CNT=np.stack([(W==j).sum(1) for j in range(m)],1); lives=int((sys.argv[1:] or [100])[0]); V2=sys.argv[2:3]==['2']
def draw(r,p,n): return r.choice(m,(n,L),p=p)@(m**np.arange(L-1,-1,-1))
def rank(score,r,t):
    """steps of a one-way search that tries possibilities by falling score, ties in random order"""
    tie=r.random(M); o=np.lexsort((tie,-score)); R=np.empty(M,int); R[o]=np.arange(1,M+1); return R[t]
def cost(sys_,old,r,t):
    S=np.zeros(M)
    if 'finder' in sys_:   # both ends: table of all first halves, then second halves until the match; learned names order the second halves
        hs=np.zeros(H)
        if 'names' in sys_: f=np.log((np.bincount(W[old].ravel(),minlength=m)+1)/(6*len(old)+m)); hs=CNT[:H]@f-CNT[0:1]@f+3*f[0]   # chains 000xyz: halves xyz
        o=np.lexsort((r.random(H),-hs)); R=np.empty(H,int); R[o]=np.arange(1,H+1); c=H+R[t%H]
        if 'leftovers' in sys_: pos={w:i+1 for i,w in enumerate(old)}; c=np.array([pos.get(w,len(old)+x) for w,x in zip(t,c)])
        return c
    if 'names' in sys_: S=CNT@np.log((np.bincount(W[old].ravel(),minlength=m)+1)/(6*len(old)+m))
    if 'double' in sys_: return (rank(S,r,t)+1)//2
    if 'shape' in sys_: k=np.bincount(DIF[old],minlength=L+1)+.5; S=S+np.log(k/np.maximum(np.bincount(DIF,minlength=L+1),1))[DIF]
    if 'leftovers' in sys_: S=S.copy(); S[old]=1e9
    return rank(S,r,t)
SYS={'fresh':'none','leftovers':'leftovers','names':'names','shape':'shape','finder':'finder','names+finder':'finder','leftovers+finder':'finder'}; NAME=['leftovers','names','shape','finder']
if V2: SYS.update({'names+shape':'shape','double':'finder'})
if __name__=='__main__':
    assert (W[draw(np.random.default_rng(0),SH,5)]@(m**np.arange(L-1,-1,-1))>=0).all()
    print('possibilities',M,'| flat-world check, mean rank of a fixed order over all chains / ((M+1)/2) =',rank(CNT@SH,np.random.default_rng(1),np.arange(M)).mean()/((M+1)/2))
    for s,true in SYS.items():
        V={}; A=[]
        for l in range(lives):
            r=np.random.default_rng([8 if V2 else 7,l]); p=SH[r.permutation(m)]; old=draw(r,p,12); q=SH[r.permutation(m)]
            T=[r.choice(old,40),draw(r,p,40),np.array([draw(r,SH[r.permutation(m)],1)[0] for _ in range(40)]) if V2 else draw(r,q,40),r.integers(0,M,40)]; a=[cost(s,old,r,t).mean()/((M+1)/2) for t in T]; A.append(a); g=[i for i in range(4) if a[i]<.7]; v=NAME[g[-1]] if g else 'none'; V[v]=V.get(v,0)+1
        A=np.array(A); print('%-17s true answer %-10s named right %3d of %d %s | cost against chance: '%(s,true,V.get(true,0),lives,V),' '.join('%s %.3f [%.3f, %.3f]'%(n,x.mean(),*np.quantile(x,[.05,.95])) for n,x in zip(('old','new','renamed','flat'),A.T)),flush=True)

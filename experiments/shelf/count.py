"""SHELF, count only: rows of places with a local rule in up to three rounds. How many builds, how far apart are their outcomes?  python3 count.py [N]
Round 1: places are asked once each in random order; a place is taken if the number of taken places beside it is in A.
Round 2 (all at once): taken places with a number of taken neighbours in B are given up.  Round 3 (all at once): empty places with a number in C are taken."""
import sys,itertools,json,os
import numpy as np
def run(A,B,C,n,seed):
    r=np.random.default_rng(seed); s=np.zeros(n+2,np.int8); 
    for i in (r.permutation(n)+1).tolist():
        l=s[i-1] if i>1 else s[n]; q=s[i+1] if i<n else s[1]
        if l+q in A: s[i]=1
    s=s[1:n+1].copy()
    for on,S in ((1,B),(0,C)):
        if S: k=np.roll(s,1)+np.roll(s,-1); s=np.where((s==on)&np.isin(k,list(S)),1-on,s).astype(np.int8)
    return s.mean()
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 200000; sub=[x for k in range(0,4) for x in itertools.combinations((0,1,2),k)]; T=[]
    for A in ((0,),(0,1),(0,2)):
        for B in sub:
            for C in sub:
                v=[run(A,B,C,n,s) for s in (1,2)]; T.append((float(np.mean(v)),abs(v[0]-v[1]),A,B,C))
    T.sort(); json.dump(T,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','results','SHELF1','count.json'),'w'))
    x=np.array([t[0] for t in T]); print('builds',len(T),'| largest difference between two runs %.4f'%max(t[1] for t in T),'| outcomes from %.3f to %.3f'%(x.min(),x.max()))
    ok=[t for t in T if .03<t[0]<.97]; print('not trivial',len(ok)); g={round(t[0],3) for t in ok}; print('different outcomes (3 digits)',len(g))
    keep=[]; 
    for t in ok:
        if not keep or t[0]>keep[-1][0]*1.05: keep.append(t)
    print('can stand 5% apart, all at once:',len(keep)); 
    near=[(a,b) for a in ok for b in ok if a<b and sum(a[k]!=b[k] for k in (2,3,4))==1]; d=np.array([abs(a[0]-b[0])/max(a[0],b[0]) for a,b in near]); print('pairs that differ in one round',len(near),'| of these more than 5%% apart %.2f'%(d>.05).mean())

# own code: exact mean bill given weights and true key (averaged over bits and ties)
import numpy as np, sys
P,B,K=31,12,961
rest=lambda n:1. if n==0 else n+.5
PR=np.array([2.**-(r+1) for r in range(B)]); 
def allbills(w):
    """bill for every possible true key, averaged over object and tie order"""
    v,inv,cnt=np.unique(np.round(np.log2(np.maximum(w,1e-300)),9),return_inverse=True,return_counts=True)
    inv=inv.ravel(); lev=np.round((v[:,None]-np.arange(B)),9)      # group x position
    fl=lev.ravel(); c=np.repeat(cnt,B); o=np.argsort(-fl,kind='stable'); f=fl[o]; cs=np.concatenate([[0],np.cumsum(c[o])])
    lo=np.searchsorted(-f,-lev-1e-7*1,side='left'); hi=np.searchsorted(-f,-lev+1e-7,side='right')
    above=cs[lo]; eq=cs[hi]-cs[lo]; rank=above+(eq+1)/2
    e=(PR*(rank+np.array([rest(B-r-1) for r in range(B)]))).sum(1)+2.**-B*(rank[:,-1]+1)
    r0=rank[:,0]+rest(B-1)
    return e[inv], r0[inv]
if __name__=='__main__':
    f,f0=allbills(np.full(K,1/K)); print('fresh exact',f[0],'first bit yes:',f0[0])
    # control: brute force with random ties
    g=np.random.default_rng(5); w=np.full(K,.5/K); w[:40]+=.5/40; T=[]
    e,_=allbills(w)
    for _ in range(4000):
        k=700; bits=g.random(B)<.5; W=np.log2(w)[:,None]-np.arange(B)+g.random((K,1))*1e-9
        on=np.flatnonzero(bits); r=on[0] if len(on) else B-1; T.append(1+(W>W[k,r]).sum()+(rest(B-r-1) if len(on) else 1))
    print('control brute',np.mean(T),'+-',np.std(T)/4000**.5,'exact',e[700])
    print('L distinct link keys: cost if no link gives the key, ratio; ratio when first bit is 1')
    best=(0,0);b0=(0,0)
    for L in list(range(1,961)):
        w=np.full(K,.5/K); w[:L]+=.5/L; e,e0=allbills(w); x=e[-1]/f[0]; y=e0[-1]/f0[0]; best=max(best,(x,L)); b0=max(b0,(y,L))
        if L in (1,2,4,16,62,124,248,390,480,700,900,960): print(L,round(e[-1]),round(x,3),round(y,3),'| hit',round(e[0]))
    print('max mean ratio',best,'max ratio at first bit',b0)
    print('s J links distinct | holds | key random (their column) | key random but on no link | share of lives where a link holds by luck | fresh')
    for s,J in ((1,1),(2,1),(8,1),(2,31),(8,31),(64,31)):
        R=[]
        for z in range(1500):
            g=np.random.default_rng([z,s,J,77]); u=g.integers(0,P,2); a=g.integers(1,P,(s,2)); b=g.integers(0,P,(s,2))
            L=[]
            for r in range(s):
                for o in (0,1):
                    for t in range(J): L.append(int((a[r,0]*(u[o]+t)+b[r,0])%P*P+(a[r,1]*(u[1-o]+t)+b[r,1])%P))
            L=np.array(L); c=np.bincount(L,minlength=K); w=.5/K+.5*c/len(L); e,_=allbills(w); no=c==0
            R.append((no.size-no.sum(),e[L].mean(),e.mean(),e[no].mean() if no.any() else np.nan,1-no.mean()))
        m=np.nanmean(R,0); print(s,J,2*s*J,round(m[0]),'|',*(round(x) for x in m[1:4]),'|',round(m[4],3),'| harm all',round(m[2]/f[0]-1,3),'harm true-mislead',round(m[3]/f[0]-1,3),flush=True)

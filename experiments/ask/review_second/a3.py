"""Partly valid link: one half of the key follows a stored rule (right roles, shift), the other half a new line. First 3 domains, exact mean bills.
whole = list of whole links only; parts = list also allows 'only half i follows link l, other half unknown'."""
import numpy as np
from a1 import allbills,P,K
one=np.full(K,1/K)
for s,J in ((2,1),(8,1),(8,31)):
    R=[]
    for z in range(150):
        g=np.random.default_rng([z,s,J,3]); a=g.integers(1,P,(s,2)); b=g.integers(0,P,(s,2)); U=np.stack([g.permutation(P)[:4] for _ in (0,1)],1)
        L=[(r,o,t) for r in range(s) for o in (0,1) for t in range(J)]; L=np.array(L); r,o,t=L.T
        q=int(g.integers(len(L))); h=int(g.integers(2)); na,nb=g.integers(1,P),g.integers(0,P)
        W=np.full(len(L),1/len(L)); H=np.full((2,len(L)),1/len(L)); m=np.array([1/2,1/2]); m3=np.array([1/3,1/3,1/3]); row=[]
        for d in range(4):
            u=U[d]; k=[(a[r,0]*(u[o]+t)+b[r,0])%P,(a[r,1]*(u[1-o]+t)+b[r,1])%P]
            true=[int(k[0][q]),int(k[1][q])]; uo=u[1-o[q]] if h==0 else u[o[q]]; true[1-h]=int((na*uo+nb)%P); key=true[0]*P+true[1]
            lk=np.bincount(k[0]*P+k[1],W,K); p0=np.outer(np.bincount(k[0],H[0],P),np.full(P,1/P)).ravel(); p1=np.outer(np.full(P,1/P),np.bincount(k[1],H[1],P)).ravel(); hp=(p0+p1)/2
            w=m[0]*one+m[1]*lk; v=m3[0]*one+m3[1]*lk+m3[2]*hp; row+= [allbills(w)[0][key],allbills(v)[0][key]]
            m=m*[1/K,lk[key]]; m/=m.sum(); m3=m3*[1/K,lk[key],hp[key]]; m3/=m3.sum()
            W=W*((k[0]==true[0])&(k[1]==true[1])); W=W/W.sum() if W.sum() else W
            wh=[p0[key],p1[key]]
            for i in (0,1): H[i]=H[i]*(k[i]==true[i])
            tot=H.sum(); H=H/tot*2/1 if tot else H
            H=H/ (H.sum()/2) if tot else H
        R.append(row)
    m=np.mean(R,0).round(); print(s,J,'whole links only, domains 1-4',m[0::2],'| parts allowed',m[1::2],'| fresh 1452')

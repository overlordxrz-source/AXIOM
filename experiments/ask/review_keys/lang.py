# own language: bottom-up over distinct value tables, exact integer counts of expressions, counting the combinations made
import numpy as np
from collections import Counter
P=31
def build():
    S={1:Counter()}; S[1][bytes(range(P))]+=1
    for c in range(P): S[1][bytes([c]*P)]+=1
    comb={}
    for n in (3,5,7):
        S[n]=Counter(); comb[n]=0
        for a in range(1,n-1,2):
            A=S[a]; G=S[n-1-a]; gk=np.array([list(k) for k in G]); gc=list(G.values())
            for f,cf in A.items():
                f=np.frombuffer(f,np.uint8).astype(int)
                for v in ((f+gk)%P,(f-gk)%P,(f*gk)%P):
                    comb[n]+=len(gk); b=v.astype(np.uint8).tobytes()
                    for i,c in enumerate(gc): S[n][b[i*P:i*P+P]]+=cf*c
    return S,comb
def pool(S,top):
    w=Counter(); ns=[n for n in S if n<=top]
    for n in ns:
        t=sum(S[n].values())
        for k,c in S[n].items(): w[k]+=c/t/len(ns)
    return np.array([list(k) for k in w]),np.array(list(w.values()))
if __name__=='__main__':
    S,comb=build()
    for n in S: print(n,'expr',sum(S[n].values()),'functions',len(S[n]),'combos',comb.get(n))
    print('combos to 5',comb[3]+comb[5],'to 7',sum(comb.values()))
    u=np.arange(P)
    fam={'const':{bytes([b]*P) for b in range(P)}}
    for nm,e in (('line',1),('square',2),('cube',3)): fam[nm]={bytes(((a*u**e+b)%P).astype(np.uint8)) for a in range(1,P) for b in range(P)}
    for t in (3,5,7):
        F,p=pool(S,t); keys=[bytes(f.astype(np.uint8)) for f in F]
        print('top',t,len(F),{k:(sum(x in v for x in keys),round(sum(q for x,q in zip(keys,p) if x in v),4)) for k,v in fam.items()})
        d=dict(zip(keys,p))
        for k in ('line','square','cube'):
            q=np.array([d.get(x,0) for x in fam[k]]); print('   ',k,'covered',(q>0).mean().round(3),'median bits per half',np.round(-np.log2(np.median(q)),2) if np.median(q)>0 else None, 'uniform in class',round(np.log2(930),2))

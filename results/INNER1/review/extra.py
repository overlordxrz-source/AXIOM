"""how early could the fault be seen without links; the registered control under each measure; halves of the links"""
import numpy as np
from own import *
B=np.load(I+'bare.npy',mmap_mode='r'); wb=place(tfidf(T['bare']))<=5; X=np.array(B[:,42],dtype=float); z=lambda X:(X-X.mean(0))/(X.std(0)+1e-9)
a,b=place(cos(X))<=5,place(cos(z(X)))<=5
v=((X-X.mean(0))**2).sum(0); top=int(v.argmax()); C=X-X.mean(0); L=(C**2).sum(1); sh=C[:,top]**2/L
print('component',top,'| its share per text: median %.2f, above one half in %d of 206 texts'%(np.median(sh),(sh>.5).sum()))
ln=np.array([len(t.split()) for t in T['bare']]); lt=np.array([len(t) for t in T['bare']]); print('correlation of this component with 1/(number of words) %.2f, with number of letters %.2f'%(np.corrcoef(X[:,top],1/ln)[0,1],np.corrcoef(X[:,top],lt)[0,1]))
rng=np.random.default_rng(5); s=rng.permutation(len(dec)); 
for h in(s[:40],s[40:]):
    d=[int(b[links[dec[i]]].sum())-int(wb[links[dec[i]]].sum()) for i in h]; print('half of the links: divided better',sum(x>0 for x in d),'words better',sum(x<0 for x in d))
print('partner itself in first place: words',int((place(tfidf(T['bare']))==1)[decs].sum()),'plain cosine',int((place(cos(X))==1)[decs].sum()),'divided',int((place(cos(z(X)))==1)[decs].sum()))

import numpy as np, math
from own import *
z=lambda X:(X-X.mean(0))/(X.std(0)+1e-9); B=np.load(I+'bare.npy',mmap_mode='r'); wb=place(tfidf(T['bare']))<=5; b=place(cos(z(np.array(B[:,42],dtype=float))))<=5
def t(cs):
    d=[int(b[links[c]].sum())-int(wb[links[c]].sum()) for c in cs]; u,v=sum(x>0 for x in d),sum(x<0 for x in d); return u,v,round(sum(math.comb(u+v,k) for k in range(u,u+v+1))/2**(u+v),5)
print('all 103 links',t(list(links)),'| deciding without 007 and 181',t([c for c in dec if c not in('007','181')]),'| deciding links whose names are not alike (57)',end=' ')
import json; al={Q[q]['card'] for q in json.load(open(P+'MATCH1/alike_names.json'))['first']}; print(t([c for c in dec if c not in al]),'sides',int(b[[i for c in dec if c not in al for i in links[c]]].sum()),'against',int(wb[[i for c in dec if c not in al for i in links[c]]].sum()),'of 114')

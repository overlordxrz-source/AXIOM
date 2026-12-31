"""Point 1: whole table again with own reader, own pair count. Point 5: other readers and ranges."""
from core import *; import re
D,V=load(); g,y,sub=cols(D); rows=[]
for h,m in cases(g,y):
    te=g==h; tr=~te; t=y==m; p=newton(V[tr],t[tr],balance(g[tr],t[tr])); s=V[te]@p[:-1]; a,b=auc(s,t[te],sub[te])
    c=V[tr][t[tr]].mean(0)-V[tr][~t[tr]].mean(0); a2,b2=auc(V[te]@c,t[te],sub[te])
    # macro over subfields: each subfield with >=5 the same weight
    mac=[(lambda q:q[0]/q[1])(auc(s[sub[te]==x],t[te][sub[te]==x],sub[te][sub[te]==x])) for x in np.unique(sub[te]) if (t[te]&(sub[te]==x)).sum()>=5 and (~t[te]&(sub[te]==x)).sum()>=5]
    rows.append((h,m,a/b,a2/b2,np.mean(mac) if mac else np.nan))
ref={}
for l in open(ROOT/"results/SAMEWAY/fresh.log",encoding="utf-8"):
    q=re.match(r"(\w+)\s+(.+?)\s+\d+  other fields: meaning ([\d.]+)",l)
    if q: ref[q[1],q[2]]=float(q[3])
A=np.array([r[2:] for r in rows]); M=[r[1] for r in rows]; G=np.array([r[0] for r in rows]); print(len(rows),"cases; largest difference from their log",max(abs(r[2]-ref[r[0],r[1]]) for r in rows))
print("mean [reader, mean difference, subfields equal]",np.nanmean(A,0).round(3)); print("range by methods",ci(A[:,0],M).round(3)); print("range by groups",ci(A[:,0],G).round(3),"range by drawing cases",ci(A[:,0],np.arange(len(A))).round(3)); print("> .55:",(A[:,0]>.55).sum())
ms=np.unique(M); pm=sorted((A[np.array(M)==m,0].mean(),m) for m in ms); print("by method:",[(m,round(float(v),3)) for v,m in pm]); print("without best five methods",A[~np.isin(M,[m for _,m in pm[-5:]]),0].mean().round(3))
k=np.isin(M,list(CLEAN)); print("clean methods",k.sum(),"cases",A[k,0].mean().round(3),ci(A[k,0],np.array(M)[k]).round(3),"others",A[~k,0].mean().round(3))

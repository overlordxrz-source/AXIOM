"""After seeing results: is the share of the own field's score inflated by small own-field training sets? And what the identical sentences are."""
from core import *; import collections
R=[]
for l in open(ROOT/"results/SAMEWAY/fresh.log",encoding="utf-8"):
    q=re.match(r"(\w+)\s+(.+?)\s+(\d+)  other fields: meaning ([\d.]+) words ([\d.]+) \| own field: meaning ([\d.]+)",l)
    if q: R.append((q[2],int(q[3]),float(q[4]),float(q[6])))
n=np.array([r[1] for r in R]); A=np.array([r[2:] for r in R]); M=np.array([r[0] for r in R]); f=lambda a:(a[:,0].mean()-.5)/(a[:,1].mean()-.5)
for lo,hi in ((30,100),(100,400),(400,601)): k=(n>=lo)&(n<hi); print(f"own papers {lo}-{hi-1}: cases {k.sum()} other {A[k,0].mean():.3f} own {A[k,1].mean():.3f} share {f(A[k]):.2f}",ci(A[k],M[k],f=f).round(2))
D,V=load(); g,y,sub=cols(D); T=collections.defaultdict(list)
for i,d in enumerate(D): T[re.sub(r"\W+"," ",d[3].lower())].append(i)
G=[v for v in T.values() if len(v)>1]; print("groups of identical sentences",len(G),"across field groups",sum(len({g[i] for i in v})>1 for v in G)); [print(len(v),D[v[0]][3][:80]) for v in sorted(G,key=len)[-6:]]

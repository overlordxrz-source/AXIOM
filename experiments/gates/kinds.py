"""GATES1: classes of helpers (3 inputs, up to swapping and inverting inputs and output), and the reading. python experiments/gates/kinds.py list | read"""
import sys, itertools as it, collections, numpy as np
def variants(h):
    out=set()
    for p in it.permutations(range(3)):
        for neg in range(8):
            t=0
            for i in range(8):
                j=i^neg; k=sum(((j>>p[b])&1)<<b for b in range(3)); t|=((h>>k)&1)<<i
            out|={t,255^t}
    return frozenset(out)
K=sorted({min(variants(h)):variants(h) for h in range(256)}.items())
def deps(h): return [b for b in range(3) if any(((h>>i)^(h>>(i^(1<<b))))&1 for i in range(8))]
if sys.argv[1]=='list': print(*[k for k,v in K if len(deps(k))>=2]); sys.exit()
A=lambda n:np.array([int(x) for x in open(f'scratch/gates/L_{n}.txt')]); B=A('none'); assert len(B)==65536 and B.min()==0
NAME={}
def nm(k):
    for t,s in ((0x88,'and'),(0x66,'xor'),(0x80,'and of 3'),(0x96,'xor of 3'),(0xE8,'majority'),(0xCA,'choice (if a then b else c)'),(0xA8,'a and (b or c)'),(0x28,'a and (b xor c)'),(0x81,'all equal'),(0x68,'exactly 2 of 3 ... '),(0x16,'exactly 1 of 3')):
        if t in dict(K)[k]: return s
    return f'class {k}'
ks=[k for k,v in K if len(deps(k))>=2]; D={k:A(k) for k in ks}; f3=[sum((((i>>0)&1)|(((i>>1)&1)<<1)|(((i>>2)&1)<<2) and 0) for i in range(1)) for _ in range(1)]
def cost3(h): return int(B[sum(((h>>(i&7))&1)<<i for i in range(16))])
print('helper kinds in all (0 to 3 inputs):',len(K),'| with at least two inputs:',len(ks)); print('kind | gates to define | functions it shortens | mean saving there | functions it shortens with the definition charged to that one function | largest saving, charged')
best=np.full(65536,99); bestc=np.full(65536,99); help_=[]
for k in ks:
    d=B-D[k]; assert d.min()>=0; c=cost3(k); e=d-c; best=np.minimum(best,D[k]); bestc=np.minimum(bestc,D[k]+c); help_.append((d>0).any()); print(f'{nm(k)} | {c} | {(d>0).sum()} ({(d>0).mean():.0%}) | {d[d>0].mean() if (d>0).any() else 0:.1f} | {(e>0).sum()} ({(e>0).mean():.1%}) | {max(e.max(),0)}')
print('best kind per function: shortened, not charged',f'{(best<B).mean():.1%}','| charged to one function',f'{(bestc<B).mean():.1%}'); print('kinds that shorten something:',sum(help_),'of',len(ks))
W={}                                                                                  # one helper kept for a whole field: how many functions until its definition is paid?
for k in ks: s=(B-D[k]).mean(); W[k]=(s,cost3(k)/s if s else np.inf)
b=max(ks,key=lambda k:W[k][0]); print('best single kind for ALL functions:',nm(b),f'mean saving {W[b][0]:.2f} gates per function (mean size {B.mean():.2f}); definition paid after {W[b][1]:.1f} functions')
cls={h:k for k,v in K for h in v}; given=np.zeros(65536,bool); usable=np.zeros(65536,bool); named=np.zeros(65536)
bits=np.array([[(i>>b)&1 for b in range(4)] for i in range(16)])
for f in range(65536):
    if best[f]>=B[f]: continue
    usable[f]=1; t=[(f>>i)&1 for i in range(16)]; found=set()
    for r in (2,3):
        for S in it.combinations(range(4),r):
            R=[b for b in range(4) if b not in S]; col={}
            for i in range(16): col.setdefault(tuple(bits[i][list(S)]),{})[tuple(bits[i][R])]=t[i]
            pats={tuple(sorted(c.items())) for c in col.values()}
            if len(pats)==2:
                p0=min(pats); h=0
                for j in range(8):
                    key=tuple((j>>b)&1 for b in range(r)); h|=(tuple(sorted(col[key].items()))==p0)<<j
                found.add(cls[h])
    named[f]=len(found); given[f]=any(k in D and D[k][f]<B[f] for k in found)
print('functions with a saving helper:',usable.sum(),'| the decomposition test names one that saves:',given.sum(),f'({given.sum()/usable.sum():.1%})')
print('control: parity of 4',B[0x6996],'gates alone,',{nm(k):int(D[k][0x6996]) for k in ks if D[k][0x6996]<B[0x6996]},'named by the test:',bool(given[0x6996]))

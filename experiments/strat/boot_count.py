"""On paper: at which place in the list does search from both ends come, if the list is ordered by a builder that learned its weights from earlier finds?
Builder = weights of choices (which word, which kind of statement, which ending). Place = number of strategies at least as probable. Bits are rounded to 1/4."""
import sys
from math import log2
from collections import defaultdict
from itertools import product
Q=4; KIND=['V1','V2one','V2two','L1','L2']; WORD=['leaf','f','g','PROBLEM','read']; END=['x+item','items','pair']
def bits(w,ch,avail): s=sum(w[a] for a in avail); return round(Q*-log2(w[ch]/s))
def run(w,N):
    def mul(A,B):
        R=defaultdict(int)
        for (n,m),c in A.items():
            for (k,q),d in B.items():
                if n+k<=N: R[n+k,m|q]+=c*d
        return R
    def shift(A,s,m=0,c=1): return {(n+s,q|m):c*v for (n,q),v in A.items() if n+s<=N}
    def expr(leaves,tabs):
        av=WORD if tabs else WORD[:4]; b={x:max(1,bits(w,x,av)) for x in av}; L=round(Q*log2(len(leaves))); T=round(Q*log2(len(tabs))) if tabs else 0
        by=defaultdict(lambda:defaultdict(int)); one=[t for a,t in tabs if a==1]; two=[t for a,t in tabs if a==2]
        for n in range(1,N+1):
            if n==b['leaf']+L:
                for m in leaves: by[n][m]+=1
            for m,c in list(by[n-b['f']].items()) if n-b['f']>0 else []: by[n][m]+=c
            for t in one:
                for m,c in list(by[n-b['read']-T].items()) if n-b['read']-T>0 else []: by[n][m|t]+=c
            for cost,masks in [(b['g'],[0]),(b['PROBLEM'],[0])]+([(b['read']+T,two)] if two else []):
                r=n-cost
                for k in range(1,r):
                    if by[k] and by[r-k]:
                        for m,c in list(by[k].items()):
                            for q,d in list(by[r-k].items()):
                                for t in masks: by[n][m|q|t]+=c*d
        return {(n,m):c for n in by for m,c in by[n].items() if c}
    A,B=2,4
    def clear(E,need):
        R=defaultdict(int)
        for (n,m),c in E.items():
            if m&need==need: R[n,m&~(A|B)]+=c
        return R
    tot=defaultdict(int)
    for r in (1,2):
        for seq in product(KIND,repeat=r):
            if not any(k in('L1','L2') for k in seq): continue
            vt=[];it=[];pr=[];P={(bits(w,'n%d'%r,['n1','n2']),0):1}
            for i,k in enumerate(seq):
                bit=8<<i; kb=bits(w,k,KIND)
                if k=='V1': S=shift(clear(expr([A],vt),A),kb); vt=vt+[(1,bit)]
                elif k=='V2one': S=shift(clear(expr([A,B],vt),A|B),kb+Q,0,2); vt=vt+[(1,bit)]
                elif k=='V2two': e=expr([A,B],vt); S=shift(clear(mul(e,e),A|B),kb+Q,0,2); vt=vt+[(2,bit)]
                elif k=='L1': S=shift(clear(expr([A],vt),A),kb); it.append(bit)
                else: S=shift(clear(expr([A,B],vt),A|B),kb); pr.append(bit)
                P=mul(P,S)
            ends=[]; et=expr([1],vt); etx=clear(expr([1,A],vt),1); av=(['x+item','items'] if it else [])+(['pair'] if pr else [])
            for b in it: ends.append(shift(etx,bits(w,'x+item',av)+Q+round(Q*log2(len(it))),b,2))
            for b,c in product(it,it): ends.append(shift(mul(et,et),bits(w,'items',av)+2*round(Q*log2(len(it))),b|c))
            for b in pr: ends.append(shift(et,bits(w,'pair',av)+round(Q*log2(len(pr))),b))
            R=defaultdict(int)
            for e in ends:
                for x,c in mul(P,e).items(): R[x]+=c
            full=sum(8<<i for i in range(r))|1
            for (n,m),c in R.items():
                if m==full: tot[n]+=c
    return tot
def price(w):   # for x: C[x]<-x ; for a,b: M[a,PROBLEM(a,b)]<-b ; for x: propose (x,C[M[x,t]])
    e0=lambda x,tabs: max(1,bits(w,x,WORD if tabs else WORD[:4])); L=Q      # one of two leaves costs one bit
    c=bits(w,'n2',['n1','n2'])+bits(w,'V2two',KIND)+Q+(e0('leaf',0)+L)+(e0('PROBLEM',0)+2*(e0('leaf',0)+L))
    c+=bits(w,'L1',KIND)+e0('leaf',1)                                           # stored after the table: a read is available there
    return c+bits(w,'x+item',['x+item','items'])+Q+e0('read',1)+2*(e0('leaf',1)+L)
def learn(progs,pseudo=1.0):
    w={k:pseudo for k in WORD+KIND+END+['n1','n2']}
    for p in progs:
        for k,c in p.items(): w[k]+=c
    return w
TABLE={'n1':1,'L2':1,'PROBLEM':1,'leaf':3,'pair':1}
FORM={'n2':1,'V2two':1,'g':1,'f':1,'leaf':6,'L1':1,'x+item':1,'read':1}   # a find that writes the formula out in its own words
BOTH={'n2':1,'V2two':1,'PROBLEM':1,'leaf':6,'L1':1,'x+item':1,'read':1}
for name,ps in (('equal weights',[]),('learned from the big table',[TABLE]),('learned from the big table, counted three times',[TABLE]*3),('learned from a formula-writing find (misleading word)',[FORM]),('learned from search from both ends itself (ceiling)',[BOTH])):
    w=learn(ps); c=price(w); t=run(w,c); print(f'{name}: {c/Q:.2f} bits, place at most {sum(v for n,v in t.items() if n<=c):,}, before it {sum(v for n,v in t.items() if n<c):,}',flush=True)

"""How many strategies does a language contain in which the meeting of the two ends is NOT given? Count only, nothing is run.
Statements (at most 3): loop over one or two variables, each over single VALUES (V) or over whole FUNCTIONS (L); store a loop variable under a key; or propose a pair.
Words in keys: f (1 place), g and PROBLEM (2 places), and reading any table stored earlier. Price in size: 1 per loop variable, leaf, word, table read and stored item.
Members: trying all pairs; tabulate the problem for all pairs and look t up; search from both ends. Every table must be used, and t must be used unless all pairs are tried."""
from collections import defaultdict
from itertools import product
N=20
def mul(A,B):
    R=defaultdict(int)
    for (n,m),c in A.items():
        for (k,q),d in B.items():
            if n+k<=N: R[n+k,m|q]+=c*d
    return R
def shift(A,s,m=0,c=1):
    return {(n+s,q|m):c*v for (n,q),v in A.items() if n+s<=N}
def add(*X):
    R=defaultdict(int)
    for A in X:
        for k,c in A.items(): R[k]+=c
    return R
def expr(leaves,tabs):
    """leaves: list of masks; tabs: list of (arity, mask) of value tables. Returns {(size, used mask): count}"""
    by=defaultdict(lambda:defaultdict(int))
    for m in leaves: by[1][m]+=1
    for n in range(2,N+1):
        for m,c in by[n-1].items():
            by[n][m]+=c                                  # f
            for a,t in tabs:
                if a==1: by[n][m|t]+=c
        for k in range(1,n-1):
            for m,c in by[k].items():
                for q,d in by[n-1-k].items():
                    by[n][m|q]+=2*c*d                    # g, PROBLEM
                    for a,t in tabs:
                        if a==2: by[n][m|q|t]+=c*d
    return {(n,m):c for n in by for m,c in by[n].items()}
T=1; A,B=2,4                                            # masks: t, loop variables; tables from 8 up
KIND=['V1','V2one','V2two','L1','L2']
def clear(E,need):                                       # demand the loop variables, then forget them
    R=defaultdict(int)
    for (n,m),c in E.items():
        if m&need==need: R[n,m&~(A|B)]+=c
    return R
def total(seq):
    vt=[]; items=[]; pairs=[]; P={(0,0):1}
    for i,k in enumerate(seq):
        bit=8<<i
        if k=='V1': S=shift(clear(expr([A],vt),A),2); vt=vt+[(1,bit)]
        elif k=='V2one': S=shift(clear(expr([A,B],vt),A|B),3,0,2); vt=vt+[(1,bit)]
        elif k=='V2two': e=expr([A,B],vt); S=shift(clear(mul(e,e),A|B),3,0,2); vt=vt+[(2,bit)]
        elif k=='L1': S=shift(clear(expr([A],vt),A),2); items.append(bit)
        else: S=shift(clear(expr([A,B],vt),A|B),4); pairs.append(bit)
        P=mul(P,S)
    ends=[{(4,T):1}] if not seq else []                  # all pairs
    et=expr([T],vt); etx=clear(expr([T,A],vt),T)
    for b in items: ends.append(shift(etx,3,b,2))        # for x: propose (x,C[e]) or (C[e],x)
    for b,c in product(items,items): ends.append(shift(mul(et,et),2,b|c))
    for b in pairs: ends.append(shift(et,1,b))
    if not ends: return {}
    R=mul(P,add(*ends)); full=sum(8<<i for i in range(len(seq)))|T
    return {n:c for (n,m),c in R.items() if m==full}
tot=defaultdict(int); by={}
for r in range(0,3):
    for seq in product(KIND,repeat=r):
        x=total(seq); by[seq]=x
        for n,c in x.items(): tot[n]+=c
cum=0
for n in range(1,N+1):
    cum+=tot[n]; print('size',n,'strategies',tot[n],'up to here',cum)
print('sizes: all pairs 4; table of all pairs: 2 loops+key 3+pair 2, then read+t 2 = 9; both ends: 2+3+1+1 =7, 1+1+1 =3, 1+1+1+3 =6, together 16')
for seq in (('L2',),('V2two','L1'),('L1',),('V2one','L1')): print(seq,{n:c for n,c in sorted(by[seq].items()) if n<=16})
print('--- by skeleton, total up to 16, minimal size')
for seq in sorted(by,key=len):
    x={n:c for n,c in by[seq].items() if n<=16}
    if x: print(seq,sum(x.values()),min(x),dict(sorted(x.items())))

# own C2: enumerate GL(5,2) modulo row order through Gaussian elimination, leap by brute force over orders
import itertools, numpy as np
def maj(a,b,c): return int(a+b+c>=2)
F={'I':lambda b,c,d,e:0,'A':lambda b,c,d,e:b*c,'C':lambda b,c,d,e:b*maj(c,d,e),'D':lambda b,c,d,e:b*((c+d+e)%2),
   'G':lambda b,c,d,e:(b+c+d*e)%2,'E':lambda b,c,d,e:(b+c)%2,'F':lambda b,c,d,e:(b+c+d+e)%2}
def rank(vs):
    vs=list(vs);r=0
    for bit in range(5):
        p=next((i for i in range(r,len(vs)) if vs[i]>>bit&1),None)
        if p is None: continue
        vs[r],vs[p]=vs[p],vs[r]
        for i in range(len(vs)):
            if i!=r and vs[i]>>bit&1: vs[i]^=vs[r]
        r+=1
    return r
spec={}
for k,f in F.items():
    v=[1-2*((x&1)^f(*[(x>>j)&1 for j in (1,2,3,4)])) for x in range(32)]
    spec[k]=frozenset(m for m in range(1,32) if sum(v[x]*(-1)**bin(x&m).count('1') for x in range(32)))
def leap(S):   # least over orders of the largest number of new coordinates: bottleneck, computed by threshold closure
    for L in range(1,6):
        seen=0; todo=set(S); ch=True
        while ch:
            ch=False
            for m in list(todo):
                if bin(m&~seen).count('1')<=L: seen|=m; todo.discard(m); ch=True
        if not todo: return L
own={k:leap(s) for k,s in spec.items()}; print('own',own,'max',max(own.values()),'sum',sum(own.values()))
n=0; J={}; better={k:[0,0,0] for k in F}; jb=[0,0,0]; sb=[0,0,0]; good=[]; sums=0
for B in itertools.combinations(range(1,32),5):
    if rank(B)<5: continue
    n+=1; coord={}
    for c in range(32):
        x=0
        for i in range(5):
            if c>>i&1: x^=B[i]
        coord[x]=c
    l={k:leap([coord[m] for m in s]) for k,s in spec.items()}; j=max(l.values()); J[j]=J.get(j,0)+1
    for k in F: better[k][0 if l[k]<own[k] else 1 if l[k]==own[k] else 2]+=1
    jb[0 if j<5 else 1]+=1; s=sum(l.values()); sums+=s; sb[0 if s<17 else 1 if s==17 else 2]+=1
    if j==1: good.append(B)
print('n',n,'joint max leap counts',dict(sorted(J.items())))
print('per function: % better / same / worse than the presented description'); [print(' ',k,[round(100*v/n,1) for v in b]) for k,b in better.items()]
print('largest leap over the seven: better',jb[0],'same',jb[1],'worse 0 ->',round(100*jb[0]/n,1),'% better'); print('sum of leaps: better/same/worse',[round(100*v/n,1) for v in sb],'mean sum',round(sums/n,2),'own 17')
par={k:next(iter(spec[k])) for k in 'IEF'}; print('pure parities as masks',par,'; in every good basis:',all(all(m in B for m in par.values()) for B in good),len(good))

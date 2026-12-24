# own decomposition test: f=g(h(S),R) via cofactor comparison on 16-bit tables; plus variants. gate prices.
import numpy as np, itertools as it
from classes import cl,nd,fd
from read_names import names,ks
def A(k): return np.fromfile(f'out/g_{k}',dtype=np.uint8).astype(int)
B=A(-1); D={k:A(k) for k in ks}; best=np.min([D[k] for k in ks],0); usable=best<B
def nin(f): return sum(any(((f>>i)^(f>>(i^(1<<b))))&1 for i in range(16)) for b in range(4))
def colour(f,S,fixed_other):   # rows: assignments of S -> function of R
    R=[b for b in range(4) if b not in S]; rows=[]
    for a in range(1<<len(S)):
        base=sum(((a>>i)&1)<<S[i] for i in range(len(S)))
        rows.append(tuple((f>>(base|sum(((r>>i)&1)<<R[i] for i in range(len(R)))))&1 for r in range(1<<len(R))))
    return rows
def h3(vals): # vals over 2^r rows -> 3-input table
    r=len(vals); return sum(vals[j%r]<<j for j in range(8))
cnt=dict(names_any=0,names_saving=0,saving4=0,use4=0,use3=0,saving3=0,cof=0,overlap=0,first_named_is_best=0)
bestnamed=0
for f in range(65536):
    if not usable[f]: continue
    n4=nin(f)==4; cnt['use4' if n4 else 'use3']+=1; F=set(); O=set(); C=set()
    for r in (2,3):
        for S in it.combinations(range(4),r):
            rows=colour(f,S,None); u=sorted(set(rows))
            if len(u)==2: F.add(fd(h3([int(x==u[1]) for x in rows])))
            if r==3: # overlap: h(S), and any one or two variables of S reused outside: rows two-valued within each value of reused variable(s)
                C.add(fd(h3([x[0] for x in rows]))); C.add(fd(h3([x[1] for x in rows])))
                for q in range(3):
                    g0=[sorted({rows[j] for j in range(8) if (j>>q)&1==v}) for v in (0,1)]
                    if all(len(g)<=2 for g in g0):
                        for flip in (0,1):
                            F1=[]
                            for j in range(8):
                                v=(j>>q)&1; F1.append((rows[j]==g0[v][-1])^(flip&v) if len(g0[v])==2 else 0)
                            O.add(fd(h3([int(x) for x in F1])))
    sv=lambda X:any(k in D and D[k][f]<B[f] for k in X)
    if any(k in D for k in F): cnt['names_any']+=1
    s=sv(F); cnt['names_saving']+=s; cnt['saving4' if n4 else 'saving3']+=s
    cnt['overlap']+=sv(F|O); cnt['cof']+=sv(C)
    bestnamed+= any(k in D and D[k][f]==best[f] for k in F)
U=usable.sum(); print('usable',U,{k:(int(v),f'{v/U:.2%}') for k,v in cnt.items()}); print('names a best-possible helper',bestnamed,f'{bestnamed/U:.2%}')
print('4-input share', cnt['saving4']/cnt['use4'],'<=3-input',cnt['saving3']/max(1,cnt['use3']))
for k in ks: print('always answer',names[k],'saves on',f'{((D[k]<B)&usable).sum()/U:.2%}','is best on',f'{((D[k]==best)&usable).sum()/U:.2%}')
print('helpers that save, per usable function: mean',np.mean([sum(D[k][f]<B[f] for k in ks) for f in np.flatnonzero(usable)]))

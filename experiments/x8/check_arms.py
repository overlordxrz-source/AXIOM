# controls for arms.py: (1) L-flat/NN one-edit finds a planted one-edit variant; (2) L-rel == L-norel reachable set; (3) scorer ranks the learned rule first on a repeat
import sys; sys.path.insert(0,'experiments/x8')
import numpy as np, arms, dsl, engine
from train_families import FAMILIES
F=FAMILIES['T3']; T=arms.Task(F,'T3',np.random.default_rng(5)); I=T.val[0]; at=list(I['attrs'])
good=dsl.REFERENCE['T3']; R2=dsl.REFERENCE['T2']
print('flat from T2 (edit ratio->vec) solves T3:', arms.reuse(T,[R2],True)['found'], '| no edits:', arms.reuse(T,[R2],False)['found'])
L={k:arms.Library(k,0) for k in('rel','norel')}
for k in L: [L[k].add(dsl.REFERENCE[f]) for f in('T1','T2','T6')]
b=[set(L[k].bound(I)) for k in L]; print('same bound fragments:', b[0]==b[1], len(b[0]))
imp=arms.Task(F,'T3',np.random.default_rng(6)); imp.vo=[o-1 for o in imp.vo]
r=[arms.search(imp,tuple(L[k].bound(I)),k,L[k].scorer(),5,10**6) for k in L]; print('impossible optima: found',[x['found'] for x in r],'candidates equal at full enumeration:',r[0]['cands']==r[1]['cands'],r[0]['cands'])
F2=FAMILIES['T2'];T2=arms.Task(F2,'T2',np.random.default_rng(7))
for k in L: x=arms.search(T2,L[k].bound(T2.val[0]),k,L[k].scorer()); print(k,'repeat of T2 evals',x['evals'],'size',x['size'])

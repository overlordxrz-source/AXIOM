"""Critic: size 14 again, 12 fresh draws per case (labels) against the committed 3 draws. Same methods and measures."""
import json,random
from natural_run import *
import natural_run
N,N0,I=20,10,6; rows=[]; mean=lambda X:[sum(c)/len(c) for c in zip(*X)]
for field,L in FIELDS.items():
    for F in L:
        for d in(0,1):
            for worth in('free','tied'):
                R=[];R0=[];ms=[]
                for s in range(I):
                    sd=random.Random(f'{F.__name__}{d}{worth}{s+100}').randrange(10**8)
                    f=make(F,sd,N,d,worth); r=runall(f); o=[r[m][0] for m in('table','middle','cutoff') if r[m][0] is not None]; assert len(set(o))<=1
                    if not o: continue
                    R.append({m:(r[m][0]/o[0] if r[m][0] is not None else None,r[m][1]) for m in M})
                    g=make(F,sd+1,N0,d,worth); q=runall(g); b=q['table'][0]; R0.append({m:(q[m][0]/b,q[m][1]) for m in M}); ms.append(measure(g,random.Random(s)))
                rows.append(dict(field=field,prob=F.__name__,d=d,worth=worth,big=R,small=R0,meas=mean(ms),look=[0]))
json.dump(rows,open('fresh20.json','w'))

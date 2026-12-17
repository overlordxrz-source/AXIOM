from lib import *
from experiments import x4b_run as R, x4a_run as A
for t in ('add','neg','sub','isotope'):
    for s in (5401,5402): assert (table(t,s)==R.table(t,s)).all()
for a,b in zip(parts(5401),A.parts(5401)): assert (a==b).all()
L=[json.loads(l) for l in open(ROOT+'X4b/main/run.jsonl')]
for law,b,t,s,j in (('sum',5100,'add',5401,0),('diff',5307,'sub',5402,1)):
    r=next(r for r in L if r['kind']=='fit' and (r['law'],r['body'],r['table'],r['target'],r['start'])==(law,b,t,s,j)); t0=time.time(); q,_=fit(load(B4(law,b)),table(t,s),s,j,False)
    print(law,b,t,s,j,'mine',q['val'],q['un'],q['ran'],'log',r['val'],r['unmirrored'],r['ran'],'sec',round(time.time()-t0,1))
for law,seed in (('sum',5107),('neg',5202),('diff',5304)):
    m,r=R.body(law,seed); from experiments import x2_run as X; print('body replay',law,seed,X.digest(m),r['ran'],r['competence'],next(q['digest'] for q in L if q['kind']=='body' and q['seed']==seed))

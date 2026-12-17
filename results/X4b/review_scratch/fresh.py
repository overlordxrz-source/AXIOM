from lib import *
from experiments import x4b_run as R
out=open(sys.argv[1]+'/fresh.jsonl','x')
for law,seed in (('sum',5180),('neg',5280),('diff',5380)):
    while True:
        m,r=R.body(law,seed); print(json.dumps(r),file=out,flush=True)
        if r['valid']: break
        seed+=1
    for t in ('add','neg','sub'):
        for s in (5411,5412):
            for j in range(3): q,_=fit(m,table(t,s),s,j,False); print(json.dumps(dict(kind='fit',law=law,seed=seed,table=t,target=s,start=j,**q)),file=out,flush=True)
print('{"end":1}',file=out,flush=True)

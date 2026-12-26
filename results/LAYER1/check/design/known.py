import json,collections,numpy as np,sys
sys.path[:0]=['/Users/overlord/Projects/AXIOM/experiments/known']
from match1 import Q,clean
R='/Users/overlord/Projects/AXIOM/results/'; f={k:set(v) for k,v in json.load(open(R+'INNER1/found.json')).items()}; P=json.load(open(R+'LAYER1/plan.json')); D={c['card'] for c in P['cards'] if c['decides']}; print('deciding links that are among the 79 of MATCH1/INNER1',len(D&clean()),'of',len(D))
n=np.array
def per(w): 
    d=collections.Counter()
    for q in Q:
        if q['card'] in D: d[q['card']]+=.5*(q['q'] in f[w])
    return n([d[c] for c in sorted(D)])
for a,b in(('inside plain','words plain'),('inside plain','step 0 plain'),('inside bare','words bare')): x=per(a)-per(b); print(a,'%.3f'%per(a).mean(),b,'%.3f'%per(b).mean(),'sd of the difference per link %.3f'%x.std(ddof=1),'smallest gain seen in 8 of 10: %.1f points'%(100*2.486*x.std(ddof=1)/len(x)**.5))
fn=json.load(open(R+'MATCH1/found_names.json')); print(type(fn), list(fn)[:3] if isinstance(fn,dict) else fn[:5])

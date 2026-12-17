import json,numpy as np,itertools,sys
D=sys.argv[1]
r=[json.loads(l) for l in open(D+'/rival.jsonl')]; f=[x for x in r if x['kind']=='fit']
S={'rotor':[.938,.532,.952,.569]}
for a,t in (('diff','add'),('neg','add'),('diff','sub'),('neg','neg'),('rotor','sub'),('rotor','neg')):
    v=[x['unm'] for x in f if x['law']==a and x['table']==t]; b=np.reshape(v,(4,2)).mean(1); S[a,t]=b; print(a,t,'bodies',b.round(3),'mean',b.mean().round(3),'max fit',round(max(v),3),'>=.9',sum(x>=.9 for x in v))
R=[json.loads(l) for l in open('results/X4a/main/run.jsonl')]; ro=np.array([np.mean([x['unmirrored'] for x in R if x['kind']=='fit' and x['arm']=='rotor' and x['body']==b and x['table']=='Z48']) for b in range(4100,4104)]); print('rotor add',ro,ro.mean())
def pv(a,b):
    v=np.r_[a,b]; return np.mean([v[list(c)].sum()>=sum(a)-1e-12 for c in itertools.combinations(range(len(v)),len(a))])
ra=[np.mean([x['unmirrored'] for x in R if x['kind']=='fit' and x['arm']=='rotor' and x['body']==b and x['table']=='Z48']) for b in range(4100,4108)]
for a in('diff','neg'): print('p 8 rotor bodies over',a,pv(ra,S[a,'add']),'4 v 4',pv(ro,S[a,'add']))

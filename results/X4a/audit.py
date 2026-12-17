"""X4a recount from saved predictions with separate code; post hoc lines labelled."""
import json, itertools, numpy as np
from experiments import x2_run as X
P=np.load('results/X4a/main/predictions.npz'); R=[json.loads(l) for l in open('results/X4a/main/run.jsonl')]; F=[r for r in R if r['kind']=='fit']; N=48
def un(s):
    i=np.random.default_rng(s+1).permutation(N*N); g=np.zeros((N,N),bool); g.flat[i[:int(.4*N*N)]]=True; return ~g & ~g.T, ~g
bad=0; S={}
for r in F:
    T=X.tables(r['target'])[r['table']]; p=P[f"{r['arm']}_{r['body']}_{r['table']}_{r['target']}"].reshape(N,N); u,h=un(r['target']); a=(p==T)[u].mean()
    bad+=abs(a-r['unmirrored'])>1e-6 or abs((p==T)[h].mean()-r['held'])>1e-6; S[r['arm'],r['body'],r['table'],r['target']]=a
print('fits',len(F),'mismatches with log',bad)
B={a:sorted({r['body'] for r in F if r['arm']==a}) for a in ('rotor','line','mid','Z48','untrained','level')}
U=lambda a,t:np.array([np.mean([S[a,b,t,s] for s in (4501,4502)]) for b in B[a]])
def p1(a,b):
    v=np.r_[a,b]; o=a.sum()-1e-12; return np.mean([v[list(c)].sum()>=o for c in itertools.combinations(range(len(v)),len(a))])
r=U('rotor','Z48'); print('Z48 means',{a:round(U(a,'Z48').mean(),3) for a in B}); print('p rotor over',{a:round(float(p1(r,U(a,'Z48'))),5) for a in ('mid','untrained','line','level')})
print('P2 ratio %.3f (needs .5); P3 gap %.3f; P4 gap %.3f'%(r.mean()/U('Z48','Z48').mean(),r.mean()-U('rotor','Z2xZ24').mean(),r.mean()-U('line','Z48').mean()))
for t in ('Z48','Z2xZ24'): print('rotor single fits',t,{b:[round(float(S['rotor',b,t,s]),3) for s in (4501,4502)] for b in B['rotor']})
print('post hoc: fits with unmirrored >= .9 on Z48',{a:sum(S[a,b,'Z48',s]>=.9 for b in B[a] for s in (4501,4502)) for a in B},'of 16 (level 8)')
g=np.random.default_rng(0); d=[g.choice(r,8).mean()-g.choice(U('mid','Z48'),8).mean() for _ in range(20000)]; print('post hoc bootstrap 95%% for rotor minus mid: %.2f to %.2f'%tuple(np.quantile(d,[.025,.975])))

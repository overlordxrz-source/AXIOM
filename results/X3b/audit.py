"""Recount of X3b with separate code; post hoc items labelled."""
import json, numpy as np
R=[json.loads(l) for l in open('results/X3b/main/run.jsonl')]
B={r['seed']:r for r in R if r['kind']=='body'}; ok=[b for b in B if B[b]['held']>=.99]
print('body held',{b:round(B[b]['held'],3) for b in B})
F=[r for r in R if r['kind']=='fit' and r['body'] in ok]; T=sorted({(r['table'],r['target']) for r in F})
tr=lambda r,k:max(v for s,v in r['curve'] if s<=k)
def rk(v): v=np.array(v); return np.array([(v<x).sum()+((v==x).sum()+1)/2 for x in v])
for t in ('Z48','Z4xZ12'):
    q=[r for r in F if r['table']==t]; print(t,'trial rho',{k:round(np.corrcoef(rk([tr(r,k) for r in q]),rk([r['held'] for r in q]))[0,1],3) for k in (250,500,1000)},'finished by step 500:',sum(r['ran']<=500 for r in q),'of',len(q))
for k in (250,500,1000):
    sel=[];best=[];mean=[];cost=[]
    for x in T:
        q=sorted([r for r in F if (r['table'],r['target'])==x],key=lambda r:(-tr(r,k),r['body'])); sel.append(q[0]['held']); best.append(max(r['held'] for r in q)); mean.append(np.mean([r['held'] for r in q]))
        cost.append(sum(min(r['ran'],k) for r in q)+max(0,q[0]['ran']-k))
    print('trial',k,'' if k==500 else '(post hoc)','selected %.3f best %.3f average %.3f steps %.0f'%(np.mean(sel),np.mean(best),np.mean(mean),np.mean(cost)),'min selected %.3f'%min(sel))
print('single body steps',round(np.mean([r['ran'] for r in F])))
g=np.random.default_rng(0)
for m in (1,2,3,5,len(ok)):                       # post hoc: how many bodies are needed
    v=[]
    for _ in range(2000):
        S=set(g.choice(ok,m,replace=False)); x=T[g.integers(len(T))]
        v.append(min([r for r in F if r['body'] in S and (r['table'],r['target'])==x],key=lambda r:(-tr(r,500),r['body']))['held'])
    print('post hoc, library of',m,'mean selected %.3f, share >=.9 %.2f'%(np.mean(v),np.mean(np.array(v)>=.9)))
Q=[B[b]['Q'] for b in ok]
for t in ('Z48','Z4xZ12'): print('Q against body mean on',t,round(np.corrcoef(rk(Q),rk([np.mean([r['held'] for r in F if r['body']==b and r['table']==t]) for b in ok]))[0,1],3))

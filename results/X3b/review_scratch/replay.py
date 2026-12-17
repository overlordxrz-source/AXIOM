import json,time,numpy as np,torch
from experiments import x2_groups as G, x2_run as X, x2b_run as B
from experiments.x3_run import readout
torch.set_num_threads(1); N=48; t0=time.time()
def rows(p): return [json.loads(l) for l in open(p)]
A=rows('results/X3b/main/run.jsonl'); C=rows('results/X3/main/run.jsonl')
def fits(m,s,t,ref):
    for p in m.parameters(): p.requires_grad_(False)
    T=X.tables(s)[t]; tr,te=G.split(N,.3,s+1); k=len(tr)//3; assert not set(tr)&set(te)
    torch.manual_seed(s+5); E=torch.nn.Parameter(torch.randn(N,128)/128**.5); r=B.learn(m,T,tr[k:],tr[:k],te,[E],2000,0.,E)
    print('fit',s,t,{k:r[k]==ref[k] for k in('held','val','fit','step','ran','curve')},r['held'],flush=True); return E
m=G.Net(N); m.load_state_dict(torch.load('results/X3b/main/body_3410.pt')); print('saved 3410 digest',X.digest(m))
for t,s in(('Z48',3502),('Z4xZ12',3504)): fits(m,s,t,next(r for r in A if r['kind']=='fit' and (r['body'],r['table'],r['target'])==(3410,t,s)))
for b,RR in((3302,C),(3410,A)):
    torch.manual_seed(b); m=G.Net(N); T=G.cyclic(N); tr,te=G.split(N,.5,b); G.fit(m,T,tr,te,3000,m.parameters(),wd=1.0,every=3000)
    q=next(r for r in RR if r['kind']=='body' and r['seed']==b); ro=readout(m.emb.detach().double().numpy())
    print('body',b,X.digest(m),q['digest'],X.acc(m,T,te)==q['held'],ro==dict(Q=q['Q'],N=q['N'],shares=q['shares']),round(time.time()-t0),flush=True)
    if b==3302:
        E=fits(m,b,'Z48',next(r for r in C if r['kind']=='fit' and r['seed']==b and r['table']=='Z48'))
        p=m(torch.arange(N*N)//N,torch.arange(N*N)%N,E).argmax(1).numpy(); print('final preds equal',(p==np.load('results/X3/main/final_predictions.npz')['3302_Z48']).all())

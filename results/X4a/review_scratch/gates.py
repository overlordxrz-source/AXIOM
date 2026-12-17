import json,numpy as np,itertools,torch
from math import comb
from experiments import x2_run as X, x2_groups as G, x4_src as S
P=np.load('results/X4a/main/predictions.npz'); R=[json.loads(l) for l in open('results/X4a/main/run.jsonl')]; N=48
F=[r for r in R if r['kind']=='fit']; print('fits',len(F),'unique',len({(r['arm'],r['body'],r['table'],r['target']) for r in F}), 'preds',len(P.files))
TT={s:X.tables(s) for s in (4501,4502)}
for s in TT:
  for t in ('Z48','Z2xZ24','D24','isotope'):
    T=TT[s][t]; print(s,t,'latin',all(len(set(T[i]))==48==len(set(T[:,i])) for i in range(48)),'comm',(T==T.T).mean().round(3),end=' | ')
print()
def m(s):
    i=np.random.default_rng(s+1).permutation(N*N); g=np.zeros((N,N),bool); g.flat[i[:int(.4*N*N)]]=True; return ~g&~g.T, ~g
for s in TT: u,h=m(s); print(s,'unmirrored',u.sum(),'diag',np.diag(u).sum(),'held',h.sum(),'mirrored share',1-u.sum()/h.sum())
def pv(a,b):
    v=np.r_[a,b]; A=np.array(list(itertools.combinations(range(len(v)),len(a)))); return (v[A].sum(1)>=np.sum(a)-1e-12).mean()
arms=['rotor','mid','untrained','line','Z48','level']
for name,which in (('unmirrored',0),('held',1),('unmirrored, no diagonal',2)):
    V={}
    for r in F:
        mk=m(r['target'])[0 if which==2 else which].copy()
        if which==2: np.fill_diagonal(mk,False)
        T=TT[r['target']][r['table']]; p=P[f"{r['arm']}_{r['body']}_{r['table']}_{r['target']}"].reshape(N,N); V[r['arm'],r['body'],r['table'],r['target']]=(p==T)[mk].mean()
    B={a:sorted({k[1] for k in V if k[0]==a}) for a in arms}
    q=lambda a,t,ss=(4501,4502):np.array([np.mean([V[a,b,t,s] for s in ss]) for b in B[a]])
    ro=q('rotor','Z48'); print('==',name,{a:round(q(a,'Z48').mean(),4) for a in arms},{a:round(q(a,'Z2xZ24').mean(),4) for a in arms})
    print(' p',{a:round(pv(ro,q(a,'Z48')),5) for a in ('mid','untrained','line')},'P2 ratio',ro.mean()/q('Z48','Z48').mean(),'P3',ro.mean()-q('rotor','Z2xZ24').mean(),'P4',ro.mean()-q('line','Z48').mean())
    for s in TT: print('  target',s,{a:round(q(a,'Z48',(s,)).mean(),3) for a in arms},'p mid',round(pv(q('rotor','Z48',(s,)),q('mid','Z48',(s,))),5),'fits>=.9',(q('rotor','Z48',(s,))>=.9).sum())
    if which==0:
        g=np.random.default_rng(0); z=q('Z48','Z48'); d=[g.choice(ro,8).mean()/g.choice(z,8).mean() for _ in range(20000)]; print('bootstrap ratio P2',np.quantile(d,[.025,.5,.975]),'P(>=.5)',np.mean(np.array(d)>=.5))
        print('max Z2xZ24 fit rotor',max(v for k,v in V.items() if k[0]=='rotor' and k[2]=='Z2xZ24'),'max body mean',q('rotor','Z2xZ24').max())
print('P5 max val',max((r['val'],r['arm'],r['table']) for r in F if r['table'] in('D24','isotope')))
for a in arms: f=[r for r in F if r['arm']==a and r['table']=='Z48']; print(a,'fit-acc',np.round(sorted(r['fit'] for r in f),2),'mean held',round(np.mean([r['held'] for r in f]),3),'steps ran',sorted(r['ran'] for r in f), 'still rising last 500:',round(np.mean([r['curve'][-1][1]-r['curve'][-3][1] for r in f if len(r['curve'])>2]),3), 'best at last',sum(r['step']==r['ran'] for r in f))
for a in arms:
    n=[]
    for b in B[a]:
        net=torch.load(f'results/X4a/main/body_{a}_{b}.pt'); n.append([float(sum((v**2).sum() for k,v in net.items() if k!='emb')**.5), float(net['mlp.2.weight'].norm()), float(net['pos'].norm())])
    print(a,'norms body/mlpout/pos',np.round(np.mean(n,0),2))

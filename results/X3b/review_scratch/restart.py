import json,sys,time,numpy as np,torch
from torch.nn import functional as F
from experiments import x2_groups as G, x2_run as X
torch.set_num_threads(1); D=sys.argv[1]; N=48
rec={(r['body'],r['table'],r['target']):r for r in map(json.loads,open('results/X3b/main/run.jsonl')) if r['kind']=='fit'}
TG=[(t,s) for t in('Z48','Z4xZ12') for s in range(3501,3505)]
def acc(m,T,i,E):
    with torch.no_grad(): return (m(torch.tensor(i//N),torch.tensor(i%N),E).argmax(1)==torch.tensor(T.reshape(-1)[i])).float().mean().item()
def adv(m,st,T,fit,val,te,upto):
    x,y,z=torch.tensor(fit//N),torch.tensor(fit%N),torch.tensor(T.reshape(-1)[fit])
    while st['s']<upto and not st['done']:
        l=F.cross_entropy(m(x,y,st['E']),z); st['o'].zero_grad(); l.backward(); st['o'].step(); st['s']+=1
        if st['s']%250==0:
            v=acc(m,T,val,st['E']); st['curve'].append([st['s'],round(v,4)])
            if st['best'] is None or v>st['best'][0]: st['best']=(v,acc(m,T,te,st['E']),st['s'])
            st['done']=v>=.95
out=open(D+'/restart.jsonl','a'); t0=time.time()
for b in map(int,sys.argv[2].split(',')):
    m=G.Net(N); m.load_state_dict(torch.load(f'results/X3b/main/body_{b}.pt'))
    for p in m.parameters(): p.requires_grad_(False)
    for t,s in TG:
        T=X.tables(s)[t]; tr,te=G.split(N,.3,s+1); k=len(tr)//3; val,fit=tr[:k],tr[k:]; S=[]
        for j in range(9):
            torch.manual_seed(s+5+1000*j); E=torch.nn.Parameter(torch.randn(N,128)/128**.5)
            st=dict(E=E,o=torch.optim.AdamW([E],lr=1e-3,weight_decay=0.,betas=(.9,.98)),s=0,best=None,curve=[],done=False)
            adv(m,st,T,fit,val,te,500); S.append(st)
        ctl=S[0]['curve']==rec[b,t,s]['curve'][:len(S[0]['curve'])]
        v5=[q['best'][0] for q in S]; h5=[q['best'][1] for q in S]; i=int(np.argmax(v5)); cost=sum(q['s'] for q in S); a=S[i]['s']; adv(m,S[i],T,fit,val,te,2000); cost+=S[i]['s']-a
        print(json.dumps(dict(body=b,table=t,target=s,control=ctl,pick=i,val500=v5,held500=h5,sel=S[i]['best'],cost=cost,orig=rec[b,t,s]['held'],sec=round(time.time()-t0))),file=out,flush=True)

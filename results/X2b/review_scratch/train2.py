import json,sys,time,numpy as np,torch
from torch.nn import functional as F
torch.set_num_threads(1)
from experiments import x2_groups as G,x2b_run as X
W=sys.argv[1];N=48;out=open(W+'/train2.jsonl','x')
REC={(r['seed'],r['table'],r['frac'],r['arm']):r for r in map(json.loads,open('results/X2b/main/net.jsonl')) if r['kind']=='fit'}
def data(s,name,f):
    T=X.tables(s)[name];p=np.random.default_rng(s+1).permutation(N*N);k=int(f*N*N);tr,te=p[:k],p[k:];return T,tr[k//3:],tr[:k//3],te
class Run:
    def __init__(R,s,name,f,arm,seed,wd=1.,sym=False):
        R.T,R.fit,R.val,R.te=data(s,name,f);torch.manual_seed(seed);R.m=G.Net(N);R.E=None
        if arm=='ALIGN':
            R.m.load_state_dict(torch.load(f'results/X2b/main/A_{s}.pt'))
            for p in R.m.body_parameters():p.requires_grad_(False)
            R.E=torch.nn.Parameter(torch.randn(N,128)/128**.5);ps=[R.E];wd=0.
        else: ps=list(R.m.parameters())
        R.opt=torch.optim.AdamW(ps,lr=1e-3,weight_decay=wd,betas=(.9,.98));R.s=0;R.curve=[];R.best=None
        i=R.fit;a,b=i//N,i%N;z=R.T.ravel()[i]
        if sym:
            t=np.unique(np.concatenate([np.stack([a,b,z],1),np.stack([b,a,z],1)]),axis=0);a,b,z=t.T
        R.n=len(a);R.d=[torch.tensor(v) for v in(a,b,z)]
        R.unm=np.array([ (j%N)*N+j//N not in set(i.tolist()) for j in R.te])
    def ok(R,idx):
        with torch.no_grad(): return (R.m(torch.tensor(idx//N),torch.tensor(idx%N),R.E).argmax(1).numpy()==R.T.ravel()[idx])
    def go(R,to,stop=.95):
        while R.s<to and not(stop and R.best and R.best['val']>=stop):
            l=F.cross_entropy(R.m(R.d[0],R.d[1],R.E),R.d[2]);R.opt.zero_grad();l.backward();R.opt.step();R.s+=1
            if R.s%250==0:
                v=float(R.ok(R.val).mean());h=R.ok(R.te);R.curve.append([R.s,round(v,4),round(float(h.mean()),4),round(float(h[R.unm].mean()),4)])
                if R.best is None or v>R.best['val']:R.best=dict(val=v,held=float(h.mean()),held_unmirrored=float(h[R.unm].mean()),step=R.s)
        return R
def emit(**k):
    k['cpu']=round(time.process_time(),1);print(json.dumps(k),file=out,flush=True)
def same(c,rec): 
    c=[x[:2] for x in c][:len(rec)];return c==rec[:len(c)]
over=lambda:time.process_time()>1700
A=('Z48','Z2xZ24','Z4xZ12');S=(3201,3202,3203)
def scr(job,s,t,f,seed,to,**k):
    r=Run(s,t,f,'SCRATCH',seed,**k).go(to);emit(job=job,seed=s,table=t,best=r.best,ran=r.s,frac=f,opts=k,curve=r.curve[3::4])
scr('P12',3202,'Z48',.4,3207,15000,wd=3.)
scr('P12',3203,'Z4xZ12',.4,3208,15000,wd=3.)
scr('P12',3202,'Z2xZ24',.4,3207,15000,wd=3.)
s=3203
for t in('D24','comm_isotope','near48'):
    rs=[Run(s,t,.4,'ALIGN',s+5+1000*i).go(500) for i in range(9)];c=same(rs[0].curve,REC[s,t,.4,'ALIGN']['curve'])
    tv=[x.best['val'] for x in rs];k=int(np.argmax(tv));p=rs[k].go(2000);emit(job='P8',table=t,control=c,trial_val=[round(v,3) for v in tv],final=p.best,accept=p.best['val']>=.9)
if time.process_time()<450: scr('P13',3201,'Z48',.3,3206,20000,wd=3.)
else: emit(job='P13',skipped=True)
emit(job='end')

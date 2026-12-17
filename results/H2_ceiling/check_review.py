"""Our own check of the H2 ceiling review: two-number rule, free-shape rule, large signals, direct value of memory. Exploratory. Rules written here, not copied."""
import json, numpy as np
from experiments import h2_ceiling as H
M=16; COUNT=[[round(.1*a,1)]*k+[0.]*(8-k) for a in range(1,16) for k in range(1,9)]+[[0.]*8]; G=np.round(np.arange(0,2.01,.1),1)
def count(d): return H.mixture(d,COUNT,(M,))[0]
def free(d,steps=40):
    """Slots independent, any distribution over magnitudes 0..2, fitted by EM to each episode and the 16 before it. Returns E[beta | evidence]."""
    y,s=(d['z']+d['u'])/2,d['sigma']**2/2; q=y[...,None]*G/s[...,None]; L=-G**2/(2*s[...,None])+np.logaddexp(q,-q)-np.log(2); W=np.exp(L-L.max(2,keepdims=True)); p=np.full((len(y),len(G)),1/len(G))
    win=np.stack([np.roll(W,k,0) for k in range(M+1)],1).reshape(len(y),-1,len(G))
    for _ in range(steps): r=win*p[:,None]; r/=r.sum(2,keepdims=True); p=r.mean(1)
    r=W*p[:,None]; r/=r.sum(2,keepdims=True); return (r*G*np.tanh(q)).sum(2)
def run(k,l,seed):
    d=H.generate(seed,l); z=d['z']; i=np.arange(len(z)); g=lambda m:z**2-2*z*m
    def val(s): a=H.choose(s); return np.where(a<0,0.,d['truth'][i,a])
    b=H.mixture(d,H.BROAD,(0,M)); V=dict(fixed=val(g(d['u'])),scale=val(g(H.scale_only(d,M))),scale0=val(g(H.scale_only(d,0))),broad0=val(g(b[0])),broad=val(g(b[1])),count=val(g(count(d))),free=val(g(free(d))))
    c=lambda a,b:H.stats(V[a]-V[b]); return dict(law=k,max=max(l),over_fixed={a:float((V[a]-V['fixed']).mean()) for a in ('scale','broad','count','free')},**{f'{a}-{b}':c(a,b) for a,b in (('broad','count'),('count','scale'),('free','scale'),('broad','scale'),('broad','broad0'),('scale','scale0'))})
def show(name,R):
    w=lambda p:sum(H.win(r[p]) for r in R); lo=lambda p:sum(r[p]['upper']<0 for r in R); print(f'{name}: {len(R)} laws | mean over fixed',{a:round(float(np.mean([r["over_fixed"][a] for r in R])),3) for a in R[0]['over_fixed']},'| wins (losses)',{p:f'{w(p)} ({lo(p)})' for p in R[0] if '-' in p},'| broad-scale mean %.3f worst %.3f'%(np.mean([r['broad-scale']['mean'] for r in R]),min(r['broad-scale']['mean'] for r in R)),flush=True)
L=H.new_laws(); A=[run(k,l,8801+n) for n,(k,l) in enumerate(L.items())]; raw=json.load(open('results/H2_ceiling/run.json'))['laws']
print('registered policies reproduced',all(abs(r['over_fixed'][a]-raw[r['law']]['over_fixed'][a+'16']['mean'])<1e-12 for r in A for a in ('scale','broad')))
show('registered main',[r for r in A if r['law'][:3]!='spa']); show('registered sparse',[r for r in A if r['law'][:3]=='spa'])
F=[]
for s in range(660100,660110):
    for n,(k,l) in enumerate(H.new_laws(s).items()): F.append(dict(run(k,l,s*100+n),seed=s))
show('fresh main',[r for r in F if r['law'][:3]!='spa']); show('fresh sparse',[r for r in F if r['law'][:3]=='spa'])
for a,b in ((0,1.5),(1.5,2),(2,99)): show(f'fresh exponential, largest {a}-{b}',[r for r in F if r['law'][:3]=='exp' and a<r['max']<=b])
print('fresh seeds reaching the 9-of-12 bar, over scale:',{p:sum(sum(H.win(r[p+'-scale']) for r in F if r['seed']==s and r['law'][:3]!='spa')>=9 for s in range(660100,660110)) for p in ('broad','free')},'of 10')
json.dump(dict(registered=A,fresh=F),open('results/H2_ceiling/check_review.json','x'))

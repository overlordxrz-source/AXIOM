"""Scores D1-D8 of diversity.py."""
import json, glob, numpy as np
R=[json.loads(l) for f in sorted(glob.glob('results/X9/diversity_[0-7].jsonl')) for l in open(f)]; H=[r for r in R if r['kind']=='held']; Q=[r for r in R if r['kind']=='acq']
S=sorted({r['seed'] for r in H}); C=sorted({r['c'] for r in H}); arms=list(H[0]['res']); F=['johnson','weitzman','rework']; A={(r['seed'],r['fam'],r['c'],a):100*r['res'][a][0] for r in H for a in arms}; assert len(S)==8
v=lambda a,c,fs=F: np.array([np.mean([A[s,f,c,a] for f in fs]) for s in S])
for n,fs in (('mean of 3',F),('johnson',F[:1]),('weitzman',F[1:2]),('rework',F[2:])):
    print('==',n); print(' '*14+''.join(f'{c:>7d}' for c in C))
    for a in arms: print(f'{a:14s}'+''.join(f'{v(a,c,fs).mean():7.1f}' for c in C))
def d(a,b,c,fs=F): x=v(a,c,fs)-v(b,c,fs); return f'{x.mean():+.1f} +- {2.365*x.std(ddof=1)/8**.5:.1f} ({(x>0).sum()}/8)'
print('\npaired differences at 16 labels, mean of 3 | Johnson')
for a,b in (('phi256w','phi7w'),('phi256w','logs'),('phi256w','expert'),('phi256w','kernel'),('phi256w','random'),('phi256w','phi256'),('phi64_14kw','phi7w'),('phi256_14kw','phi7w'),('phi256w','phi64w')): print(f'  {a} - {b}:',d(a,b,16),'|',d(a,b,16,F[:1]),'| at 4:',d(a,b,4),'| at 64:',d(a,b,64))
def need(s,f,a): return next((c for c in C if A[s,f,c,a]>=95),512)
N={a:{f:float(np.median([need(s,f,a) for s in S])) for f in F} for a in arms}; print('\nmedian labels for 95% (512 = not within 256)'); [print(f'  {a:14s}',N[a]) for a in arms]
hand=('raw','logs','expert','kernel'); w=[v(f'phi{k}w',16).mean() for k in (1,4,16,64,256)]
G=dict(D1=(v('phi256w',16).mean()-v('phi7w',16).mean()>=2,.65),D2=(v('phi256w',16).mean()-v('logs',16).mean()>=2 and (v('phi256w',16)>v('logs',16)).sum()>=7,.5),D3=(v('phi256w',64).mean()>v('expert',64).mean(),.55),D4=(v('phi64_14kw',16).mean()>v('phi7w',16).mean(),.6),
 D5=(v('phi256w',16,F[:1]).mean()>v('logs',16,F[:1]).mean(),.5),D6=(v('phi256w',16).mean()>v('phi256',16).mean(),.6),D7=(all(N['phi256w'][f]<=min(N[h][f] for h in hand)/2 for f in F[1:]),.35),D8=(all(a<b for a,b in zip(w,w[1:])),.7))
for k,(x,p) in G.items(): print(k,bool(x),f'(p={p})')
print('Brier',round(float(np.mean([(p-x)**2 for x,p in G.values()])),3)); print('dropped curriculum keys',[q['dropped'] for q in Q]); print('cost',Q[0]['cost']); print('labels saved at 95%, per family vs best hand-made:',{f:min(N[h][f] for h in hand)-N['phi256w'][f] for f in F})

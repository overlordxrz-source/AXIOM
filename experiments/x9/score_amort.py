"""Scores E1-E9 of amortise.py (written before the run's outcomes existed). Scored arms: 'amortised' = amort16384 unless
K is named; 'hand-made' = logs and expert; means over seeds of per-seed means; intervals over problems within seeds are not used."""
import json,glob,collections,numpy as np
R=[json.loads(l) for f in sorted(glob.glob('results/X9/amortise_[0-9].jsonl')) for l in open(f)]; H=[r for r in R if r['kind']!='acq']; Q=[r for r in R if r['kind']=='acq']; S=sorted({q['seed'] for q in Q}); arms=list(H[0]['res']); C=(2,4,8,16,32,64)
D=collections.defaultdict(list); T=collections.defaultdict(list)
for r in H:
    for a,v in r['res'].items(): D[r['seed'],r['kind'],r['c'],a].append(100*v)
    for a,v in r['t'].items(): T[a].append(v)
m=lambda k,c,a: np.array([np.mean(D[s,k,c,a]) for s in S])
for k,n in (('grammar','unfamiliar keys from the universe (120 per seed)'),('johnson','Johnson (outside the universe)'),('weitzman','Weitzman'),('rework','rework')):
    print('==',n); print(' '*13+''.join(f'{c:>7d}' for c in C)); [print(f'{a:13s}'+''.join(f'{m(k,c,a).mean():7.1f}' for c in C)) for a in arms]
A='amort16384'; g='grammar'; t={a:float(np.median(v)) for a,v in T.items()}; tr=float(np.mean([q['cost'][A]['s'] for q in Q])); be=tr/(t['search']-t[A]) if t['search']>t[A] else float('inf')
print('\nmedian seconds per problem',{a:round(v,5) for a,v in t.items()},'| training s',round(tr),'labels',Q[0]['cost'][A]['labels'],'| break-even problems against the full search',round(be))
for a in ('logs','expert','full_vote','pool16384','pool64','amort64'): d=m(g,16,A)-m(g,16,a); print(f'  {A} - {a} at 16: {d.mean():+.1f} per seed {np.round(d,1)}')
G=dict(E1=(m(g,16,A).mean()-m(g,16,'logs').mean()>=2,.7),E2=(m(g,16,'amort64').mean()<m(g,16,'amort1024').mean()<m(g,16,A).mean(),.65),E3=(m('johnson',16,A).mean()>m('johnson',16,'logs').mean(),.35),E4=(m(g,16,'full_vote').mean()-m(g,16,A).mean()<=2,.5),E5=(m(g,16,'amort64').mean()<m(g,16,'logs').mean(),.5),
 E6=(all(m(g,4,A).mean()-m(g,4,h).mean()>=3 for h in('logs','expert')),.55),E7=(be<=20000,.75),E8=(m(g,16,A).mean()-m(g,16,'swapped').mean()>=10,.9),E9=(m(g,16,'pool16384').mean()>=m(g,16,A).mean(),.6))
for k,(x,p) in G.items(): print(k,bool(x),f'(p={p})')
print('Brier',round(float(np.mean([(p-x)**2 for x,p in G.values()])),3)); assert len(S)==3

import json,numpy as np
from scipy import stats
S=range(6); B=[json.load(open(f'results/X14/B_{s}.json'))['rec'] for s in S]
def ci(v,c=.95): v=np.asarray(v,float); h=stats.t.ppf(.5+c/2,len(v)-1)*stats.sem(v); return f'{v.mean():+.2f} [{v.mean()-h:+.2f},{v.mean()+h:+.2f}] {(v>0).sum()}/{len(v)}'
g=lambda m,q,L:np.array([np.mean([r['r'][m][q] for r in B[s] if r['link'] in L]) for s in S])
print(B[0][0]['r'].keys(), B[0][0]['r']['cut'].keys())
for p in('m','a'):
  for L in(('12',),('02','13'),('03',)):
    print('==',p,L); d=lambda c:.5*(g(c+'1',p+'_t1',L)-g(c+'1',p+'_t2',L)+g(c+'2',p+'_t2',L)-g(c+'2',p+'_t1',L))
    for c in('chain','mid','explicit'): print(f'  {c} own-other {ci(d(c))}')
    print('  direct1 t1-t2',ci(g('direct1',p+'_t1',L)-g('direct1',p+'_t2',L)),'cut',ci(g('cut',p+'_t1',L)-g('cut',p+'_t2',L)),'99%',ci(g('cut',p+'_t1',L)-g('cut',p+'_t2',L),.99))
    print('  chain-mid',ci(d('chain')-d('mid')),' chain-explicit',ci(d('chain')-d('explicit')))
    for m in B[0][0]['r']: print(f'    {m:10s}',*[f'{q}: {g(m,p+"_"+q,L).mean():5.1f} {g(m,p+"_"+q,L).round(0).astype(int).tolist()}' for q in('t1','t2','nat')])
L=('03',); print('near12 endpoints',{m:g(m,'near12',L).round(1).tolist() for m in B[0][0]['r']})
n=[g('chain%d'%k,'m_t%d'%k,L)-g('chain%d'%k,'m_nat',L) for k in(1,2)]; print('own-nat',ci(n[0]),ci(n[1]),ci((n[0]+n[1])/2))

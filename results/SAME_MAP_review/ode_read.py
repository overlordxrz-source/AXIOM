import json,sys; sys.path.insert(0,'.'); from ode_count_own import N,merged
R=[json.loads(l) for l in open('ode_raw.jsonl')]; O=[l.rstrip('\n').split(' | ') for l in open('../STOCKS/ode_matrix.txt') if not l.startswith('END')]
def S(r,x=(),drop=()): return frozenset({merged(h,x) for h in r['hints'] if h not in drop}-{None})
E=[S(r) for r in R]; same=sum(E[i]==frozenset(set(O[r['i']][2].split(','))-{''}) and r['own']==O[r['i']][1] for i,r in enumerate(R)); print('rows read',len(R),'| errors or late',[(r['i'],r['err']) for r in R if r['err']],'| slowest',max(r['sec'] for r in R),'s | rows equal to the matrix',same)
print('N from my rows',N(E)[0]); print('with lie_group',N([S(r,('lie',)) for r in R])[0],'| with the three power series',N([S(r,('series',)) for r in R])[0],'| homogeneous variants apart',N([S(r,('hom',)) for r in R])[0],'| all three',N([S(r,('lie','series','hom')) for r in R])[0])
f=[r for r in R if r['order']==1]; print('first order examples',len(f),'of which lie_group is listed for',sum('lie_group' in r['hints'] for r in f),'; other orders with lie_group',sum('lie_group' in r['hints'] for r in R if r['order']!=1))
T={'2nd_linear_airy','2nd_linear_bessel','2nd_hypergeometric'}; print('without the three that answer with a named function',N([e-T for e in E])[0]); print('hints the authors mark as failing (XFAIL) taken out:',sum(len(r['xfail']) for r in R),'marks, N =',N([S(r,(),set(r['xfail'])) for r in R])[0])
print('examples with their own hint not among the fits',[(r['i'],r['own']) for r in R if r['own'] not in r['hints']])

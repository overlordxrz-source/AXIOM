import json,numpy as np
from scipy.stats import chi2,binom,poisson,hypergeom,gamma
D='/Users/overlord/Projects/AXIOM/results/LINKS1/'; S='/private/tmp/claude-501/s/723110316957/scratchpad/links/'
K={x['card']:x for x in json.load(open(S+'key.json'))}
J={n:{r['card']:r for r in json.load(open(D+f'judge_{n}.json'))} for n in 'ab'}
M=json.load(open(S+'review/mine.json'))
N=np.array([1866,296,486,909,567,1117,2448,291]); n=np.full(8,70)
yes=lambda r:r['fields']==2 and r['own']==1 and r['claim']=='same'
wide=lambda r:r['fields']>=1 and r['own']==1 and r['claim']=='same'
dr=[c for c in K if K[c]['kind']=='drawn']
print('N in key agrees with table:',all(K[c]['N']==N[K[c]['phrase']] and K[c]['n']==70 for c in dr))
def ff(cards,nn=n,Nn=N):
    w=np.array([Nn[K[c]['phrase']]/nn[K[c]['phrase']]/K[c]['times'] for c in cards]); y=w.sum(); v=(w**2).sum(); wm=(Nn/nn).max()
    lo=v/(2*y)*chi2.ppf(.025,2*y*y/v) if len(cards) else 0
    return len(cards),round(y,1),round(lo,1),round((v+wm**2)/(2*(y+wm))*chi2.ppf(.975,2*(y+wm)**2/(v+wm**2)),1)
A=[c for c in dr if yes(J['a'][c]) and yes(J['b'][c])]
sets={'both judges':A,'either judge':[c for c in dr if yes(J['a'][c]) or yes(J['b'][c])],'my strict':M['strict'],
 'both judges + all my borderline':sorted(set(A)|set(M['borderline_two_fields'])),
 'wide: both fields>=1, own, same':[c for c in dr if wide(J['a'][c]) and wide(J['b'][c])],
 'wide: either':[c for c in dr if wide(J['a'][c]) or wide(J['b'][c])],
 'my wide + strict':sorted(set(M['strict'])|{'179'}|set(M['wide_one_field_two_areas_same_own'])),
 'judges: fields=2 at all':[c for c in dr if J['a'][c]['fields']==2 and J['b'][c]['fields']==2]}
for k,v in sets.items(): print(k,ff(v),'per phrase',np.bincount([K[c]['phrase'] for c in v],minlength=8).tolist())
print('accepted',sorted(A)); print('times of accepted',[K[c]['times'] for c in A])
# agreement of the judges
print('same (fields,own,claim):',sum(all(J['a'][c][f]==J['b'][c][f] for f in('fields','own','claim')) for c in dr),'of',len(dr),'; mean |sure diff|',round(np.mean([abs(J['a'][c]['sure']-J['b'][c]['sure']) for c in dr]),3))
print('fields=1 although two different listed fields named, neither maths/statistics:',{j:[c for c in dr if J[j][c]['fields']==1 and J[j][c]['field_a']!=J[j][c]['field_b'] and not {J[j][c]['field_a'],J[j][c]['field_b']}&{'mathematics','statistics'}] for j in 'ab'})
for c in ['197']: print('planted 197:',[(J[j][c]['fields'],J[j][c]['own'],J[j][c]['claim'],J[j][c]['field_a'],J[j][c]['field_b']) for j in 'ab'])
# second method: test inversion with stratified hypergeometric draws, T = weighted estimate; several shapes of where the links sit
rng=np.random.default_rng(1); T=lambda x:(x*N/n).sum(-1); t0=T(np.bincount([K[c]['phrase'] for c in A],minlength=8)); R=200000
shapes={'spread as papers':N/N.sum(),'spread as seen':np.bincount([K[c]['phrase'] for c in A],minlength=8)*N/((np.bincount([K[c]['phrase'] for c in A],minlength=8)*N).sum()),'all in phrase 7 (N=2448)':np.eye(8)[6],'all in phrase 1 (N=1866)':np.eye(8)[0],'half and half in the two largest':(np.eye(8)[0]+np.eye(8)[6])/2}
def tail(tot,s,side):
    k=np.round(tot*s).astype(int); x=np.stack([rng.hypergeometric(k[i],N[i]-k[i],70,R) if k[i]>0 else np.zeros(R,int) for i in range(8)],1); t=T(x); return (t<=t0+1e-6).mean() if side=='hi' else (t>=t0-1e-6).mean()
for nm,s in shapes.items():
    hi=max([t for t in range(70,420,5) if tail(t,s,'hi')>=.025],default=None); lo=min([t for t in range(2,70,2) if tail(t,s,'lo')>=.025],default=None); print('inversion,',nm,': ',lo,'to',hi)
# third method: Bayes, independent Jeffreys priors per phrase
x=np.bincount([K[c]['phrase'] for c in A],minlength=8); 
for a,nm in((.5,'Jeffreys'),(1,'flat')): p=rng.beta(x+a,70-x+(.5 if a==.5 else 1),(400000,8))@N; print('Bayes',nm,np.percentile(p,[2.5,50,97.5]).round())
print('chance of an estimate <= 67.4 if the true number were 450:',{nm:round(float(tail(450,s,'hi')),5) for nm,s in shapes.items()})

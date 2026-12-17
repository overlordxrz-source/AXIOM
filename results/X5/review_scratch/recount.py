import sys; sys.path.insert(0,sys.argv[1]); from lib import *
from collections import defaultdict, Counter
from itertools import combinations
# 1 recompute every logged accuracy
bad=0; mx=0; REC={}
with torch.no_grad():
  for r in fits+ctl:
    q,R=body(r['body'],r['source']); rel=R[r['rel']][0]; T=table(r['table'],r['target']); g,v,u=split(r['target']); k=key(r)
    a=answers(q,rel,r['comp'],SYM[k+'_E'])==T; b=answers(q,rel,r['comp'],q.table(torch.tensor(SYM[k+'_U'])))==T
    got=[a[v].mean(),a[u].mean(),b[v].mean(),b[u].mean()]; log=[r['val'],r['unmirrored'],r['polished']['val'],r['polished']['unmirrored']]
    d=max(abs(x-y) for x,y in zip(got,log)); mx=max(mx,d); bad+=d>1e-6; REC[id(r)]=got+[b.mean()]
print('recount',len(fits),len(ctl),'mismatch',bad,'max diff',mx)
print('bodies',[(b['body'],b['source'],b['competence'],b['ran'],b['valid'],{k:'%.2g'%v for k,v in b['rel_err'].items()}) for b in bodies])
g=defaultdict(list)
for r in fits: g[r['rel'],r['table'],r['target'],r['body']].append(r)
pick={k:max(v,key=lambda r:(r['polished']['val'],r['val'],-r['start'])) for k,v in g.items()}
for rt in sorted({k[:2] for k in pick}):
    c=[v for k,v in pick.items() if k[:2]==rt]; print(rt,len(c),'acc',sum(r['polished']['val']>=.95 for r in c),'best val %.3f'%max(r['polished']['val'] for r in c),'solved',sum(r['polished']['val']>=.95 and r['polished']['unmirrored']>=.95 for r in c))
# 2 strict correspondence
def strict(r,p=None):
    p=perm(r['table'],r['target']) if p is None else p; raw=LAW[r['table']](I[:,None],I); f=np.rint(SYM[key(r)+'_U'].astype(float)[p]*N).astype(int)%N
    return len(set(f))==N and (f[raw]==LAW[r['table']](f[:,None],f[None])).all()
rt=[r for r in fits if r['rel']=='back' and PLACE.get(r['table'])==r['comp']]; A=[r for r in rt if r['polished']['val']>=.95]; B=[r for r in rt if r['polished']['val']<.95]
print('strict hom+bijection: accepted',sum(map(strict,A)),'of',len(A),'| rejected',sum(map(strict,B)),'of',len(B),'| accepted under a random wrong renaming',sum(strict(r,np.random.default_rng(i).permutation(N)) for i,r in enumerate(A)))
def circ(r):
    p=perm(r['table'],r['target']); u=SYM[key(r)+'_U'].astype(float)[p]*N; f=np.rint(u); c=int(f[0])%N; k=int(f[1]-f[0])%N; return k,c,np.abs((u-k*I-c+24)%48-24).max()
C=[circ(r) for r in A]; print('offsets',Counter((r['table'],c[1]) for r,c in zip(A,C)),'max err %.3f'%max(c[2] for c in C),'mean of max %.3f'%np.mean([c[2] for c in C]),'gcd ok',all(np.gcd(c[0],48)==1 for c in C))
# what rejected ones are: number of distinct positions, best homomorphism fraction
print('rejected, polished val (sorted)',sorted(round(r['polished']['val'],2) for r in B)[::-1][:40])
W=lambda t,c,rel='back':[r for r in fits if (r['table'],r['comp'],r['rel'])==(t,c,rel)]
print('free max/mean val, polished max by table,place,rel')
for t in ('add','sub','neg','D24','Z2xZ24','isotope'):
    for rel,c in (('back','none'),('back','y'),('back','z'),('half','y'),('half','z')):
        w=W(t,c,rel)
        if w: print(' ',t,rel,c,'%.3f %.3f %.3f'%(max(r['val'] for r in w),np.mean([r['val'] for r in w]),max(r['polished']['val'] for r in w)))
for t in ('sub','neg'):
    one=lambda rel,c:np.array([np.mean([max((r for r in g[rel,t,s,b] if r['comp']==c),key=lambda r:(r['val'],-r['start']))['unmirrored'] for s in (5601,5602)]) for b in range(5500,5508)])
    a,h,n=one('back',PLACE[t]),one('half',PLACE[t]),one('back','none'); v=np.r_[a,h]; p=np.mean([v[list(c)].sum()>=a.sum()-1e-12 for c in combinations(range(16),8)]); d=a-h
    sg=np.mean([(d*np.array([1 if i>>j&1 else -1 for j in range(8)])).sum()>=d.sum()-1e-12 for i in range(256)])
    print(t,'undo %.3f half %.3f none %.3f'%(a.mean(),h.mean(),n.mean()),'unpaired p %.3g (1/12870=%.3g) paired sign-flip p %.4f'%(p,1/12870,sg),'undo',a.round(2),'half',h.round(2))
    print('  by target free undo',{s:sum(max(r['polished']['val'] for r in g['back',t,s,b])>=.95 for b in range(5500,5508)) for s in (5601,5602)}, 'free acceptance',{s:sum(max(r['val'] for r in g['back',t,s,b])>=.95 for b in range(5500,5508)) for s in (5601,5602)})
P_=dict(H1=.75,H1add=.75,H2=.9,H3=.75,H4=.88,H5=.75,H6=.25,H7=.93); hit=json.load(open(D+'score.json'))['hits']; print('Brier',np.mean([(P_[k]-hit[k])**2 for k in P_]))
print('steps search',sum(r['ran'] for r in fits),sum(r['ran'] for r in ctl),'t',[r['t'] for r in rows if r['kind']=='end'])
m=[r['polished']['val'] for r in fits+ctl]; print('gap',max(x for x in m if x<.95),min(x for x in m if x>=.95)); acc=[r for k,r in pick.items() if r['polished']['val']>=.95]; print('min acc',min(r['polished']['unmirrored'] for r in acc),'exact',sum(r['polished']['unmirrored']==1 for r in acc),'all 2304 exact',sum(REC[id(r)][4]==1 for r in acc))

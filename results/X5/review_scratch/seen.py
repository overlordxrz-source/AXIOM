"""Could the near misses be noticed from the given entries? And do accepted answers on add~2 encode an exact renaming?"""
import sys; A=sys.argv; sys.argv=[A[0],A[1],'none']; sys.path.insert(0,A[1]); D0=A[1]
exec(open(D0+'/near.py').read().split("if sys.argv[2]=='plan'")[0]); exec(open(D0+'/exact.py').read().split("for t in ('add','sub','neg','Z2xZ24'")[0])
g,v,u=split(7701); C=np.argwhere(g)
for n in ('add','add~2','add~5','add~12','add~18','sub~18'):
    R,T,T0=make(n,7701); d=T!=T0; law,P_=solve(T,C); print(n,'altered: all',d.sum(),'given',(d&g).sum(),'fit',(d&g&~v).sum(),'validation',(d&v).sum(),'| elimination from the given 921:',law or 'no law fits (rejects)')
p=np.random.default_rng(77017).permutation(N)
for l in open(D0+'/near2.jsonl'):
    r=json.loads(l)
    if r['pol']<.95 and r['name']!='add~2': continue
    if r['pol']<.9: continue
    x=np.array(r['U'])[p]*N; f=np.rint(x).astype(int)%N; R,T,T0=make(r['name'],7701); h=(f[(I[:,None]+I)%N]==(f[:,None]+f)%N).mean(); k=[k for k in range(1,48) if np.gcd(k,48)==1]; best=min(((np.abs((x-kk*I+24)%48-24)>=.5).sum(),kk) for kk in k)
    print(r['name'],r['body'],r['start'],'val %.3f'%r['pol'],'distinct positions',len(set(f)),'x+y law on clean table kept by rounded positions %.3f'%h,'symbols off by half a step or more from best exact renaming',best[0],'altered-table acc %.3f'%r['unm'])

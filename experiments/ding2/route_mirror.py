"""Mirrored tasks after ROUTE1 (exploratory): same interaction for abd (fits arm ab) and bcd (fits arm bc); beside it the same number split by arm for all four tasks.  python3 experiments/ding2/route_mirror.py"""
import re,math,glob,itertools,statistics as st
t={}
for p in glob.glob('results/DING2/route/mirror_?.txt')+['results/DING2/route1/moves.txt']:
    for l in open(p):
        m=re.match(r'r_(\w+)_(\d+) \| task (\w+) \| step 0.003 \| .95 after (\w+)',l)
        if m: t[m[1],int(m[2]),m[3]]=3010 if m[4]=='None' else int(m[4])
S=sorted({k[1] for k in t}); flip=lambda x:sum(sum(a*b for a,b in zip(x,z))>=sum(x)-1e-12 for z in itertools.product((1,-1),repeat=len(x)))/2**len(x)
for nm,f,g in (('d at the end (abd, bcd)','abd','bcd'),('d in front (dab, dbc), ROUTE1','dab','dbc')):
    A=[math.log(t['ab',s,g]/t['ab',s,f]) for s in S]; B=[math.log(t['bc',s,f]/t['bc',s,g]) for s in S]; x=[a+b for a,b in zip(A,B)]
    print(nm,'| I:',' '.join('%.2f'%v for v in x),'| mean %.2f'%st.mean(x),'| positive',sum(v>1e-9 for v in x),'zero',sum(abs(v)<1e-9 for v in x),'of',len(x),'| p = %.4f'%flip(x),'| factor per arm %.2f'%math.exp(st.median(x)/2))
    for a,v in (('ab',A),('bc',B)): print('   arm',a,'alone: own task faster by a factor of %.2f (geometric mean)'%math.exp(st.mean(v)),'| faster in',sum(z>1e-9 for z in v),'slower in',sum(z<-1e-9 for z in v),'| p = %.4f'%flip(v),'|',' '.join('%.2f'%z for z in v))
print('median updates:',{(a,k):st.median(t[a,s,k] for s in S) for a in('ab','bc') for k in('abd','bcd','dab','dbc','dac')})

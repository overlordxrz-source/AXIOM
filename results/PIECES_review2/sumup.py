import sys,statistics as S
for f in sys.argv[1:]:
    L=[l.split() for l in open(f)]; h=L[0]; R=[dict(zip(h,map(int,r))) for r in L[1:]]
    n=len(R); print('==',f,n,'worlds')
    q=lambda x:(S.mean(x),S.median(x),sorted(x)[n//10],sorted(x)[-1-n//10])
    for k in ('mem','randorder','lastfirst','restarts','shown','wrong','twoended','commute','view','viewscored','list_full','list_early','full1','early1'):
        x=[r[k] for r in R if k!='commute' or r['commok']]
        if x and x[0]>=0: print(f'  {k:11s} mean {S.mean(x):11.0f} median {S.median(x):10.0f} 10-90% {sorted(x)[len(x)//10]:9d} {sorted(x)[-1-len(x)//10]:9d}')
    print('  commute groups right',sum(r['commok'] for r in R),'| list right with 3 probes',sum(r['list_good'] for r in R),'early gives same',sum(r['list_same'] for r in R),'| right with 1 probe',sum(r['good1'] for r in R))
    for a in ('mem','randorder','lastfirst','twoended','commute','shown'):
        rat=[r[a]/(r['view']+36) for r in R if a!='commute' or r['commok']]; m=[r for r in R if a!='commute' or r['commok']]
        print(f"  {a}/(view+36): ratio of means {S.mean([r[a] for r in m])/(S.mean([r['view'] for r in m])+36):.1f}, median of ratios {S.median(rat):.1f}, 10-90% {sorted(rat)[n//10]:.1f} {sorted(rat)[-1-n//10]:.1f}")

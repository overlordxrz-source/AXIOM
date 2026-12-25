import json; from core import *
D=[(1,1),(2,1),(4,1),(8,1),(1,4),(2,4),(4,4),(8,4)]; r={(x['case'],P,R):x for P,R in D for x in json.load(open(f'final_{P}_{R}.json'))}
print('| case |'+'|'.join(f' {P} pr. {R} ans. ' for P,R in D)+'|\n|'+'---|'*9)
for c in CASES: print(f'| {c} |'+'|'.join(f" {r[c,P,R]['K']} " for P,R in D)+'|')
print('\nVerdicts at that number, fresh seed, 20,000 runs, in %: pass/open/stop/undecided')
for c in CASES: print(c,' '.join(f"{P}x{R}: "+'/'.join('%.2f'%(100*v) for v in r[c,P,R]['verd'])+';' for P,R in D))
print('\nsd (points) of one kind-mean difference, and K/sd^2 (sd as a fraction)')
for P,R in D:
    _,S,_=cov_kind(P,R,'A',BASE); s=(S[4,4]+S[0,0]-2*S[4,0])**.5; print(f'{P}x{R} sd {100*s:.1f}',' '.join(f"{c}:{r[c,P,R]['K']/s**2:.0f}" for c in CASES))
print('curve points used for K, normal theory vs right/wrong: largest gap',max(abs(x['K']/x['K_normal']-1) for x in r.values()))

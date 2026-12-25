"""Score of ARRANGE1 by the registered rules.  Written before any output existed.  python3 experiments/lift/score_arrange.py results/ARRANGE"""
import sys,re
d=sys.argv[1]; names=lambda f:[l.split('|')[0].strip() for l in open(f'experiments/lift/{f}') if '|' in l and l[0]!='#']
L,C=names('loops22.txt'),names('controls.txt'); R={}
for a in '012':
    R[a]={l.split('|')[0].strip():l for l in open(f'{d}/arm{a}.txt') if '|' in l}
    miss=[x for x in L+C if x not in R[a]]; print('arm',a,'lines',len(R[a]),'missing',miss,'| messages:',open(f'{d}/arm{a}.err').read().strip().replace('\n',' / '))
st=lambda a,x:R[a].get(x,'| MISSING').split('|')[1].strip()
good=lambda a,x:st(a,x)=='FOUND' and '40 of 40' in R[a][x]
print('\n%-12s %-16s %-16s %-16s %s'%('loop','full','no companions','blind','bill full'))
for x in L+C: b=re.search(r'bill ([\d.]+)M',R['0'].get(x,'')); print('%-12s %-16s %-16s %-16s %s'%(x,*(('right' if good(a,x) else st(a,x)) for a in '012'),b and b.group(1)+'M'))
F={a:[x for x in L if good(a,x)] for a in '012'}
print('\nR1 full arm right on',len(F['0']),'of',len(L),'loops, rule 14:','PASS' if len(F['0'])>=14 else 'FAIL')
bad=[(a,x,st(a,x)) for a in '0' for x in L+C if st(a,x)=='WRONG AT LENGTH' or (x in C and st(a,x)=='FOUND')]; print('R2 false finds, full arm:',bad,'PASS' if not bad else 'FAIL','| other arms:',[(a,x,st(a,x)) for a in '12' for x in L+C if st(a,x)=='WRONG AT LENGTH' or (x in C and st(a,x)=='FOUND')])
only=[x for x in F['0'] if x not in F['1']]; print('R3 found only with companions:',len(only),only,'PASS' if len(only)>=5 else 'FAIL')
print('R4 full',len(F['0']),'blind',len(F['2']),'| full only',[x for x in F['0'] if x not in F['2']],'| blind only',[x for x in F['2'] if x not in F['0']])
print('not found by full:',[x for x in L if x not in F['0']])

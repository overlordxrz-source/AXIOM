"""Score of ROUTE1 (question A).  Written before the registered runs.  python3 experiments/ding2/route_score.py NETFILE MOVEFILE CAP STEPS   (STEPS like ab/dab=.003,ab/dbc=.003,... tuned on seeds 1 to 4)
One number per starting seed: [log time of arm ab on dbc - on dab] + [log time of arm bc on dab - on dbc]; not learned within CAP = CAP + 10."""
import sys,re,itertools,math,statistics as st
nets,moves,cap,steps=sys.argv[1],sys.argv[2],int(sys.argv[3]),dict((a,float(b)) for a,b in (x.split('=') for x in sys.argv[4].split(',')))
ok={}
for l in open(nets):
    m=re.search(r'arm (\w+) seed (\d+) .*right ([\d.]+) .*blocks 3:([\d.]+) 3\':([\d.]+).*first join avg/move ab [\d.]+/([\d.]+) bc [\d.]+/([\d.]+)',l); a,s,r,b3,b3p,ab,bc=m[1],int(m[2]),*map(float,m.groups()[2:])
    own,other=(ab,bc) if a=='ab' else (bc,ab); ok[a,s]=(r>=.95 and max(b3,b3p)>=.8 and own>=.5 and other<.2,'3' if b3>=b3p else "3'")
t={}
for l in open(moves):
    m=re.match(r'r_(\w+)_(\d+) \| task (\w+) \| step ([\d.e-]+) \| .95 after (\w+)',l)
    if m: t[m[1],int(m[2]),m[3],float(m[4])]=cap+10 if m[5]=='None' else int(m[5])
S=sorted({s for _,s in ok}); use=[s for s in S if ok.get(('ab',s),(0,0))[0] and ok.get(('bc',s),(0,1))[0] and ok['ab',s][1]==ok['bc',s][1]]; print('pairs',len(S),'usable',len(use),'left out',[s for s in S if s not in use])
def inter(T): return [math.log(T('ab',s,'dbc')/T('ab',s,'dab'))+math.log(T('bc',s,'dab')/T('bc',s,'dbc')) for s in use]
def flip(x):   # exact one-sided sign-flip test on the mean
    n=len(x); o=sum(x); return sum(sum(a*b for a,b in zip(x,z))>=o-1e-12 for z in itertools.product((1,-1),repeat=n))/2**n
def show(name,T):
    x=inter(T); print(name,'| factor per arm (median of exp(I/2)) %.2f'%math.exp(st.median(x)/2),'| positive',sum(v>0 for v in x),'of',len(x),'| p = %.4f'%flip(x),'|',' '.join('%.2f'%v for v in x)); return x
T=lambda a,s,k:t[a,s,k,steps[f'{a}/{k}']]
print('%4s %s'%('seed',' '.join('%8s'%(a+'/'+k) for a in('ab','bc') for k in('dab','dbc','dac'))))
for s in use: print('%4d %s'%(s,' '.join('%8d'%T(a,s,k) for a in('ab','bc') for k in('dab','dbc','dac'))))
x=show('REGISTERED, tuned steps',T); f=math.exp(st.median(x)/2); p=flip(x); print('RULE A1 (p at most .01 and factor at least 1.25):','PASS' if p<=.01 and f>=1.25 else 'FAIL')
for lr in sorted({k[3] for k in t}): show('beside: step %g everywhere'%lr,lambda a,s,k:t[a,s,k,lr])
d=[math.log(T('ab',s,'dac')/T('bc',s,'dac')) for s in use]; print('neutral task dac: arm ab / arm bc, median %.2f'%math.exp(st.median(d)),'| arm ab slower in',sum(v>0 for v in d),'of',len(d))

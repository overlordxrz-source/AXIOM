"""Reviewer: does the time for dab (own step: against dbc) follow the SECOND join inside one and the same practice?  x = (bcd - abc), share right after step 2 averaged; y = log t(dab)/t(dbc).  Rank correlation, exact or 200,000 random orders."""
import re,sys,math,random,itertools,os,statistics as st; sys.path.insert(0,'results/DING2/route1_review'); from analyse import rd
O='results/DING2/route1_review/'
def J(f): return {(m[1],int(m[2])):(float(m[4])-float(m[3])) for l in open(f) for m in [re.match(r'\w_(\S+?)_(\d+)(?:_3)? \|.*averaged\): abc (\S+) bcd (\S+)',l)] if m}
def rk(v): return [sum(b<a for b in v)+(sum(b==a for b in v)-1)/2 for a in v]
def rep(nm,x,y):
    r=st.correlation(rk(x),rk(y)); n=len(x)
    if n<=8: c=[st.correlation(rk(x),[rk(y)[i] for i in p])>=r-1e-12 for p in itertools.permutations(range(n))]
    else: R=random.Random(1); a=rk(y); b=rk(x); c=[st.correlation(b,R.sample(a,n))>=r-1e-12 for _ in range(200000)]
    print('%-52s n %d rank correlation %.2f one-sided p %.4f |'%(nm,n,r,sum(c)/len(c)),' '.join('(%.2f %.2f)'%z for z in zip(x,y)))
j=J(O+'measure.txt'); d,_=rd(O+'main.txt'); y=lambda a,s:st.mean(math.log(d[a,s,'dab',z]['.95']/d[a,s,'dbc',z]['.95']) for z in(21,22)); u=lambda a,s,k:st.mean(math.log(d[a,s,k,z]['.95']) for z in(21,22)); S=range(11,19)
for a in('bc','ab'):
    rep(f'arm {a}, seeds 11-18, dab/dbc (where I found it)' if a=='bc' else 'arm ab, seeds 11-18, dab/dbc',[j[a,s] for s in S],[y(a,s) for s in S]); rep('   dab alone',[j[a,s] for s in S],[u(a,s,'dab') for s in S]); rep('   dbc alone',[j[a,s] for s in S],[u(a,s,'dbc') for s in S])
p=J(O+'measure_pilot.txt'); t={}
for l in open('results/DING2/route/tune.txt'):
    m=re.match(r'r_(\w+)_(\d) \| task (\w+) \| step 0.003 \| .95 after (\w+)',l)
    if m: t[m[1],int(m[2]),m[3]]=3010 if m[4]=='None' else int(m[4])
rep('arm bc, seeds 1-4 (forecast P9)',[p['bc',s] for s in(1,2,3,4)],[math.log(t['bc',s,'dab']/t['bc',s,'dbc']) for s in(1,2,3,4)])
rep('   dab alone',[p['bc',s] for s in(1,2,3,4)],[math.log(t['bc',s,'dab']) for s in(1,2,3,4)])
if os.path.exists(O+'measure_same.txt'):
    q=J(O+'measure_same.txt'); e,_=rd(O+'same_moves.txt'); D=sorted({k[3] for k in e}); kind={int(re.search(r'seed (\d+)',l)[1]):('bc' if re.search(r'move .*bc [\d.]+/([\d.]+) cd',l)[1]>='0.5' else 'ab') for l in open(O+'same.txt')}
    B=[s for (a,s) in q if kind[s]=='bc']; v=lambda s:st.mean(math.log(e['same',s,'dab',z]['.95']/e['same',s,'dbc',z]['.95']) for z in D)
    print('no-order networks, bc first:',B); rep('no order, bc first, dab/dbc (forecast P10)',[q['same',s] for s in B],[v(s) for s in B]); rep('   dab alone',[q['same',s] for s in B],[st.mean(math.log(e['same',s,'dab',z]['.95']) for z in D) for s in B])

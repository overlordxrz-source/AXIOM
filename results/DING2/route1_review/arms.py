"""Reviewer: table of arm differences from measure.txt, abcd relearning, and second join against time for dab."""
import re,sys,math,statistics as st; sys.path.insert(0,'results/DING2/route1_review'); from recount import p1; from analyse import rd
O='results/DING2/route1_review/'; R={}
for l in open(O+'measure.txt'):
    m=re.match(r'r_(ab|bc)_(\d+) \| loss (\S+) \| margin (\S+) \| norms code/step/in/out (\S+) (\S+) (\S+) (\S+) (\S+) .*state size (\S+) (\S+) (\S+) (\S+) .*form 3 abcd 3:(\S+) explains (\S+) \| used after step 2 \(averaged\): abc (\S+) bcd (\S+)',l)
    if m: R[m[1],int(m[2])]=dict(zip('loss margin code step1 step2 inp out s0 s1 s2 s3 block3 explains abc bcd'.split(),map(float,m.groups()[2:])))
S=range(11,19); d,_=rd(O+'main.txt'); F={}
for l in open(O+'fine.txt'):
    m=re.match(r'r_(\w+)_(\d+) \| task abcd .*95: \w+ \w+ \w+ (\w+)',l)
    if m: F[m[1],int(m[2])]=int(m[3])
for a in('ab','bc'):
    for s in S: R[a,s]['relearn abcd']=F[a,s]
for k in('loss','margin','code','step1','step2','inp','out','s1','s2','s3','explains','relearn abcd'):
    x=[R['ab',s][k] for s in S]; y=[R['bc',s][k] for s in S]; print('%-13s arm ab %s | arm bc %s | median %.4g against %.4g | bc larger in %d, smaller in %d of 8'%(k,' '.join('%.3g'%v for v in x),' '.join('%.3g'%v for v in y),st.median(x),st.median(y),sum(b>a for a,b in zip(x,y)),sum(b<a for a,b in zip(x,y))))
print()
for a in('ab','bc'):
    print('arm',a,'sorted by second join (abc - bcd):')
    for s in sorted(S,key=lambda s:R[a,s]['bcd']-R[a,s]['abc']): print('  seed',s,'abc %.2f bcd %.2f'%(R[a,s]['abc'],R[a,s]['bcd']),'| dab',[d[a,s,'dab',z]['.95'] for z in(21,22)],'dbc',[d[a,s,'dbc',z]['.95'] for z in(21,22)])
A=[st.mean(math.log(d['bc',s,'dab',z]['.95']/d['bc',s,'dbc',z]['.95']) for z in(21,22)) for s in S]; print('arm bc: log dab/dbc, mean of two data seeds',dict(zip(S,(round(v,2) for v in A))))

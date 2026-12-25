"""Does the split around the neutral task dac survive another reading of the same runs (half-way mark .5, step .001, pilot pairs)?  python3 marks.py"""
import io,contextlib,sys; sys.path.insert(0,'results/ASTRA_25DEC2_check')
with contextlib.redirect_stdout(io.StringIO()): import route as R
import numpy as np, statistics as st, math
def tab(D,seeds,lr,th): return {t:[R.r(D,t,s,lr,'21',th) for s in seeds] for t in('dab','dbc','dac')}
rows=[]
for name,D,seeds in(('registered 8',R.M,range(11,19)),('pilot 4',R.TU,(1,2,3,4))):
    for lr in('0.003','0.001'):
        for th in(.5,.95):
            t=tab(D,seeds,lr,th); cut=sum(D[a,s,k,lr,'21',th] is None for a in('ab','bc') for s in seeds for k in t)
            m={k:st.mean(v) for k,v in t.items()}; K=R.K(t['dab'],t['dbc'],t['dac']); u=R.sub(t['dbc'],t['dac']); v=R.sub(t['dac'],t['dab'])
            print('%-12s step %s mark %.2f cut off %d | mean r dab %+.2f dbc %+.2f dac %+.2f | dbc:dac %.2f (%d, p %.3f) dac:dab %.2f (%d, p %.3f) | dac alone p %.3f | K %+.2f (%d, p %.3f)'%(name,lr,th,cut,m['dab'],m['dbc'],m['dac'],math.exp(st.mean(u)),sum(x>1e-12 for x in u),R.sf(u),math.exp(st.mean(v)),sum(x>1e-12 for x in v),R.sf(v),R.sf(t['dac']),st.mean(K),sum(x>1e-12 for x in K),R.sf(K)))
print('\nall twelve pairs together'); 
for lr in('0.003','0.001'):
    for th in(.5,.95):
        a,b=tab(R.M,range(11,19),lr,th),tab(R.TU,(1,2,3,4),lr,th); t={k:a[k]+b[k] for k in a}; K=R.K(t['dab'],t['dbc'],t['dac']); I=R.sub(t['dbc'],t['dab']); print('step',lr,'mark',th,'| mean r dab %+.2f dbc %+.2f dac %+.2f | K %+.2f one-sided p %.4f, two-sided %.4f | interaction dbc - dab %+.2f p %.4f'%(*(st.mean(t[k]) for k in('dab','dbc','dac')),st.mean(K),R.sf(K),R.sf(K,True),st.mean(I),R.sf(I)))
print('\nideas at the half-way mark, step .003 (dab dbc abd bcd: mean of two sets of questions, abcd one set)')
T6={k:R.mean([R.r(D,k,s,ds='21',th=.5) for s in R.S],[R.r(D,k,s,ds='22',th=.5) for s in R.S]) for D,ks in((R.F1,('dab','dbc')),(R.F2,('abd','bcd'))) for k in ks}; T6['dac']=R.H['dac']; T6['abcd']=[R.r(R.F2,'abcd',s,th=.5) for s in R.S]
R.Y=np.array([T6[t] for t in R.N]).T; print('  mean',' '.join('%s %+.2f'%(t,st.mean(T6[t])) for t in R.N))
for k,z in R.ID.items(): X=np.array(z,float).reshape(6,-1); print('  %-24s squared error on the task left out: five tasks %.2f | with abcd %.2f'%(k,R.leave_task(X,range(5)),R.leave_task(X,range(6))))
# groups without any order of practice, by the first join they happened to take (reviewer's networks): is the difference on dbc, on dab, or on both?
o={}
import re
for f in('same_moves.txt','old_same.txt'):
    for l in open('results/DING2/route1_review/'+f):
        m=re.match(r'(?:r_same|w_ab\+bc)_(\d+)\S* \| task (\w+) .*dataseed (\d+) \| at \.5 \.8 \.9 \.95: (\S+) \S+ \S+ (\S+)',l)
        if m: o.setdefault((m[2],int(m[1])),[]).append([math.log(3010 if x in('None','-') else int(x)) for x in(m[4],m[5])])
ab,bc=(33,611,613),(31,32,34,35,36,37,38,612)
import itertools as it
print('\nnetworks without any order of practice: mean ln(updates), first join ab (3) minus first join bc (8); exact two-sided p over 165 splits')
for i,th in enumerate((.5,.95)):
    for t in('dab','dbc'):
        x={s:st.mean(v[i] for v in o[t,s]) for s in ab+bc}; d=lambda g:st.mean(x[s] for s in g)-st.mean(x[s] for s in x if s not in g); e=d(ab); p=[d(g) for g in it.combinations(x,3)]; print('  mark %.2f %s: %+.2f, p %.3f'%(th,t,e,sum(abs(v)>=abs(e)-1e-12 for v in p)/len(p)))

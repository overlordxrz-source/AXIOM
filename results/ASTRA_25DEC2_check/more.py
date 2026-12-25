import io,contextlib,sys,statistics as st,math; sys.path.insert(0,'results/ASTRA_25DEC2_check')
with contextlib.redirect_stdout(io.StringIO()): import route as R
x=[(a+b)/2 for a,b in zip(R.sub(R.A['abd'],R.A['dab']),R.sub(R.A['bcd'],R.A['dbc']))]; print('strict missing-letter idea: d behind minus d in front, same letter missing, both letters together: %+.2f, two-sided p %.4f, %d of 8 above 0'%(st.mean(x),R.sf(x,True),sum(v>0 for v in x)))
y=[(a+b)/2 for a,b in zip(R.sub(R.G['abd','21'],R.J['dab','21']),R.sub(R.G['bcd','21'],R.J['dbc','21']))]; z=[(a+b)/2 for a,b in zip(R.sub(R.G['abd','22'],R.J['dab','22']),R.sub(R.G['bcd','22'],R.J['dbc','22']))]
for n,v in(('questions 21',y),('questions 22',z)): print('   ',n,'%+.2f two-sided p %.4f'%(st.mean(v),R.sf(v,True)))
for th in(.5,.8,.9):
    f=lambda D,t:R.mean([R.r(D,t,s,ds='21',th=th) for s in R.S],[R.r(D,t,s,ds='22',th=th) for s in R.S]); v=[(a+b)/2 for a,b in zip(R.sub(f(R.F2,'abd'),f(R.F1,'dab')),R.sub(f(R.F2,'bcd'),f(R.F1,'dbc')))]; print('    mark',th,'%+.2f two-sided p %.4f'%(st.mean(v),R.sf(v,True)))
d=[-v for v in R.A['dab']]+[-q['dab'] for q in R.Q]; print('ab first on dab, twelve pairs (registered pairs: mean of two sets of questions): factor %.2f, one-sided p %.4f, two-sided %.4f, above 1 in %d'%(math.exp(st.mean(d)),R.sf(d),R.sf(d,True),sum(v>0 for v in d)))
# noise of one transfer: same networks, other questions
for t in('dab','dbc'): e=R.sub(R.J[t,'21'],R.J[t,'22']); print('spread of r(%s) between two sets of questions (sd of one measurement) %.2f, between the pairs of networks %.2f'%(t,st.stdev(e)/2**.5,st.stdev(R.A[t])))
# the author's table "squared error on the start left out", own code
import numpy as np
m5=[[R.r(R.MI,t,s) for s in R.S] for t in('abd','bcd')]; Y=np.array([R.V['dab'],R.V['dbc'],R.V['dac'],*m5]).T
for k,z in R.ID.items():
    if k=='does not hold ab': continue
    X=np.array(z,float).reshape(6,-1)[:5]; o=[]
    for cols in(range(5),range(3)):
        c=list(cols); e=0
        for s in range(8): w=np.linalg.pinv(X[c])@np.delete(Y[:,c],s,0).mean(0) if X.shape[1] else np.zeros(0); e+=((Y[s,c]-X[c]@w)**2).sum()
        o.append(e)
    print('start left out: %-22s five tasks %.2f | three tasks %.2f'%(k,*o))

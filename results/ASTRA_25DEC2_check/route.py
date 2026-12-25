"""Own check of section A (ROUTE1, the task dac, the ideas).  Only recorded files are read.  python3 route.py
r(task,seed) = ln(updates arm ab / updates arm bc); above 0: the twin that practised bc first was faster."""
import re,itertools as it,math,statistics as st
O='results/DING2/'; CAP=3010; ln=math.log
def load(*fs):
    d={}
    for f in fs:
        for l in open(O+f):
            c=[x.strip() for x in l.split('|')]
            m=re.fullmatch(r'r_(ab|bc|same)_(\d+)',c[0])
            if not m or not c[1].startswith('task'): continue
            t=c[1].split()[1]; lr=c[2].split()[1]
            if 'dataseed' in l:
                ds=re.search(r'dataseed (\d+)',l)[1]; v=re.search(r'at \.5 \.8 \.9 \.95: ([^|]*)',l)[1].split()[:4]
                for th,z in zip((.5,.8,.9,.95),v): d[m[1],int(m[2]),t,lr,ds,th]=None if z in('None','-') else int(z)
            else:
                d[m[1],int(m[2]),t,lr,'21',.95]=None if c[3].split()[2]=='None' else int(c[3].split()[2]); d[m[1],int(m[2]),t,lr,'21',.5]=None if c[4].split()[2]=='None' else int(c[4].split()[2])
    return d
def sf(x,two=False):
    o=sum(x); n=len(x); s=[sum(a if b else -a for a,b in zip(x,bits)) for bits in it.product((0,1),repeat=n)]
    return sum((abs(v)>=abs(o)-1e-12) if two else (v>=o-1e-12) for v in s)/2**n
def ci(x):   # 95% range of the mean by inverting the exact two-sided sign-flip test (8 pairs)
    g=[i/200 for i in range(-1000,1001)]; k=[m for m in g if sf([v-m for v in x],True)>.05]; return math.exp(min(k)),math.exp(max(k))
def show(n,x,r=False):
    print('  %-52s factor %.2f | above 1: %d, equal: %d, of %d | p one-sided %.4f%s'%(n,math.exp(st.mean(x)),sum(v>1e-12 for v in x),sum(abs(v)<=1e-12 for v in x),len(x),sf(x),' | 95%% range %.2f to %.2f'%ci(x) if r else ''))
M=load('route1/moves.txt'); MI=load('route/mirror_a.txt','route/mirror_b.txt'); TU=load('route/tune.txt'); F1=load('route1_review/main.txt'); F2=load('route1_review/fine.txt'); S=range(11,19)
def r(D,t,s,lr='0.003',ds='21',th=.95,cap=CAP): z=[D[a,s,t,lr,ds,th] for a in('ab','bc')]; z=[cap if v is None else v for v in z]; return ln(z[0]/z[1])
print('1. The five comparisons (registered pairs, step .003)')
V={t:[r(M,t,s) for s in S] for t in('dab','dbc','dac')}; sub=lambda a,b:[x-y for x,y in zip(a,b)]; neg=lambda a:[-x for x in a]
show('bc first on dbc',V['dbc'],1); show('ab first on dab',neg(V['dab']),1); show('bc first on dac',V['dac'],1); show('dbc against dac',sub(V['dbc'],V['dac']),1); show('dab against dac',sub(V['dac'],V['dab']),1)
I=sub(V['dbc'],V['dab']); print('  exp(median I/2) %.4f, median exp(I/2) %.4f'%(math.exp(st.median(I)/2),st.median([math.exp(v/2) for v in I])))
print('  five looks at the same eight pairs. Holm limit for the smallest .05/5 = .01: dbc and dab-against-dac stay (.0039), dac alone (.0195 > .05/3 = .0167) does not')
print('  censored run r_bc_16 on dac counted as 3,010; true number T is at least that:')
for T in(3010,6000,14676,14690,30000,10**6):
    y=V['dac'][:]; y[5]=ln(2680/T); print('    T = %d: bc on dac factor %.2f p %.4f | dbc against dac p %.4f | dab against dac above 1 in %d of 8, p %.4f'%(T,math.exp(st.mean(y)),sf(y),sf(sub(V['dbc'],y)),sum(v>0 for v in sub(y,V['dab'])),sf(sub(y,V['dab']))))
W={t:[r(M,t,s,'0.001') for s in S] for t in('dab','dbc','dac')}
print('  step .001:'); show('bc first on dac',W['dac']); show('dbc against dac',sub(W['dbc'],W['dac'])); show('dab against dac',sub(W['dac'],W['dab'])); print('  cells never finished, step .001:',sorted(k[:3] for k,v in M.items() if k[3]=='0.001' and v is None and k[5]==.95))
print('  half-way mark (.5 right), step .003:'); H={t:[r(M,t,s,th=.5) for s in S] for t in('dab','dbc','dac')}; show('bc first on dac',H['dac']); show('dbc against dac',sub(H['dbc'],H['dac'])); show('dab against dac',sub(H['dac'],H['dab']))
print('2. One number that tells the ideas apart: K = r(dac) - half of (r(dab) + r(dbc)).  Join (with or without "bc first is quicker at everything") says 0; "holds c" says above 0')
P=[{t:r(TU,t,s,lr) for t in('dab','dbc','dac')} for lr in('0.003','0.001') for s in(1,2,3,4)]
K=lambda a,b,c:[z-(x+y)/2 for x,y,z in zip(a,b,c)]
show('K registered pairs, step .003',K(V['dab'],V['dbc'],V['dac'])); show('K registered pairs, half-way mark',K(H['dab'],H['dbc'],H['dac'])); show('K registered pairs, step .001',K(W['dab'],W['dbc'],W['dac']))
Q=P[:4]; kp=K([q['dab'] for q in Q],[q['dbc'] for q in Q],[q['dac'] for q in Q]); show('K four pilot pairs, step .003',kp); print('     pilot pairs one by one',['%.2f'%v for v in kp]); kp1=K(*[[q[t] for q in P[4:]] for t in('dab','dbc','dac')]); show('K four pilot pairs, step .001',kp1)
show('K all twelve pairs, step .003',K(V['dab'],V['dbc'],V['dac'])+kp)
d12=neg(V['dab'])+[-q['dab'] for q in Q]; show('ab first on dab, all twelve pairs',d12); show('bc first on dac, all twelve pairs',V['dac']+[q['dac'] for q in Q])
print('3. Missing letter, strictly: abd must behave like dab, bcd like dbc (same pair of networks)')
X={t:[r(MI,t,s) for s in S] for t in('abd','bcd')}; G={(t,ds):[r(F2,t,s,ds=ds) for s in S] for t in('abd','bcd') for ds in('21','22')}; J={(t,ds):[r(F1,t,s,ds=ds) for s in S] for t in('dab','dbc') for ds in('21','22')}
mean=lambda a,b:[(x+y)/2 for x,y in zip(a,b)]; A={t:mean(G[t,'21'],G[t,'22']) for t in('abd','bcd')}; A.update({t:mean(J[t,'21'],J[t,'22']) for t in('dab','dbc')})
cor=lambda a,b:st.correlation(a,b)
for u,v in(('dab','abd'),('dbc','bcd')): dd=sub(A[v],A[u]); print('  %s %+.2f, %s %+.2f (mean of two sets of questions) | difference %+.2f, two-sided p %.3f | correlation over the 8 pairs %.2f'%(u,st.mean(A[u]),v,st.mean(A[v]),st.mean(dd),sf(dd,True),cor(A[u],A[v])))
print('4. The old task abcd with a new answer layer (reviewer, checked at every update; not used by the author). It holds c AND the product ab')
for th in(.5,.8,.9,.95): x=[r(F2,'abcd',s,th=th) for s in S]; print('  mark',th,end=''); show('bc first on abcd',x,th==.95)
ab=[r(F2,'abcd',s) for s in S]
print('5. All ideas on six tasks with d in front or behind (dab dbc abd bcd: mean of two sets of questions; dac: one set; abcd: one set)')
T6={'dab':A['dab'],'dbc':A['dbc'],'dac':V['dac'],'abd':A['abd'],'bcd':A['bcd'],'abcd':ab}; N=list(T6); mu=[st.mean(T6[t]) for t in N]; se=[st.stdev(T6[t])/8**.5 for t in N]; print('  mean',' '.join('%s %+.2f(%.2f)'%z for z in zip(N,mu,se)))
import numpy as np
ID={'nothing':[[]]*6,'quicker at everything':[[1]]*6,'join fits':[[-1],[1],[0],[-1],[1],[0]],'holds c':[[0],[1],[1],[0],[1],[1]],'does not hold ab':[[0],[1],[1],[0],[1],[0]],'join + everything':[[-1,1],[1,1],[0,1],[-1,1],[1,1],[0,1]],'join + holds c':[[-1,0],[1,1],[0,1],[-1,0],[1,1],[0,1]]}
Y=np.array([T6[t] for t in N]).T
def leave_task(X,cols):   # an idea about tasks is tested on a task it was not fitted to
    e=0
    for c in cols:
        o=[k for k in cols if k!=c]; w=np.linalg.lstsq(X[o],Y[:,o].mean(0),rcond=None)[0] if X.shape[1] else np.zeros(0); e+=(Y[:,c].mean()-X[c]@w)**2
    return e
for k,z in ID.items(): X=np.array(z,float).reshape(6,-1); print('  %-24s squared error on the task left out: five tasks %.2f | with abcd %.2f'%(k,leave_task(X,range(5)),leave_task(X,range(6))))
res=[]
for lab in it.product((0,1),repeat=5):
    X=np.array(lab,float)[:,None]; w=np.linalg.lstsq(X,Y[:,:5].mean(0),rcond=None)[0] if any(lab) else [0]; res.append((float(((Y[:,:5].mean(0)-X@np.array(w))**2).sum()),lab))
res.sort(); print('  all 32 yes/no labels of the five tasks, best first:',[(round(e,2),''.join(map(str,l))) for e,l in res[:4]],'(order dab dbc dac abd bcd; "holds c" = 01101)')
print('6. Author\'s pilot test, split by pair: squared error of "join" minus that of "holds c" (above 0: holds c is better)')
yb=np.array([V['dab'],V['dbc'],V['dac']]).mean(1); wj=(-yb[0]+yb[1])/2; wc=(yb[1]+yb[2])/2; dif=[]
for q in Q: y=np.array([q['dab'],q['dbc'],q['dac']]); ej=((y-wj*np.array([-1,1,0]))**2).sum(); ec=((y-wc*np.array([0,1,1]))**2).sum(); dif.append(ej-ec); print('  ',['%+.2f'%v for v in y],'join %.2f holds c %.2f difference %+.2f'%(ej,ec,ej-ec))
print('   sum %.2f | sign-flip two-sided p %.3f | without pilot pair 1 (its dac run was cut off at 3,000): %+.2f'%(sum(dif),sf(dif,True),sum(dif[1:])))

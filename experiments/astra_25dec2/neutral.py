"""NEUTRAL (25 December 2026): Astra's second look at ROUTE1.  Only recorded files are read, nothing is trained.   python3 neutral.py
R(task) = updates of arm ab / updates of arm bc, same start.  Above 1: the twin that practised bc first was faster."""
import re,math,itertools as it,statistics as st,numpy as np
O='results/DING2/'; S=range(11,19); CAP=3010
def rd(f,pat):
    t={}
    for l in open(O+f):
        m=re.match(pat,l)
        if m: t[m[1],int(m[2]),m[3],m[4]]=CAP if m[5]=='None' else int(m[5])
    return t
P=r'r_(ab|bc)_(\d+) \| task (\w+) \| step ([\d.]+) \| \.95 after (\w+)'; main=rd('route1/moves.txt',P); mir=rd('route/mirror_a.txt',P); mir.update(rd('route/mirror_b.txt',P))
def fine(f,seed): 
    t={}
    for l in open(O+'route1_review/'+f):
        m=re.match(r'r_(ab|bc)_(\d+) \| task (\w+) \| step ([\d.]+) \| dataseed %s \| at \.5 \.8 \.9 \.95: (.*?) \|'%seed,l)
        if m: v=m[5].split()[:4]; t[m[1],int(m[2]),m[3],m[4]]=[CAP if z in('None','-') else int(z) for z in v]
    return t
def flip(x): o=sum(x); return sum(sum(a*b for a,b in zip(x,z))>=o-1e-12 for z in it.product((1,-1),repeat=len(x)))/2**len(x)
def row(n,x): print('  %-44s factor %.2f | above 1 in %d, equal %d of %d | p %.4f'%(n,math.exp(st.mean(x)),sum(v>1e-12 for v in x),sum(abs(v)<1e-12 for v in x),len(x),flip(x)))
R=lambda T,k,lr,S=S:[math.log(T['ab',s,k,lr]/T['bc',s,k,lr]) for s in S]
for lr in('0.003','0.001'):
    d,b,n=(np.array(R(main,k,lr)) for k in('dab','dbc','dac')); print('step',lr,'| not learned within 3,000:',sorted((k[2],k[1],k[0]) for k,v in main.items() if v==CAP and k[3]==lr))
    for w,x in(('bc first faster on dbc',b),('ab first faster on dab',-d),('bc first faster on dac',n),('dbc against dac',b-n),('dab against dac',n-d)): row(w,list(x))
    if lr=='0.003':
        I=b-d; print('  label in route_score.py: exp(median I / 2) = %.4f is printed as "median of exp(I/2)", which is %.4f'%(math.exp(st.median(I)/2),st.median(np.exp(I/2)))); k=[i for i,s in enumerate(S) if s!=16]; print('  without seed 16:'); row('dbc against dac',list((b-n)[k])); row('dab against dac',list((n-d)[k]))
        print('  seed by seed, log ratio dab',np.round(d,2),'dbc',np.round(b,2),'dac',np.round(n,2))
print('tasks with d behind'); a,c=(np.array(R(mir,k,'0.003')) for k in('abd','bcd')); row('ab first faster on abd',list(-a)); row('bc first faster on bcd',list(c))
f2=fine('second.txt','22') or fine('main.txt','22')
if f2:
    for k in('dab','dbc','dac'):
        if ('ab',11,k,'0.003') in f2: row('other questions (seed 22): bc first faster on '+k,[math.log(f2['ab',s,k,'0.003'][3]/f2['bc',s,k,'0.003'][3]) for s in S])
# Which single idea describes all five tasks?  y = log ratio, 8 starts x 5 tasks; every idea says how much bc-first should gain on each task.  Judged on the start left out.
d,b,n=(np.array(R(main,k,'0.003')) for k in('dab','dbc','dac')); Y=np.c_[d,b,n,a,c]; names=['dab','dbc','dac','abd','bcd']
M={'nothing':np.zeros((5,0)),'first join fits the task (ab: -1, bc: +1)':[[-1],[1],[0],[-1],[1]],'bc first is quicker at everything':[[1]]*5,'the task holds the letter c':[[0],[1],[1],[0],[1]],'join + quicker at everything':[[-1,1],[1,1],[0,1],[-1,1],[1,1]],'join + letter c':[[-1,0],[1,1],[0,1],[-1,0],[1,1]],'which letter is left out (3 numbers)':[[1,0,0],[0,1,0],[0,0,1],[1,0,0],[0,1,0]],'every task its own number (5)':np.eye(5)}
def score(cols):
    print('  average log ratio',' '.join('%s %+.2f'%(names[i],Y[:,i].mean()) for i in cols))
    for k,X in M.items():
        X=np.array(X,float)[cols]; e=0
        for s in range(8):
            y=np.delete(Y[:,cols],s,0).mean(0); w=np.linalg.lstsq(X,y,rcond=None)[0] if X.shape[1] else np.zeros(0); e+=((Y[s,cols]-X@w)**2).sum()
        w=np.linalg.lstsq(X,Y[:,cols].mean(0),rcond=None)[0] if X.shape[1] else []; print('  %-42s numbers fitted %d | squared error on the start left out %.2f | %s'%(k,X.shape[1],e,' '.join('%+.2f'%v for v in w)))
print('ideas against all five tasks'); score([0,1,2,3,4]); print('ideas against the three tasks with d in front'); score([0,1,2])
# How large is every letter's code as fed into the network (reviewer's measurement, all 16 networks)?
z={}
for l in open(O+'route1_review/measure.txt'):
    m=re.match(r'r_(ab|bc)_(\d+) .*as fed in ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)',l)
    if m and int(m[2]) in S: z[m[1],int(m[2])]=np.array([float(m[i]) for i in(3,4,5,6)])
G=np.array([np.log(z['bc',s]/z['ab',s]) for s in S]); print('size of the code fed in, arm bc / arm ab (factor; starts in which arm bc is larger):',' '.join('%s %.2f (%d of 8)'%(k,math.exp(G[:,i].mean()),(G[:,i]>0).sum()) for i,k in enumerate('abcd')))
rel=G-G.mean(1,keepdims=True); print('the same relative to the other letters of the network:',' '.join('%s %.2f (%d of 8)'%(k,math.exp(rel[:,i].mean()),(rel[:,i]>0).sum()) for i,k in enumerate('abcd')))
# Four more pairs exist (pilot, seeds 1 to 4; used to tune the step size, never looked at for this question).  Expected beforehand, 06:5x: letter-c idea right in sign (dbc and dac above 1, dab nearer 1 than either), odds .6
Q=rd('route/tune.txt',P)
if all(('ab',s,k,'0.003') in Q for s in(1,2,3,4) for k in('dab','dbc','dac')):
    y=np.array([[math.log(Q['ab',s,k,'0.003']/Q['bc',s,k,'0.003']) for k in('dab','dbc','dac')] for s in(1,2,3,4)]); print('pilot pairs, seeds 1 to 4: average log ratio dab %+.2f dbc %+.2f dac %+.2f'%tuple(y.mean(0))); print('  seed by seed (dab dbc dac)',[[round(float(v),2) for v in r] for r in y])
    for k,X in M.items():
        X=np.array(X,float)[[0,1,2]]; w=np.linalg.lstsq(X,Y[:,[0,1,2]].mean(0),rcond=None)[0] if X.shape[1] else np.zeros(0); print('  %-42s fitted on the eight registered pairs, squared error on the four pilot pairs %.2f'%(k,((y-X@w)**2).sum()))

"""After SIDE1 and LETTERS1 (exploratory): how far do runs that hit the limit of 3,000 updates bend the readings?  python3 -B experiments/ding2/capped.py"""
import sys,os,math,statistics as st
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from side1 import FIRST
from side1 import REST
from letters1 import FORM,FIT,NOT,flip,up,load
D='results/DING2/'; S=range(11,19); t=load([D+'side1/part_1.txt',D+'side1/part_2.txt']); cap=lambda v:v>=3010
for m,n in((0,'.95'),(1,'.5')):
    print('SIDE1, mark',n,'| runs at the limit, arm ab / arm bc, of 8 each:'); print('  ',' '.join(f"{q}{'*' if q in FIRST else ''} {sum(cap(t['ab',s,q][m]) for s in S)}/{sum(cap(t['bc',s,q][m]) for s in S)}" for q in FIRST+REST))
    for a in('ab','bc'): print('   arm',a,'at the limit: b first %d of 32, others %d of 88'%(sum(cap(t[a,s,q][m]) for s in S for q in FIRST),sum(cap(t[a,s,q][m]) for s in S for q in REST)))
    free=lambda s,W:[math.log(t['ab',s,q][m]/t['bc',s,q][m]) for q in W if not cap(t['ab',s,q][m]) and not cap(t['bc',s,q][m])]
    X=[(st.mean(free(s,FIRST))-st.mean(free(s,REST))) for s in S if free(s,FIRST) and free(s,REST)]; print('   both arms finished only: comparisons b first',[len(free(s,FIRST)) for s in S],'others',[len(free(s,REST)) for s in S]); print('   R = %.2f in %d pairs, p %.3f |'%(st.mean(X),len(X),flip(X)),' '.join('%.2f'%x for x in X))
    W=[q for q in FIRST+REST if not any(cap(t[a,s,q][m]) for a in('ab','bc') for s in S)]; print('   words without any run at the limit:',W)
u=load([D+'letters1/part_1.txt',D+'letters1/part_2.txt'])
for m,n in((0,'.95'),(1,'.5')):
    print('LETTERS1, mark',n,'| words with runs at the limit (ab/bc):',{q:(sum(cap(u['ab',s,q][m]) for s in S),sum(cap(u['bc',s,q][m]) for s in S)) for f in FORM for q in FORM[f] if any(cap(u[a,s,q][m]) for a in('ab','bc') for s in S)})
    I={f:[math.log(u['ab',s,g][m]/u['ab',s,a][m])+math.log(u['bc',s,a][m]/u['bc',s,g][m]) for s in S] for f,(a,g) in FORM.items()}; F=[st.mean(I[f][i] for f in FIT) for i in range(8)]
    for lab,O in(('all four other forms',NOT),('without ydx',[f for f in NOT if f!='ydx']),('without ydx and yxd',('xdy','dyx')),('xdy alone',('xdy',))):
        N=[st.mean(I[f][i] for f in O) for i in range(8)]; d=[a-b for a,b in zip(F,N)]; print('   %-22s N %.2f (p %.4f, upper end %.2f, half of F %.2f) | D %.2f (p %.4f), positive %d of 8'%(lab,st.mean(N),flip(N),up(N),st.mean(F)/2,st.mean(d),flip(d),sum(x>0 for x in d)))

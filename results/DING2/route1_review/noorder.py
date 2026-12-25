"""Reviewer: networks WITHOUT any order of practice (my 31-38, the older 611-614): relative time log(dab/dbc), mean of data seeds 21 and 22, by first join.  611 and 613 fail the block rule (.8), so the comparison is exploratory; my fixed rule says undecided.  Second part: the twin test without the two pairs that suggested it."""
import re,sys,glob,math,itertools,statistics as st; sys.path.insert(0,'results/DING2/route1_review'); from analyse import rd; from recount import p1
O='results/DING2/route1_review/'; e=rd(O+'same_moves.txt')[0]; y={s:st.mean(math.log(e['same',s,'dab',z]['.95']/e['same',s,'dbc',z]['.95']) for z in(21,22)) for s in range(31,39)}
t={}
for l in open(O+'old_same.txt'):
    m=re.match(r'w_ab\+bc_(\d+)_3 \| task (\w+) .*dataseed (\d+) .*95: \w+ \w+ \w+ (\w+)',l); t[int(m[1]),m[2],int(m[3])]=3010 if m[4]=='None' else int(m[4])
for s in(611,612,613,614): y[s]=st.mean(math.log(t[s,'dab',z]/t[s,'dbc',z]) for z in(21,22))
A=[33,611,613]; B=[31,32,34,35,36,37,38,612]
print('ab first',{s:round(y[s],2) for s in A},'| bc first',{s:round(y[s],2) for s in B},'| 614 (unclear)',round(y[614],2))
def perm(A,B):
    X=[y[s] for s in A+B]; o=st.mean(X[len(A):])-st.mean(X[:len(A)]); c=[st.mean(X[i] for i in range(len(X)) if i not in q)-st.mean(X[i] for i in q)>=o-1e-12 for q in itertools.combinations(range(len(X)),len(A))]; return 'difference %.2f, %d of %d arrangements, p %.4f'%(o,sum(c),len(c),sum(c)/len(c))
print('first join, same (no) order:',perm(A,B)); print('only networks that meet the block rule (612 is block 3 prime):',perm([33],B))
b={}; [b.update(rd(f)[0]) for f in glob.glob(O+'short_moves_?.txt')]; g=lambda d,a,s:st.mean(math.log(d[a,s,'dbc',z]['.95']) for z in(21,22)); x={s:g(e,'same',s)-g(b,'bc',s) for s in(31,32,34,35,36,37,38)}
for nm,S in(('all',list(x)),('without 31, 34 (the slow ones that suggested the test)',[32,35,36,37,38]),('only pairs whose times I had not seen (35-38)',[35,36,37,38])): v=[x[s] for s in S]; print('twin test dbc,',nm,'| ordered faster',sum(i>0 for i in v),'of',len(v),'| factor, geometric mean %.2f, median %.2f'%(math.exp(st.mean(v)),math.exp(st.median(v))),'| p %.4f'%p1(v))

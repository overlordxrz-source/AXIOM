"""The proposed wording applied to all invented tables, beside the draft.  python3 -B proposal.py
(First version: shares of 90%. Dropped: a field with 5,000 loops of one kind and 500 good ones failed it, table T19. Now absolute numbers, so that more loops can never turn a pass into a fail.)
Counting loops = loops that need a pair and for which fewer than 1% of all pairs are valid. Near copies of one companion count as one (T18). Asked: a >= 20; at least 200 counting loops;
whatever 19 pairs are kept, at least 100 counting loops are not served; whatever 19 companions are kept, at least 100 counting loops have no valid pair among them. tau is reported only.
"""
import io,contextlib,itertools as it,random,sys
sys.dont_write_bytecode=True
import tables as T, pairs_read as P
from left import left
C=167; M=C*(C-1)//2; s1=lambda a,b:{(min(a,b),max(a,b))}; R=random.Random(1); allp=list(it.combinations(range(100,167),2)); own=[[tuple(4*i+x for x in p) for p in it.combinations(range(4),2)] for i in range(20)]
b=[]
for t in range(10):
    p=[(6*t+2*q,6*t+2*q+1) for q in range(3)]; b+=[{p[0],p[1]},{p[0],p[2]},{p[1],p[2]}]*7
tabs=[('T1 one pair serves 181 of 200 loops',[s1(0,1)]*181+[s1(2*i,2*i+1) for i in range(1,20)],1700,'poor'),('T2 one pair serves 4,981 of 5,000',[s1(0,1)]*4981+[s1(2*i,2*i+1) for i in range(1,20)],2000,'poor'),
('T3 hub in 1,000 loops, 50 partners, 19 others',[s1(0,1+i%50) for i in range(1000)]+[s1(60+2*i,61+2*i) for i in range(19)],1000,'hub'),('T4 8 companions serve 280, 13 others',[s1(i,j) for i in range(8) for j in range(i+1,8) for _ in range(10)]+[s1(20+2*i,21+2*i) for i in range(13)],1000,'poor'),
('T5 star, 20 partners x 10',[s1(0,i) for i in range(1,21) for _ in range(10)],1000,'hub'),('T6 star, 150 partners x 2',[s1(0,i) for i in range(1,151) for _ in range(2)],1000,'hub'),('T7 all pairs of 15 companions x 2',[s1(i,j) for i in range(15) for j in range(i+1,15) for _ in range(2)],1000,'few parts'),
('T8 all pairs of 21 companions',[s1(i,j) for i in range(21) for j in range(i+1,21)],1000,'good'),('T9 10 triangles x 7',[s1(3*t+i,3*t+j) for t in range(10) for i,j in((0,1),(0,2),(1,2)) for _ in range(7)],1000,'good'),('T10 10 blocks, pairs shared crosswise',b,1000,'10 kinds'),
('T11 25 separate pairs x 10 (their control)',[s1(2*i,2*i+1) for i in range(25) for _ in range(10)],1000,'good'),('T12 20 foreign loops behind 190 decoys',[set(o) for o in own]+[{own[i][0],own[j][0]} for i in range(20) for j in range(i+1,20)],1000,'a = 20'),
('T13 25 separate pairs x 20 and 250 easy loops',[s1(2*i,2*i+1) for i in range(25) for _ in range(20)]+[set(R.sample(allp,554)) for _ in range(250)],1000,'good'),('T14 the same without the easy loops',[s1(2*i,2*i+1) for i in range(25) for _ in range(20)],1000,'good'),
('T15 T14 among 5,000 unsolved loops',[s1(2*i,2*i+1) for i in range(25) for _ in range(20)],5000,'good'),('T16 10 pairs serve 1,000 loops, 10 others',[s1(2*i,2*i+1) for i in range(10) for _ in range(100)]+[s1(2*i,2*i+1) for i in range(10,20)],1000,'poor'),('T17 28 pairs out of 8 companions x 10',[s1(i,j) for i in range(8) for j in range(i+1,8) for _ in range(10)],1000,'poor')]
tabs.append(('T18 25 versions of A with 25 versions of B x 20',[s1(i,30+i) for i in range(25) for _ in range(20)],1000,'poor'))
tabs.append(('T19 one pair serves 5,000, 25 other pairs x 20',[s1(100,101)]*5000+[s1(2*i,2*i+1) for i in range(25) for _ in range(20)],1000,'good'))
tabs.append(('T20 one pair serves 5,000, 40 odd loops',[s1(100,101)]*5000+[s1(2*i,2*i+1) for i in range(40)],1000,'poor'))
group=lambda n,a:(0 if a<30 else 1) if n[:3]=='T18' else a
print('%-48s %-9s %-6s %-9s | %-8s %5s %6s %9s %9s | %s'%('table','built as','draft','without B','proposed','loops','a','19 pairs','19 parts','tau'))
for n,sol,o,kind in tabs:
    f=io.StringIO()
    with contextlib.redirect_stdout(f): r=P.judge(n,C,[2]*len(sol)+[3]*o,sol)
    t=f.getvalue(); wb='pass' if 'draft of 05:56: pass' in t else 'fail'; L=[{tuple(sorted({group(n,x) for x in p})) for p in s} for s in sol if len(s)<.01*M]; a=T.packing([frozenset(frozenset(p) for p in s) for s in L]); q=left(L,'pairs'); w=left(L,'parts'); u=T.cover(L,'touch')
    ok=a[0]>=20 and q[1]>=100 and w[1]>=100 and len(L)>=200; sure=a[0]==a[1] and q[0]==q[1] and w[0]==w[1]
    print('%-48s %-9s %-6s %-9s | %-8s %5d %6d %9d %9d | %d%s'%(n,kind,'PASS' if r[0] else 'FAIL',wb,'PASS' if ok else 'FAIL',len(L),a[0],q[0],w[0],u[0],'' if sure else '  (not certified)'))

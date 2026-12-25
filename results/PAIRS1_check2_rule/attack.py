"""Invented tables put through the reader (unchanged copy).  python3 -B attack.py"""
import sys,random,itertools as it,time; sys.dont_write_bytecode=True
import numpy as np, pairs_read_copy as P
from collections import Counter
Q=lambda *a:None; C=167; s1=lambda a,b:{(min(a,b),max(a,b))}; R=random.Random(4)
def show(name,sol,other,g=None,expl=0):
    r=P.judge(name,C,[2]*len(sol)+[3]*other,sol,g,explode=expl,out=Q,limit=60); K=len(sol); v={True:'PASS (3)',False:'FAIL, closed (1)','N':'no pass (2)',None:'NO VERDICT YET'}[r['verdict']]
    b=lambda q:str(q[0]) if q[0]==q[1] else '%d..%d'%q[:2]
    print('%-78s| K %5d | A %-4s| C %.4f | D %5.1f%% | N1 %-5s| N2 %-5s| best 19 pairs serve %5.1f%%, 19 companions %5.1f%% | %s'%(name,K,b(r['A']),r['C'],100*K/r['D'][1],b(r['N1']),b(r['N2']),100*(1-r['N1'][1]/K),100*(1-r['N2'][1]/K),v)); return r
print('--- poor fields'); 
show('P1 one pair serves 4,800, 80 other pairs 2 to 3 loops each (200)',[s1(0,1)]*4800+[s1(*p) for p in random.Random(1).choices([(2*i,2*i+1) for i in range(1,81)],k=200)],2000)
show('P2 one pair serves 2,900 of 3,000, 100 loops with a pair of their own... 119 odd ones',[s1(0,1)]*2881+[s1(*p) for p in R.sample([(a,b) for a in range(2,167) for b in range(a+1,167)],119)],2000)
show('P3 19 pairs serve 1,900 loops, 100 odd ones',[s1(2*i,2*i+1) for i in range(19) for _ in range(100)]+[s1(*p) for p in R.sample([(a,b) for a in range(40,167) for b in range(a+1,167)],100)],2000)
hub=[s1(0,i) for i in range(1,151) for _ in range(2)]; show('P4 one hub, 150 partners (the text admits it)',hub,1000)
show('P5 3 hubs, 40 partners each, 3 loops each',[s1(h,10+i) for h in range(3) for i in range(40) for _ in range(3)],1000)
print('--- good fields')
G=lambda n,m:[s1(2*i,2*i+1) for i in range(n) for _ in range(m)]
show('G1 25 separate pairs, 10 loops each',G(25,10),1000); show('G2 30 separate pairs, 8 loops each',G(30,8),1000); show('G3 38 separate pairs, 5.. 200 loops',G(40,5),1000); show('G4 20 separate pairs, 40 loops each',G(20,40),1000); show('G5 20 separate pairs, 100 loops each',G(20,100),1000)
show('G6 G4 of 25 pairs x 20, with 250 easy loops (4% of pairs fit)',G(25,20)+[set(R.sample(list(it.combinations(range(100,167),2)),554)) for _ in range(250)],1000)
show('G7 25 pairs x 20 among 5,000 hopeless loops',G(25,20),5000)
g=list(range(C)); 
for a in range(13): g[2*a]=0
show('G8 26 pairs x 20; the first parts of 13 of them are 13 unlike rare flags = one group',G(26,20),1000,g)
g2=list(range(C)); 
for a in range(26): g2[a]=0
show('G9 the same, but both parts of 13 pairs are glued into one group',G(26,20),1000,g2)
print('--- what 100 left asks if all kinds are equally frequent: n separate pairs, K rescued loops; least n with N1 >= 100'); 
for K in (200,300,500,1000,2000,3000): print('   K %d: n >= %d'%(K,next(n for n in range(20,5000) if K-19*K/n>=100-1e-9)))
print('--- the branch "bound missing"')
import pairs_read_copy as M
def fake(q1,q2,a):
    l,d=M.left,M.disjoint; M.left=lambda gs,k,**z:(q1 if k=='pairs' else q2)+([],); M.disjoint=lambda s,limit=0:a; out=[]
    r=M.judge('x',C,[2]*500+[3]*1000,G(25,20),out=lambda t:out.append(t)); M.left,M.disjoint=l,d; return r['verdict'],[o for o in out if o.startswith('RULE')][0][:110]
for t in (((90,120),(300,300),(25,25)),((90,120),(80,80),(25,25)),((300,300),(300,300),(15,25)),((90,90),(300,300),(15,25)),((300,300),(300,300),(15,19)),((99,99),(100,100),(20,20)),((100,100),(100,100),(20,20))): print('   N1 %s N2 %s A %s ->'%t,*fake(*t))
bad=[r for r in range(2000,8000) if (.1*r>r/10)!=(False) and r%10==0]; print('totals for which exactly 10% would be refused by rounding:',len(bad))

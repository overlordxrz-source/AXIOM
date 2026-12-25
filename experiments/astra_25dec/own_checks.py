"""Own checks of Astra's review of 25 December 2026, own code.  python3 experiments/astra_25dec/own_checks.py"""
import re,glob,math,itertools as it
from fractions import Fraction as Q
# 1. Two cost tables: identical winners at EVERY price?  exact.  Winner sets depend only on the signs of the pairwise cost differences.
I=((0,4,4),(1,2,3),(5,0,5)); J=((0,8,8),(3,2,5),(7,0,7)); d=lambda T,a,b:tuple(x-y for x,y in zip(T[a],T[b]))
print('B-A',d(I,1,0),d(J,1,0),'| C-B',d(I,2,1),d(J,2,1),'| C-A',d(I,2,0),d(J,2,0))
# u=x+z, v=y+z >=0.  B-A = u-2v (I), 3(u-2v) (J); C-B = 4u-2v in both; so C-A = 5u-4v (I), 7u-8v (J): the only sign that can differ.
bad=0
for n in (1,2,3,5,7,40):                                  # all price mixtures with denominator n, exact
    for x in range(n+1):
        for y in range(n+1-x):
            p=(x,y,n-x-y); w=[]
            for T in(I,J): s=[sum(a*b for a,b in zip(r,p)) for r in T]; w.append(tuple(i for i in range(3) if s[i]==min(s)))
            bad+=w[0]!=w[1]
print('price mixtures with different winner sets:',bad)
# proof: A wins (weakly) iff u>=2v [then C-A in I =5u-4v>=6v>=0, in J =7u-8v>=6v>=0]; C wins iff v>=2u [C-A<=0 in both: 5u-4v<=-3u, 7u-8v<=-9u]; between: B-A<0 and C-B>0, so B alone.
def places(T): return [[Q(r[c]-min(q[c] for q in T),max(q[c] for q in T)-min(q[c] for q in T)) for c in range(3)] for r in T]
best=min(max(abs(places(I)[i][c]-places(J)[p[i]][q[c]]) for i in range(3) for c in range(3)) for p in it.permutations(range(3)) for q in it.permutations(range(3)))
print('our old rule: smallest possible largest gap over all renamings =',best,'=%.3f'%best,'(limit .05)')
# 2. sortedness rule l_L*o_L*o_R == min(l_L,c_R) and Astra's replacement, own enumeration by summaries of true pieces
srt=lambda v:all(a<=b for a,b in zip(v,v[1:]))
for al in((1,2,3),(1,2,9),(0,1,2,3),(-2,-1,0,3)):
    n=b1=b2=0
    for a in range(1,6):
        for b in range(1,7-a+0):
            for L in it.product(al,repeat=a):
                for R in it.product(al,repeat=b): y=srt(L+R); u,w=srt(L),srt(R); m=min(L[-1],min(R)); n+=1; b1+=(L[-1]*u*w==m)!=y; b2+=bool(u*w*(m==L[-1]))!=y
    print('items',al,'pairs',n,'| found rule wrong',b1,'| replacement wrong',b2)
# 3. ROUTE1: how much of the new task had been seen?  least share right on unseen triples, if every seen triple is right
print('floors of p: ',{k:2.0**-k for k in(6,7,8)})
seen=lambda n,B=1024:1-(1-60**-3)**(B*n)
rows=[]
for p in['results/DING2/route1/moves.txt']+sorted(glob.glob('results/DING2/route/mirror_?.txt')):
    for l in open(p):
        m=re.match(r'r_(\w+)_(\d+) \| task (\w+) \| step 0.003 \| .95 after (\w+) .*?end ([\d.]+)',l)
        if m and m[4]!='None': n=int(m[4]); a=float(m[5]); c=seen(n); rows.append((m[1],m[3],int(m[2]),n,c,max(0,(a-c)/(1-c))))
import statistics as st
for a in('ab','bc'):
    for t in('dab','dbc','dac','abd','bcd'):
        r=[x for x in rows if x[:2]==(a,t)]; print('arm',a,t,'| runs',len(r),'| triples seen, median %.0f%%'%(100*st.median(x[4] for x in r)),'| at least this share of UNSEEN triples right: median %.0f%%, lowest %.0f%%'%(100*st.median(x[5] for x in r),100*min(x[5] for x in r)))
# 4. METHOD1, own reading of the raw logs: first solved report of each run, first join by "used"
res={}
for p in sorted(glob.glob('results/DING2/method1/s*.txt')):
    for l in open(p):
        m=re.match(r'once-(left|mid) loops 3 updates 30000 (\d+) \| step (\d+) \| right ([\d.]+)',l)
        if m: u=dict((k,float(v)) for k,v in re.findall(r'\| (ab|bc|cd) read [\d.]+ used ([\d.]+)',l)); res.setdefault((m[1],int(m[2])),[]).append((int(m[3]),float(m[4]),u))
seeds=sorted({s for _,s in res}); both=0; ch=0
for s in seeds:
    o=[]
    for a in('left','mid'):
        ok=[(n,[k for k,v in u.items() if v>=.5]) for n,r,u in res.get((a,s),[]) if r>=.95]; f=next((k for n,k in ok if k),None); o.append('not solved' if not ok else '+'.join(f) if f else 'solved, no clear join')
    c=all(x!='not solved' for x in o); both+=c; ch+=c and 'bc' in o[1] and 'bc' not in o[0]; print('METHOD1 seed',s,'| left practice:',o[0],'| middle practice:',o[1])
print('both solved',both,'| of these: left arm without bc and middle arm with bc',ch,'| p',2.0**-ch)
am=[any(r>=.95 and u.get('bc',0)>=.5 for n,r,u in res.get(('mid',s),[])) for s in seeds]; al=[any(r>=.95 and u.get('bc',0)>=.5 for n,r,u in res.get(('left',s),[])) for s in seeds]
up=sum(x and not y for x,y in zip(am,al)); dn=sum(y and not x for x,y in zip(am,al)); print('all 12 starts, unsolved counts as "no middle join": middle arm only',up,'left arm only',dn,'neither or both',12-up-dn,'| p',sum(math.comb(up+dn,i) for i in range(up,up+dn+1))/2**(up+dn))
# 5. decoy: two equally common worlds, right first guess A or B
print('decoy: fresh fixed order',(1+2)/2,'guesses; practised',1,'| kept information',math.log2(2),'bit')

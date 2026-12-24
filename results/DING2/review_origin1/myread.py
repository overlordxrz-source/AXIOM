import glob,math,statistics as st,itertools,re
R={}
nl=0
for f in sorted(glob.glob('/Users/overlord/Projects/AXIOM/results/DING2/origin1/o*.txt')):
    for l in open(f):
        nl+=1; p=l.split(); d=lambda k:p[p.index(k)+1]
        key=(int(d('start')),d('weights'),d('memory'),d('transition')); assert key not in R
        assert d('split')=='21' and d('cap')=='2000' and d('luck')=='0' and d('edit')=='-'
        R[key]=dict(t=None if d('jump')=='none' else int(d('jump')),pu=int(d('pupdates')),v=float(d('v')),plow=float(d('plow')),end=float(d('end')))
S=sorted({k[0] for k in R}); print('lines',nl,'starts',len(S),S[0],S[-1])
T=lambda s,w,m,tr:R[s,w,m,tr]['t'] or 2000
def binom(k,n): return sum(math.comb(n,i) for i in range(k,n+1))/2**n
arms={'keep':lambda s,i:T(s,f's{i}',f's{i}','keep'),'swap':lambda s,i:T(s,f's{i}',f's{3-i}','keep'),'fresh':lambda s,i:T(s,f's{i}','0','keep'),'v6':lambda s,i:T(s,f's{i}',f's{i}','v6'),'k30':lambda s,i:T(s,f's{i}','0','k30'),'d4':lambda s,i:T(s,f's{i}','0','d4')}
for a,f in arms.items():
    v=[f(s,i) for s in S for i in(1,2)]; print(a,'median',st.median(v),'slow',sum(x>1500 for x in v),'never',sum(x>=2000 for x in v),'geo %.0f'%2**st.mean(map(math.log2,v)))
u=[T(s,'n0','0','d4') for s in S]; print('unpractised d4 median',st.median(u),'geo %.0f'%2**st.mean(map(math.log2,u)),'max',max(u))
# Q1
w=0;D=[]
for s in S:
    a,b=arms['keep'](s,1),arms['keep'](s,2)
    if max(a,b)>=2*min(a,b):
        c,d=arms['swap'](s,1),arms['swap'](s,2) # s1 weights with mem2 ; s2 weights with mem1
        D.append((s,a,b,c,d,R[s,'s1','s1','keep']['v'],R[s,'s2','s2','keep']['v'],R[s,'s1','s1','keep']['pu'],R[s,'s2','s2','keep']['pu'])); w+= (a-b)*(d-c)>0
print('Q1 starts',len(D),'memory',w,'p',binom(w,len(D))); print(' start t11 t22 t12(w1,m2) t21 v1 v2 pu1 pu2'); [print('  ',*x) for x in D]
# exact sign flip for slow counts
def exact(d):
    from collections import Counter
    c=Counter({0:1})
    for x in d:
        n=Counter()
        for k,q in c.items(): n[k+x]+=q; n[k-x]+=q
        c=n
    s=sum(d); return sum(q for k,q in c.items() if k>=s)/2**len(d)
sl=lambda a,s:sum(arms[a](s,i)>1500 for i in(1,2))
for a,b in(('v6','keep'),('k30','fresh'),('d4','fresh'),('d4','keep'),('k30','keep'),('keep','fresh')):
    d=[sl(b,s)-sl(a,s) for s in S]; print(a,'vs',b,sum(sl(a,s) for s in S),sum(sl(b,s) for s in S),'exact p %.2g'%exact(d))
for ch in(0,.191,1):
  for tw in((1,),(2,),(1,2)):
    r=[]
    for s in S: r+= [st.mean(math.log2(T(s,'n0','0','d4')/(ch*R[s,f's{i}','0','d4']['pu']+arms['d4'](s,i))) for i in tw)]
    k=sum(x>0 for x in r); z=sum(x!=0 for x in r); print('Q5 charge',ch,'twins',tw,'cheaper',k,'of',z,'factor %.2f'%2**st.mean(r),'se(log2) %.3f'%(st.stdev(r)/len(r)**.5),'p %.4f'%binom(k,z))
# v versus time
from operator import itemgetter
P=[(R[s,f's{i}',f's{i}','keep']['v'],arms['keep'](s,i)) for s in S for i in(1,2)]
def rank(x):
    o=sorted(range(len(x)),key=x.__getitem__); r=[0]*len(x); i=0
    while i<len(o):
        j=i
        while j<len(o) and x[o[j]]==x[o[i]]: j+=1
        for k in range(i,j): r[o[k]]=(i+j-1)/2
        i=j
    return r
def corr(a,b): ma,mb=st.mean(a),st.mean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
print('rank corr memory size v / time, own memory: %.2f'%corr(rank([p[0] for p in P]),rank([p[1] for p in P])))
for lo,hi in((-9,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,9)):
    q=[t for v,t in P if lo<=v<hi]; 
    if q: print('  v in',lo,hi,'n',len(q),'median',st.median(q),'slow',sum(x>1500 for x in q))
tw=[abs(R[s,'s1','s1','keep']['v']-R[s,'s2','s2','keep']['v']) for s in S]; print('twin |dv| median %.2f'%st.median(tw),'pupdates same in',sum(R[s,'s1','s1','keep']['pu']==R[s,'s2','s2','keep']['pu'] for s in S))
# variance split of log time in fresh arm between starts
for a in('keep','fresh','v6','k30','d4'):
    x=[[math.log2(arms[a](s,i)) for i in(1,2)] for s in S]; print(a,'corr between twins %.2f'%corr([p[0] for p in x]+[p[1] for p in x],[p[1] for p in x]+[p[0] for p in x]))
print('plow min',min(r['plow'] for k,r in R.items() if k[1]!='n0'))

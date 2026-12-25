"""Run python3 audit.py PATH_TO_v2.zip (requires numpy). No code from the ZIP is executed."""
from zipfile import ZipFile
from pathlib import PurePosixPath
from itertools import product,combinations
from fractions import Fraction as F
import sys,re,hashlib,math,statistics
import numpy as np
z=ZipFile(sys.argv[1])
root=next(k[:-len('MANIFEST.txt')] for k in z.namelist() if k.endswith('/MANIFEST.txt') and k.count('/')==1)
def read(k): return z.read(root+k).decode().splitlines()
man=read('MANIFEST.txt');print(man[0])
assert z.testzip() is None
for l in man[4:]:assert hashlib.sha256(z.read(root+l[68:])).hexdigest()==l[:64]
print(len(man)-4,'manifest digests match')
def ding(f): return read('results/DING2/'+f+'.txt')
nets=ding('route1/nets')
seeds=list(range(11,19))
models=set()
for l in nets:
 a,s=re.match(r'arm (\w+) seed (\d+)',l).groups()
 j=dict((x,float(v)) for x,v in re.findall(r'(ab|bc) [\d.]+/([\d.]+)',l))
 assert float(l.split('| right ')[1].split()[0])>=.95 and float(l.split('blocks 3:')[1].split()[0])>=.8 and j[a]>=.5 and j['ab' if a=='bc' else 'bc']<.2
 models.add((a,int(s)))
assert models==set(product(['ab','bc'],seeds))
print('All 8 pairs usable')
def stat(ratios):
 # products >= unchanged iff the product of ratios whose signs flip is <= 1
 v=[float(x) for x in ratios]
 p=sum(math.prod(q for q,b in zip(ratios,bits) if b)<=1 for bits in product([0,1],repeat=len(v)))/2**len(v)
 return tuple(round(x,6) for x in [statistics.geometric_mean(v),statistics.median(v),sum(x>1 for x in v),sum(x==1 for x in v),p])
T={};accuracy={}
for l in ding('route1/moves'):
 a,s,q,lr,t,acc=re.match(r'r_(\w+)_(\d+) \| task (\w+) \| step (\S+) \| .95 after (\S+) .*?end (\S+)',l).groups()
 k=(lr,q,int(s),a);assert k not in T
 T[k]=int(t) if t!='None' else 3010;accuracy[k]=float(acc)
print('Ratios: geometric mean, median, positive, tied, exact one-sided sign-flip p')
for lr in ['0.003','0.001']:
 def ratio(q):return [F(T[lr,q,s,'ab'],T[lr,q,s,'bc']) for s in seeds]
 d,b,n=map(ratio,['dab','dbc','dac'])
 I=[x/y for x,y in zip(b,d)]
 print('step',lr,'A1 median sqrt',statistics.median([math.sqrt(x) for x in I]),stat(I))
 for name,r in [('BC on dbc',b),('AB on dab',[1/x for x in d]),('BC on dac',n),('BC advantage dbc relative to dac',[x/y for x,y in zip(b,n)]),('AB advantage dab relative to dac',[x/y for x,y in zip(n,d)])]:
  print(name,stat(r),[round(float(u),3) for u in r])
 print('capped', [k for k in T if k[0]==lr and T[k]==3010])
print('All 16 two-call rows')
meas=[l for l in ding('route1_review/measure') if l.startswith('r_')]
assert len(meas)==16 and all('asked twice, worst place dab 1.000 dbc 1.000 dac 1.000' in l for l in meas)
print('Unseen triples, reconstruct MT19937 seed 21 rows. Compare replay with supplied rounded results.')
g=np.random.RandomState(21)
x=g.randint(0,2**32,(4000+1024*1200,4),dtype=np.uint32)%60
log=read('results/ASTRA_25DEC/unseen.txt')[2:34]
lower=[]
for q,c in [('dab',(0,1,3)),('dbc',(1,2,3))]:
 y=(x[:,c[0]]*60+x[:,c[1]])*60+x[:,c[2]]
 for s,a in product(seeds,['ab','bc']):
  k=('0.003',q,s,a);t=T[k];assert t<=1200
  seen=np.isin(y[:4000],y[4000:4000+1024*t]).sum()
  seen0=float(next(l for l in log if l.split()[:2]==[f'r_{a}_{s}',q]).split('test questions seen ')[1].split()[0]);assert abs(seen/4000-seen0)<.00051
  right=max(3800,round(4000*accuracy[k])-2)
  u=max(0,(right-seen)/(4000-seen)) if seen<4000 else 0
  lower.append(u)
print(len(lower),'replayed, >.62',sum(x>.62 for x in lower),'smallest nonzero',min(x for x in lower if x>0),'uninformative',sum(x==0 for x in lower))
def arm(path):
 return {l.split()[0]:(l.split('|')[1].strip(),float(re.search(r'bill ([\d.]+)M',l)[1])) for l in read('results/ARRANGE/'+path+'.txt')}
a,b,c=map(arm,['arm0','arm1','after/late_listing'])
keys=list(a)[:22];assert all(a[k][0]==c[k][0] for k in keys)
for f in [keys,[k for k in keys if a[k][0]=='FOUND' and b[k][0]!='FOUND']]:
 t,u=[round(sum(x[k][1] for k in f),1) for x in [a,c]]
 print('ARRANGE',len(f),t,u,'saved',round(100*(1-u/t),4),'percent')
# Exploratory sensitivity checks and the literal median versus the program's definition.
for ss in (seeds,[s for s in seeds if s!=16]):
 def ratio2(q):return [F(T['0.003',q,s,'ab'],T['0.003',q,s,'bc']) for s in ss]
 d,b,n=map(ratio2,['dab','dbc','dac'])
 print('n',len(ss),'exp(median(I)/2)',math.exp(statistics.median([math.log(x/y) for x,y in zip(b,d)])/2))
 print('BC vs dac',stat([x/y for x,y in zip(b,n)]),'AB vs dac',stat([x/y for x,y in zip(n,d)]))
# Strictly positive costs, column products exactly one in both tables.
# Common names and units. No fitting.
from exact_map import compare,loss,vertices
A=((F(1,1000),F(1,10**9),12000000),(F(1,10),10000000,F(1,10**9)),(10000,100,F(250,3)))
B=((F(1,10),F(1,10**9),12000000),(F(1,1000),10000000,F(1,10**9)),(10000,100,F(250,3)))
assert all(math.prod(col)==1 for a in (A,B) for col in zip(*a))
for w in (8,12,16):
 P=np.array([[a,b,20-a-b] for a in range(21) for b in range(21-a)])
 P=np.exp(w*(P/20.-1/3))
 i=(P@np.array(A,float).T).argmin(1);j=(P@np.array(B,float).T).argmin(1)
 print('grid W',w,'winner counts',np.bincount(i),'changes',sum(i!=j))
 assert len(set(i))==3 and all(i==j)
print('exact map equality',compare(A,B),'worst relative excess loss and witness',loss(A,B))
assert not compare(A,B) and loss(A,B)[0]>=99
I=((0,4,4),(1,2,3),(5,0,5));J=((0,8,8),(3,2,5),(7,0,7))
assert compare(I,J)
print('v1 identical winner maps including ties',compare(I,J))
S=((1,1,1),(1,2,2));D=((1,1,1),(2,1,2))
print('tie only: second methods win at',vertices(S,1),vertices(D,1),'equal',compare(S,D))
assert not compare(S,D)
# Position-balanced design. Count ordered adjacent pairs, compare replacement of AB with BC.
from collections import Counter
p=('abdc','cdba');q=('adbc','cbda')
assert list(map(Counter,zip(*p)))==list(map(Counter,zip(*q)))
print('position balance',list(map(Counter,zip(*p))))
# Check the vertex solver against direct winner sets on small integer grids.
import random
rng=random.Random(741)
for it in range(40):
 a=tuple(tuple(rng.randint(1,9) for _ in range(3)) for k in range(4))
 b=tuple(tuple(rng.randint(1,9) for _ in range(3)) for k in range(4))
 assert compare(a,tuple(tuple(2*v+1 for v in row) for row in a))
 r,i,v=loss(a,b)
 def prices(t,p):return [sum(c*d for c,d in zip(row,p)) for row in t]
 aa,bb=prices(a,v),prices(b,v)
 assert bb[i]==min(bb) and aa[i]/min(aa)-1==r
 for p in product(range(5),repeat=3):
  if not any(p):continue
  aa,bb=prices(a,p),prices(b,p)
  assert all(F(aa[j],min(aa))-1<=r for j,y in enumerate(bb) if y==min(bb))
print('40 synthetic map checks passed, 124 nonzero price triples per comparison')

"""Python 3.9+. Run with the path to the interim directory containing MANIFEST.txt."""
import sys, hashlib, re, math
from pathlib import Path
from statistics import median
from collections import defaultdict, Counter
from itertools import product
root=Path(sys.argv[1])
def lines(name): return (root/name).read_text().splitlines()
manifest=lines('MANIFEST.txt')
print(manifest[0])
files=set()
for line in manifest[4:]:
    name=line[68:]
    assert name not in files and hashlib.sha256((root/name).read_bytes()).hexdigest()==line[:64], name
    files.add(name)
print(len(files),'matching digests. Extra files:',sorted(str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and str(p.relative_to(root)) not in files))
def raw(folder):
    for p in sorted((root/'results/DING2'/folder).glob('s*.txt')):
        yield from p.read_text().splitlines()
depth=defaultdict(list)
for row in raw('depth/reg'):
    f=row.split(' | ')
    if f[0]=='a5' and 'sumpos' not in row:
        depth[tuple(x.split()[-1] for x in f[4:8])].append(float(f[8].split()[-1])>=.95)
for k,v in depth.items(): print('DEPTH1',k,sum(v),len(v))
method=defaultdict(dict)
for row in raw('method1'):
    m=re.match(r'once-(left|mid) loops 3 updates 30000 (\d+) \| step (\d+) \| right ([\d.]+)',row)
    if not m: continue
    arm,s,n,a=m.groups()
    if float(a)<.95: continue
    keys=[key for key,v in re.findall(r'\| (ab|bc|cd) read [\d.]+ used ([\d.]+)',row) if float(v)>=.5]
    method[arm].setdefault(s,{})[int(n)]=keys
for arm,byseed in method.items():
    first={s:next((d[n] for n in sorted(d) if d[n]),[]) for s,d in byseed.items()}
    print('METHOD1',arm,first)
    method[arm]={s:int('bc' in v) for s,v in first.items()}
l,m=method['left'],method['mid']
both=sorted(l.keys()&m.keys())
print('Both solved',[(s,l[s],m[s]) for s in both])
assert (len(m),sum(m.values()),len(l),sum(l.values()))==(9,8,7,0)
print('Fisher one-sided',math.comb(9,8)/math.comb(16,8))
d=sum(m[s]!=l[s] for s in both)
print('Matched descriptive one-sided sign test, all discordances favor mid',d,2**(-d))
blocks=defaultdict(dict)
for row in raw('block1'):
    b,s=row.split()[1:4:2]
    if float(row.split(' | ')[1].split()[1])>=.95:
        t=re.search(r'5pt step 0.001 after (\w+)',row)[1]
        blocks[b][s]=int(t) if t!='None' else 3001
for b,v in blocks.items(): print('BLOCK1',b,'solved',len(v),'also hit 5pt',sum(x<3001 for x in v.values()))
print('BLOCK1 pairs 4 faster than 3',sum(t<blocks['3'][s] for s,t in blocks['4'].items() if s in blocks['3']))
t={}
for row in lines('results/DING2/route/tune.txt'):
    z=re.match(r'r_(ab|bc)_(\d+) \| task (dab|dbc) \| step 0.003 \| .95 after (\w+)',row)
    if z:
        a,s,q,v=z.groups()
        t[s,a,q]=int(v) if v!='None' else 3010
fs=[]
for s in '1234':
    x,y,z,w=[t[s,a,q] for a in ('ab','bc') for q in ('dab','dbc')]
    fs.append(math.sqrt(y*z/(x*w)))
    print('ROUTE pilot',s,x,y,z,w,'same-task ratios',round(z/x,3),round(y/w,3),'factor',round(fs[-1],3))
print('median factor',median(fs))
calls=lines('results/DING2/route/call.txt')
print('two-call models',sorted(set(row.split()[0] for row in calls)),len(calls),'rows, min rounded',min(float(x) for row in calls for x in row.split()[-4:]))
for n in [6,7,8]: print(n,'pairs, p floor',2**-n,'max qualifying sign patterns',int(.01*2**n))
for n in (250,970,1600):print(n,'fixed-time expected training coverage, relevant triples and full tuples',*[round(1-(1-60**-k)**(1024*n),5) for k in (3,4)])
arms=[]
for a in range(3):
    rows=lines('results/ARRANGE/arm%d.txt'%a)
    d={}
    for row in rows:
        k,v=map(str.strip,row.split('|')[:2])
        if v=='FOUND': assert '40 of 40' in row
        d[k]=(v,float(re.search(r'bill ([\d.]+)M',row)[1]))
    assert len(d)==26
    arms.append(d)
    print('ARRANGE arm',a,Counter(v[0] for v in list(d.values())[:22]),'last four',Counter(v[0] for v in list(d.values())[22:]))
a,b,c=arms
keys=list(a)[:22]
assert list(a)==list(b)==list(c)
print('full-only over no companion',[k for k in keys if a[k][0]=='FOUND' and b[k][0]!='FOUND'])
assert all(a[k][0]=='FOUND' for k in keys if b[k][0]=='FOUND')
for group in [keys,list(a)]:
    full=sum(a[k][1] for k in group)
    lazy=sum(b[k][1]+(0 if b[k][0]=='FOUND' else a[k][1]) for k in group)
    print('logs only',len(group),'full, retry after no-companion failure (million), saved fraction',round(full,1),round(lazy,1),round(1-lazy/full,5))
def sortedp(v):return all(a<=b for a,b in zip(v,v[1:]))
for alphabet in ((1,2,3),(0,1,2,3),(-1,0,1,2)):
    total=bad=repair_bad=0
    for n in range(2,8):
        for v in product(alphabet,repeat=n):
            y=sortedp(v)
            for i in range(1,n):
                l,r=v[:i],v[i:]
                u,w=sortedp(l),sortedp(r)
                boundary=min(l[-1],min(r))
                bad+=(l[-1]*u*w==boundary)!=y
                repair_bad+=(u*w*(boundary==l[-1]))!=y
                total+=1
    print('sorted',alphabet,'cuts',total,'original misses',bad,'repair misses',repair_bad)
    assert not repair_bad and (bad==0)==(alphabet==(1,2,3))
# Two tables with identical winner regions but distinct normalized middle coordinates.
tables=(((0,4,4),(1,2,3),(5,0,5)),((0,8,8),(3,2,5),(7,0,7)))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
assert sub(tables[1][1],tables[1][0])==tuple(3*z for z in sub(tables[0][1],tables[0][0]))
assert sub(tables[1][2],tables[1][1])==sub(tables[0][2],tables[0][1])
def win(table,p):
    scores=[sum(a*b for a,b in zip(c,p)) for c in table]
    return tuple(i for i,v in enumerate(scores) if v==min(scores))
grid=list(product(range(21),repeat=3))
assert all(win(tables[0],p)==win(tables[1],p) for p in grid)
print('SAME_MAP winner sets including ties agree on',len(grid),'price triples. Strict winners',sorted({w for p in grid if len(w:=win(tables[0],p))==1}))
for t in tables:
    print('Normalized table', [tuple(round((x-min(c))/(max(c)-min(c)),4) for x,c in zip(row,zip(*t))) for row in t])

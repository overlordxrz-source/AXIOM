"""python3 check.py path/to/AXIOM_FOR_ASTRA_2026-12-25_v3.zip. Requires scipy and numpy. No archive code is run."""
import sys,hashlib,zipfile,math,collections,itertools
from fractions import Fraction
from itertools import combinations
z=zipfile.ZipFile(sys.argv[1])
root=next(k[:-len('MANIFEST.txt')] for k in z.namelist() if k.count('/')==1 and k.endswith('/MANIFEST.txt'))
def read(f):return z.read(root+f).decode().splitlines()
man=read('MANIFEST.txt')
assert z.testzip() is None
for line in man[4:]:assert hashlib.sha256(z.read(root+line[68:])).hexdigest()==line[:64]
print(man[0],len(man)-4,'digests agree')
def lines(f):return read('results/PAIRS1/'+f+'.txt')
grp={int(l.split()[1]):int(l.split()[2]) for l in lines('wide_gen') if l.startswith('G ')}
print(len(grp),'companions;',len(set(grp.values())),'groups')
def tables(name):
 d={}
 for side in '01':
  for l in lines(name.replace('#',side)):
   if l.startswith('L '):
    i,v=map(int,l.split()[1:3])
    assert i not in d
    r=frozenset(l.split('|')[-1].split())
    if v in (1,2):assert len(r)==int(l.split()[v+1+1])
    d[i]=(v,r)
 assert sorted(d)==list(range(7595))
 return d
orig=tables('wide_count_#');same=tables('recount_#.same');assert orig==same
d=tables('recount_#.pooled')
print('same-list match, pooled label changes:',[(i,orig[i][0],d[i][0]) for i in d if d[i][0]!=orig[i][0]])
counts=collections.Counter(v for v,r in d.values());print('pooled',counts)
loop={i:frozenset(tuple(sorted(map(int,k.split(',')))) for k in r) for i,(v,r) in d.items() if v==2}
n=len(loop);total=n+counts[3]+counts[4]+56
M=math.comb(len(grp),2)
print('D',n,total,n/total,'C',sum(map(len,loop.values())),n*M,sum(map(len,loop.values()))/(n*M))
print('Expected tries with replacement, uniform loop then independent uniform pairs',sum(M/len(r) for r in loop.values())/n)
print('Expected tries without replacement',sum((M+1)/(len(r)+1) for r in loop.values())/n)
import ast
ids=ast.literal_eval(next(l.split('found ')[1] for l in read('results/PAIRS1_review/own_numbers_pooled.txt') if l.startswith('foreign loops found')))
assert len(ids)==len(set(ids))==54 and all(loop[i].isdisjoint(loop[j]) for i,j in combinations(ids,2))
print('A, verified pairwise distinct witness of size',len(ids))
pairs={i:frozenset(tuple(sorted((grp[x],grp[y]))) for x,y in p) for i,p in loop.items()}
def left(s):return sum(not any(x in s and y in s for x,y in p) for p in pairs.values())
witness={0,1,2,3,8,13,15,21,22,25,26,27,38,39,40,42,43,66,72}
print('N2 from reported 19 groups:',left(witness),'left')
print('Group 0 can appear',sum(any(0 in t for t in s) for s in pairs.values()),'required',sum(all(0 in t for t in s) for s in pairs.values()))
choice={(0,13),(0,1),(0,3),(0,8),(0,2),(0,27),(0,22),(0,40),(0,25),(2,13),(15,15),(1,13),(0,21),(1,2),(38,39),(2,8),(3,8),(6,42),(0,43)}
print('N1 witness leaves',sum(not (choice & p) for p in pairs.values()))
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import coo_matrix
def solve(pair_mode=False,k=19):
    items=sorted(set().union(*pairs.values()) if pair_mode else set(grp.values()))
    var={x:j for j,x in enumerate(items)}
    c=[0.]*len(items)
    row=[]; col=[]; data=[]; b=[]
    def add(cols,rhs,negative=None):
        for j in cols:
            row.append(len(b)); col.append(j); data.append(1.)
        if negative is not None:
            row.append(len(b)); col.append(negative); data.append(-1.)
        b.append(rhs)
    add(range(len(items)),k)
    for profile,num in collections.Counter(pairs.values()).items():
        if pair_mode:
            idx=len(c); c.append(-num)
            add([idx],1)
            row.append(len(b)); col.append(idx); data.append(1.)
            for p in profile:
                row.append(len(b)); col.append(var[p]); data.append(-1.)
            b.append(0)
        else:
            local=collections.defaultdict(list); start=len(c)
            for p in profile:
                for g in set(p): local[g].append(len(c))
                c.append(-num)
            add(range(start,len(c)),1)
            for g,idx in local.items(): add(idx,0,var[g])
    mat=coo_matrix((data,(row,col)),shape=(len(b),len(c))).tocsc()
    out=milp(c,integrality=np.arange(len(c))<len(items),bounds=Bounds(0.,1.),
             constraints=LinearConstraint(mat,-np.inf,b),options={'time_limit':25,'mip_rel_gap':0.0})
    print('N1' if pair_mode else 'N2', k, out.message)
    if out.x is None: return
    keep={x for x in items if out.x[var[x]]>.5}
    miss=sum(not(p & keep) for p in pairs.values()) if pair_mode else left(keep)
    assert len(keep)<=k and abs(n+out.fun-miss)<1e-4
    print('residual',miss,'numerical lower bound',n+out.mip_dual_bound,'selection',sorted(keep))
solve(False)
solve(True)
for k in (18,17,16,15,14,13,12):solve(False,k)

"""Exploratory screen. Run with an optional Hunspell dictionary path.
No files are downloaded or changed. Only use short strings here."""
from itertools import product,combinations
from pathlib import Path
from collections import Counter
import re,sys,hashlib

def reps(s):
    return sorted({s[i:j] for i in range(len(s)) for j in range(i+2,len(s)+1)
                   if s.find(s[i:j],j)>=0},key=lambda p:(len(p),p))

def joins(s,known):
    # Minimum binary joins to concatenate a segmentation into ready pieces.
    dp=list(range(len(s)+1))
    for i in range(len(s)):
        dp[i+1]=min(dp[i+1],dp[i]+1)
        for z in known:
            if s.startswith(z,i): dp[i+len(z)]=min(dp[i+len(z)],dp[i]+1)
    return dp[-1]-1

def optimal(s):
    r=reps(s)
    best=len(s)-1
    for m in range(1,len(r)+1):
        for shared in combinations(r,m):
            cost=0
            for i,z in enumerate(shared):
                cost+=joins(z,shared[:i])
            best=min(best,cost+joins(s,shared))
    return best

def greedy(s,last=False):
    a=list(s)
    n=0
    known=set()
    while len(a)>1:
        counts=Counter(zip(a,a[1:]))
        ranks=list(counts)
        if last:ranks.reverse()
        pair=max(ranks,key=counts.get)
        if counts[pair]<2:return n+len(a)-1
        token=''.join(pair)
        if token not in known: n+=1
        known.add(token)
        b=[]
        i=0
        while i<len(a):
            if tuple(a[i:i+2])==pair:
                b.append(token);i+=2
            else:
                b.append(a[i]);i+=1
        a=b
    return n

# Independent breadth-first enumeration for short binary targets.
def bfs(s):
    q={frozenset(s)}
    for t in range(len(s)):
        if any(s in state for state in q):return t
        q={state|{x+y} for state in q for x in state for y in state
            if x+y in s and x+y not in state}
    raise AssertionError
for n in range(1,8):
    for w in product('ab',repeat=n):
        s=''.join(w)
        assert optimal(s)==bfs(s)
print('Verified by breadth-first search on 254 nonempty binary strings through length 7.')
for s in ['ab','aba','abab','aaaa']:
    print(s,len(s)-1,optimal(s))
print('Blind successes out of 36 programs:',
      sum(x+y=='abab' for t in [''.join(p) for p in product('ab',repeat=2)]
          for x,y in product(['a','b',t],repeat=2)))
for length in range(4,11):
    fails=[]
    for w in product('ab',repeat=length):
        s=''.join(w)
        o=optimal(s)
        if min(greedy(s),greedy(s,True))>o:
            fails.append(s)
    if fails:
        print('first misses of both greedy variants',length,len(fails),fails[:5])
        x=fails[0]
        print('example, optimum, BFS, greedy L/R',x,optimal(x),bfs(x),greedy(x),greedy(x,True))
        break
# Both arms now have the same four straight-line operations. Indices 0,1
# denote a,b, subsequent indices denote outputs in construction order.
seed=(0,0,2,2,3,3,4,4)
edits=Counter()
pool=Counter()
for args in product(*(range(2+i//2) for i in range(8))):
    vals=['a','b']
    for i in range(0,8,2):
        vals.append(vals[args[i]]+vals[args[i+1]])
    d=sum(a!=b for a,b in zip(args,seed))
    pool[d]+=1
    if vals[-1]=='aaabaab':
        edits[d]+=1
print('4 joins, exact blind',sum(edits.values()),'of',sum(pool.values()))
print('rewires: (changed tokens, successes, shell size)',[(i,edits[i],pool[i]) for i in range(9)])
assert min(edits)==2
if len(sys.argv)<2:sys.exit(0)
raw=Path(sys.argv[1]).read_bytes()
print('Dictionary SHA-256',hashlib.sha256(raw).hexdigest())
words={l.split('/')[0] for l in raw.decode('utf-8').splitlines()[1:]}
words=sorted(w for w in words if re.fullmatch('[a-z]{4,16}',w))
summary=Counter()
scale=Counter()
examples=[]
for s in words:
    flat=len(s)-1
    opt=optimal(s)
    g=greedy(s)
    g2=min(g,greedy(s,True))
    assert opt<=g2<=g<=flat
    if opt<flat:
        summary['compressible']+=1
        summary['greedy_hits_first_saving']+=int(g<flat)
        summary['greedy_optimal']+=int(g==opt)
        summary['two_ties_optimal']+=int(g2==opt)
        scale[flat-opt]+=1
        if g2>opt:examples.append((s,flat,opt,g,g2))
print('entries',len(words),'counts',dict(summary),'savings',dict(sorted(scale.items())))
print('both greedy orders missed optimum',len(examples),examples[:5])

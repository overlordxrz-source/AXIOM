# Own recount from the existing pooled table. No loop is counted or labelled; only stored lines are read.
import sys,re
from fractions import Fraction
from math import comb
P='/Users/overlord/Projects/AXIOM/results/PAIRS1/'
# groups: 'G id group ...'
g={}
for ln in open(P+'wide_gen.txt'):
    m=re.match(r'G (\d+) (\d+) ',ln)
    if m:g[int(m[1])]=int(m[2])
members={}
for a,b in g.items():members.setdefault(b,[]).append(a)
print('companions',len(g),'groups',len(members))
# loops with label 2: 'L id 2 0 npairs ...| h | v | a,b a,b'
loops=[]
for s in '01':
    for ln in open(P+f'recount_{s}.pooled.txt'):
        f=ln.split()
        if f and f[0]=='L' and f[2]=='2':
            ps=[tuple(map(int,q.split(','))) for q in ln.rsplit('|',1)[1].split()]
            assert len(ps)==int(f[4]),ln
            loops.append(ps)
n=len(loops);print('loops needing a pair',n)
def left_groups(S):
    S=set(S);return sum(1 for ps in loops if not any(g[a] in S and g[b] in S for a,b in ps))
def left_single(S):
    S=set(S);return sum(1 for ps in loops if not any(a in S and b in S for a,b in ps))
g19=[0,1,2,3,8,13,15,21,22,25,26,27,38,39,40,42,43,66,72]
g14=[0,1,2,3,8,13,15,21,22,25,27,40,42,43]
g13=[0,1,2,3,8,13,15,21,22,25,27,40,42]
for nm,S in(('19 groups',g19),('14 groups',g14),('13 groups',g13)):
    allm=[a for b in S for a in members[b]]
    first=[min(members[b]) for b in S]
    print(nm,'left',left_groups(S),'served',n-left_groups(S),'| single helpers inside',len(allm),'| all of them kept, counted without groups',left_single(allm),'| only the first of each group kept',left_single(first))
pr=[(0,13),(0,1),(0,3),(0,8),(0,2),(0,27),(0,22),(0,40),(0,25),(2,13),(15,15),(1,13),(0,21),(1,2),(38,39),(2,8),(3,8),(6,42),(0,43)]
key=lambda a,b:tuple(sorted((g[a],g[b])))
print('19 group pairs',len(set(pr)),'left',sum(1 for ps in loops if not any(key(a,b) in set(pr) for a,b in ps)))
M=comb(len(g),2);print('all pairs',M)
r=[len(ps) for ps in loops]
print('with putting back',float(sum(Fraction(M,k) for k in r)/n),'without',float(sum(Fraction(M+1,k+1) for k in r)/n),'| one mean chance',sum(r)/(n*M),'one over it',n*M/sum(r))
r.sort();print('valid pairs per loop min, median, max',r[0],r[n//2],r[-1])

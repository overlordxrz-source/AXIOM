"""Development family: how many really different sets of valid pairs stand behind the loops that need a pair, and what the present rule and the proposed numbers give.  python3 -B groups.py FILE"""
import sys
sys.dont_write_bytecode=True
import tables as T, pairs_read as P
from collections import Counter
C,L=P.read([sys.argv[1]]); sol=[set(x[1]) for x in L.values() if x[0]==2]; g=Counter(frozenset(s) for s in sol)
print('loops that need a pair %d | different sets of valid pairs %d | largest group of loops with the same set %d'%(len(sol),len(g),max(g.values())))
P.judge('dev',len(C),[x[0] for x in L.values()],sol)
for sh in(1,.9): print('share %.1f: anchor number %s, fewest pairs %s, fewest companions with a full pair %s (found, certified)'%(sh,*[T.cover(sol,k,sh) for k in('touch','pair','parts')]))
print('largest foreign choice, exact (found, upper bound)',T.packing([frozenset(frozenset(p) for p in s) for s in sol]),'| no common companion',T.packing([frozenset(a for p in s for a in p) for s in sol]))

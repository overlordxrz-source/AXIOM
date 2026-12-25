# Section 6: "rename everything (words for things AND for relations), the address must stay; break one relation, the address must move."
# Section 5, T4.3: "same method, two roles exchanged: the intermediate step must change". Small worlds: 3 things, 3 relations, each relation has a word.
from itertools import product,permutations,combinations
T=range(3);W=range(4)            # things, words in the common list
E=[(a,b) for a in T for b in T if a!=b]
def canon(s,marks=()):           # smallest form over all renamings of things and of relation words (one-to-one)
    best=None
    for p in permutations(T):
        q=sorted((p[a],p[b],w) for a,b,w in s)
        for order in permutations(sorted({w for *_,w in s})):
            m={w:i for i,w in enumerate(order)}
            c=(tuple(sorted((a,b,m[w]) for a,b,w in q)),tuple(p[x] for x in marks))
            if best is None or c<best:best=c
    return best
S=[tuple((e[0],e[1],w) for e,w in zip(es,ws)) for es in combinations(E,3) for ws in product(W,repeat=3)]
C={frozenset(s):canon(s) for s in S}
print(len(S),'small problems (3 things, 3 worded relations),',len(set(C.values())),'different builds after renaming')
def count(name,f):
    n=u=0
    for s in S:
        for i in range(3):
            for r in f(s,i):
                n+=1;u+=canon(r)==C[frozenset(s)]
    print(f'  break = {name}: {n} breaks, {u} ({u/n:.0%}) are undone by a renaming, so one demand says stay and the other says move')
count('leave one relation out',lambda s,i:[s[:i]+s[i+1:]])
count('give one relation another word from the list',lambda s,i:[s[:i]+((s[i][0],s[i][1],w),)+s[i+1:] for w in W if w!=s[i][2]])
count('turn one relation round',lambda s,i:[s[:i]+((s[i][1],s[i][0],s[i][2]),)+s[i+1:]] if (s[i][1],s[i][0]) not in {(a,b) for a,b,_ in s} else [])
n=same=0
for s in S:
    for x,y in combinations(T,2):
        z={x:y,y:x};n+=1;same+=canon(tuple((z.get(a,a),z.get(b,b),w) for a,b,w in s))==C[frozenset(s)]
print(f'T4.3 read as "two things exchange all their roles": {n} exchanges, address unchanged in {same} ({same/n:.0%}) for every address that keeps demand 1')
n=same=0
for s in S:
    for g,u in permutations(T,2):      # given, sought
        n+=1;same+=canon(s,(g,u))==canon(s,(u,g))
print(f'T4.3 read as "given and sought exchanged, relations stay": {n} exchanges, address may stay (symmetry) in {same} ({same/n:.0%}); the others are different builds')

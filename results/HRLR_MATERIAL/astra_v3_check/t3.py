# What do the two demands of section 6 force? Small unlabelled graphs = builds; renaming = permuting the points.
from itertools import combinations,permutations
def classes(n):
    E=list(combinations(range(n),2)); P=[{e:tuple(sorted((p[e[0]],p[e[1]]))) for e in E} for p in permutations(range(n))]
    canon={}
    for m in range(1<<len(E)):
        g=frozenset(e for i,e in enumerate(E) if m>>i&1)
        if g not in canon:
            orb={frozenset(q[e] for e in g) for q in P}
            for h in orb: canon[h]=min(map(lambda s:tuple(sorted(s)),orb))
    return E,canon
def least_colours(nb):
    V=sorted(nb,key=lambda v:-len(nb[v]))
    def ok(k):
        col={}
        def go(i):
            if i==len(V):return True
            v=V[i];used={col[u] for u in nb[v] if u in col}
            for c in range(min(k,max(col.values(),default=-1)+2)):
                if c not in used:
                    col[v]=c
                    if go(i+1):return True
                    del col[v]
            return False
        return col if go(0) else None
    k=1
    while not ok(k):k+=1
    return k,ok(k)
for n in(4,5):
    E,canon=classes(n); C=set(canon.values())
    for how in('one relation taken away','one relation moved'):
        nb={c:set() for c in C}; clash=0
        for c in C:
            g=set(c)
            for e in g:
                for h in ([g-{e}] if how.endswith('away') else [g-{e}|{f} for f in E if f not in g]):
                    d=canon[frozenset(h)]
                    if d==c: clash+=1
                    else: nb[c].add(d); nb[d].add(c)
        k,col=least_colours(nb)
        same=sum(col[a]==col[b] for a,b in combinations(C,2))
        print(f'{n} points, {len(C)} different builds, break = {how}: an address with {k} values meets both demands; {same} of {len(C)*(len(C)-1)//2} pairs of different builds then share an address; breaks that give the same build again (demands contradict each other): {clash}')
# Astra's shifted code: address = (relation + field) mod 10. If renaming may turn field 0's text into field 1's text (nothing left that shows the field), is demand 1 kept?
v=lambda d,i,s:(i+d*s)%10
print("Astra's shift: relations whose address changes when the renaming also removes the mark of the field:",sum(v(0,i,1)!=v(1,i,1) for i in range(10)),'of 10; when the renaming stays inside a field:',sum(v(d,i,1)!=v(d,i,1) for d in(0,1) for i in range(10)))

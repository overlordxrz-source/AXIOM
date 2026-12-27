from itertools import product, permutations, combinations
from functools import lru_cache
from fractions import Fraction
from collections import Counter
import operator
letters = 'abcdef'
for p, trip in [('I', 'abc abd bae cae fad'), ('II','ebc ebd bea bad fbc')]:
    raw=trip.split()
    assert len(set(map(frozenset,raw)))==5
    def admissible(row, clauses):
        return all(row[letters.index(x)] == int(row[letters.index(y)]==row[letters.index(z)]==0) for x,y,z in clauses)
    def bits(v):
        return ''.join(map(str,v))
    rows=[row for row in product([0,1],repeat=6) if admissible(row,raw)]
    print(p, list(map(bits,rows)))
    assert len(rows)==len(set(row[:5] for row in rows))==4
    for omit in raw:
        print('without',omit,sum(admissible(row,[t for t in raw if t!=omit]) for row in product([0,1],repeat=6)))
    print('yes',tuple(map(sum,zip(*rows))), 'weights',sorted(map(sum,rows)), 'incidence',Counter(''.join(raw)))
    print('balanced', {letters[i]:bits(col) for i,col in enumerate(zip(*rows)) if sum(col)==2}, 'f',bits(row[5] for row in rows))
    for op,selection in [(min,(0,2)),(max,(0,2)),(lambda *v:int(sum(v)>1),(0,1,2) if p=='I' else (0,2,3)),(lambda *v:sum(v)%2,(0,1,2))]:
        witness=tuple(op(*d) for d in zip(*(rows[i] for i in selection)))
        print('missing',bits(witness))
        assert witness not in rows
    def cost(queries):
        return [min(k for k in range(1,len(queries)+1) if all(other==row or any(other[i]!=row[i] for i in queries[:k]) for other in rows)) for row in rows]
    pairs=[s for s in combinations(range(6),2) if len(set((row[s[0]],row[s[1]]) for row in rows))==4]
    print('separating pairs',pairs)
    all_costs=[cost(order) for order in permutations(range(6))]
    @lru_cache(None)
    def adapt(rem):
        if len(rem)<2:return 0
        return len(rem)+min(adapt(A)+adapt(B) for j in range(6) if (A:=tuple(r for r in rem if r[j])) and (B:=tuple(r for r in rem if not r[j])))
    print('optima',min(map(max,all_costs)),Fraction(min(map(sum,all_costs)),4),Fraction(adapt(tuple(rows)),4))
    print('fixed depths',cost([3,1,4] if p=='I' else [1,2]))
    answered=[(row[1],row[(3 if row[1] else 4) if p=='I' else 2]) for row in rows]
    print('two-question policy',answered)
    assert len(set(answered))==4

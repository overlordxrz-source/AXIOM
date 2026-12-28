from fractions import Fraction
from itertools import product

# One random tape per search direction, starting spot and skip coin.
def run(which, w, jobs, start, step, coin):
    queries = []
    def fetch(bits, index):
        queries.append((bits, index))
        return bits[index]
    walk = [(start + step*i) % 3 for i in range(3)]
    order = [[], [0,1,2], walk, walk[:1], walk if coin==0 else []][which]
    found = any(fetch(w,j) for j in order)
    out = []
    for job in jobs:
        left, right = fetch(job,0), fetch(job,1)
        d = (left and right) if found else fetch(job,2)
        out.append((d,left or right))
    return len(queries),out

bits = list(product((0,1), repeat=3))
tapes = list(product(range(3),(-1,1),range(3)))
results = {}
n=0
for w in bits:
    legal = [t for t in bits if not any(w) or t[0]*t[1]==t[2]]
    for jobs in product(legal,repeat=3):
        n += 1
        expect = [(t[2],max(t[:2])) for t in jobs]
        for which in range(5):
            total=0
            for tape in tapes:
                bill,out=run(which,w,jobs,*tape)
                assert out==expect
                total += bill
            results[which,w]=max(results.get((which,w),0), Fraction(total,len(tapes)))
assert n==960
print('legal cases',n,'individual runs',n*len(tapes)*5)
targets = [(9,9),(9,12),(8,12),(9,10),(Fraction(26,3),10)]
for i,(label,expect) in enumerate(zip(['skip','fixed','shuffle','one','mix'],targets)):
    pair=max(results[i,w] for w in bits if any(w)),results[i,(0,0,0)]
    print(label,*pair)
    assert pair==expect
for w in [(1,0,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1)]:
    print(w,*[results[i,w] for i in range(5)])
assert results[1,(1,0,0)]==7 and results[1,(0,0,1)]==9
assert results[2,(1,0,1)]==Fraction(22,3) and results[2,(1,1,1)]==7
assert results[3,(0,0,1)] > results[4,(0,0,1)] == Fraction(26,3)

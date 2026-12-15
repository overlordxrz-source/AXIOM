"""Check the F003b extremal claim on full small grids."""
import json
import resource
from math import comb
from experiments.f003 import identify, subsets


def shadow(left, right, k):
    masks = [sum(1 << j for j,y in enumerate(right) if not x & y) for x in left]
    if (masks[0] & (masks[0]-1)).bit_count()-1 >= k:
        raise ValueError('failed singleton mutation')
    least = len(right)
    for u in range(1, 1 << len(left)):
        v = 0
        for i, mask in enumerate(masks):
            if u >> i & 1:
                v |= mask
        least = min(least, v.bit_count()-u.bit_count())
    if least != k:
        raise ValueError(('surplus', k, least))
    return {'families': u, 'minimum': least}


def strategy(ask, left, right, full):
    for x in left:
        if ask(x):
            choices = [y for y in right if not y & x]
            for y in choices[:-1]:
                if ask(y):
                    return full ^ (x | y)
            return full ^ (x | choices[-1])
    return 1


def scan(k):
    n = 2*k+1
    full = (1 << n)-1
    q = subsets(n,k)
    left, right = [x for x in q if x & 1], [x for x in q if not x & 1]
    budget = comb(2*k,k-1)+k
    tasks = [(full ^ (x|y), x, y) for x in q for y in q if x<y and not x&y]
    if len(tasks)*2 != comb(n,k)*(k+1):
        raise ValueError('task grid')
    longest = 0
    prefixes = {}
    for s,a,b in tasks:
        trace = []
        def ask(x):
            hit = x in (a,b)
            trace.append((x, hit))
            return hit
        if strategy(ask, left, right, full) != s:
            raise ValueError('wrong selector')
        longest = max(longest,len(trace))
        if len(trace) >= budget:
            prefixes.setdefault(tuple(trace[:budget-1]), set()).add(s)
    ambiguous = sum(len(labels)>1 for labels in prefixes.values())
    if longest != budget or not ambiguous:
        raise ValueError('depth or truncation control')
    if k == 2 and identify(tasks,q) != budget:
        raise ValueError('independent minimax mismatch')
    return dict(k=k, tasks=len(tasks), maximum=longest, ambiguous_prefixes=ambiguous,
                shadow=shadow(left,right,k) if k <= 3 else None)


if __name__ == '__main__':
    for k in range(2,6):
        print(json.dumps(scan(k)), flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 512*1024**2:
            raise MemoryError('macOS RSS')

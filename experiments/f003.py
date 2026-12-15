"""Selector parity. Integer world masks, unrestricted exact decision costs."""
from functools import cache
from itertools import combinations
import json
import resource


def subsets(n,k):
    return [sum(1 << i for i in indices) for indices in combinations(range(n),k)]


def root_costs(target, masks, all_worlds):
    @cache
    def total(s):
        if not (target & s) or not (s & ~target):
            return 0
        return s.bit_count()+min(total(s & m)+total(s & ~m) for m in masks if s & m and s & ~m)
    costs = [all_worlds.bit_count()+total(m)+total(all_worlds ^ m) for m in masks]
    total.cache_clear()
    return costs


def identify(tasks, questions):
    @cache
    def worst(active):
        if len({s for s,a,b in active}) == 1:
            return 0
        candidates = []
        for q in questions:
            yes = frozenset(t for t in active if q in t[1:])
            if yes and yes != active:
                candidates.append(1+max(worst(yes), worst(active-yes)))
        return min(candidates)
    return worst(frozenset(tasks))


def scan(k):
    n = 2*k+1
    size = 1 << n
    full = (1 << size)-1
    labels = [1 << i for i in range(n)]
    masks = [sum(1 << w for w in range(size) if w & bit) for bit in labels]
    qs = subsets(n,k)
    cells = {}
    for j in range(k+1):
        for u in subsets(n,j):
            parts = {}
            for w in range(size):
                parts[w & u] = parts.get(w & u,0) | (1 << w)
            cells[u] = tuple(parts.values())

    def informative(target):
        return {u for u, parts in cells.items()
                if any(2*(target & s).bit_count() != s.bit_count() for s in parts)}

    if 1 not in informative(masks[0]):
        raise ValueError('dictator control')
    tasks = {}
    count = 0
    for selector in labels:
        for a in qs:
            if selector & a:
                continue
            b = (size-1) ^ (selector|a)
            target = sum(1 << w for w in range(size)
                         if (w & (b if w & selector else a)).bit_count() % 2)
            if informative(target) != {a,b}:
                raise ValueError('conditional balance')
            costs = root_costs(target,masks,full)
            expected = [(k+1)*size + (0 if i == selector else size//2) for i in labels]
            if costs != expected or costs[labels.index(a & -a)] == min(costs):
                raise ValueError('wrong root')
            found_a = sum(i for i in labels if (target >> i) & 1)
            found_b = sum(i for i in labels if ((target >> (size-1-i)) & 1) != k%2)
            if (a,b) != (found_a,found_b):
                raise ValueError('membership')
            tasks.setdefault((selector,min(a,b),max(a,b)),set()).add(target)
            count += 1
    if any(len(ts) != 2 for ts in tasks.values()):
        raise ValueError('orientation')
    return dict(k=k, ordered=count, unordered=len(tasks), worlds=size, best_total=min(costs),
                other_total=max(costs), minimax=identify(tasks,qs) if k==2 else None)


if __name__ == '__main__':
    for k in (2,3):
        print(json.dumps(scan(k)),flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 512*1024**2:
            raise MemoryError('macOS RSS')

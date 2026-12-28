# replicate the bridging-reading expression of methods.py part1 to see which supports it produces
import random, collections
P = 2**31 - 1
r = random.Random(0); c = collections.Counter()
for _ in range(20000):
    n1, n2 = r.randint(2, 4), r.randint(2, 4); W = n1 + n2
    v = [r.randrange(1, P) if j in (r.randrange(n1), n1 + r.randrange(n2)) else 0 for j in range(W)]
    s = [j for j in range(W) if v[j]]
    left = sum(1 for j in s if j < n1); right = len(s) - left
    c["empty" if not s else ("both sides" if left and right else "one side only")] += 1
print(dict(c))

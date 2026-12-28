import random, itertools, time
P = 2147483647
def add(B, v):
    v = list(v)
    for p, b in B:
        if v[p]: f = v[p]; v = [(x - f * y) % P for x, y in zip(v, b)]
    p = next((i for i, x in enumerate(v) if x), None)
    if p is None: return False
    iv = pow(v[p], -1, P); B.append((p, [x * iv % P for x in v])); return True
def basis(rows):
    B = []; [add(B, x) for x in rows]; return B
def inside(B, v): return not add(list(B), v)

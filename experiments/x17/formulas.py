"""X17 gate A: read the published physics formulas AS TEXT (syntax tree only, never executed) and bring them to one notation.
Guards built in: variables and constants lose their names; every constant is 'some fitted number'; equal formulas written differently get one form
(products flattened, common factors pulled out of sums, no negative powers inside sums); what a standard method finds without search is stripped (reduce)."""
import ast, re, math, itertools, numpy as np
from fractions import Fraction as Q
PATH = 'research/external/srsd_feynman/feynman.py.txt'; FN = ('sin', 'cos', 'tan', 'exp', 'log', 'tanh', 'asin', 'acos')
# product: ('M', coef, ((atom, power), ...)); atom: ('v', i) | ('S', (products...)) | ('F', name, product)
def key(a): return repr(exact(a))   # merging needs equal inner numbers too (first version merged exp(u)+exp(-u); found by the check against the source)
def exact(t): return t if t[0] == 'v' else ('M', round(t[1], 9), tuple(sorted(((exact(a), str(p)) for a, p in t[2]), key=repr))) if t[0] == 'M' else ('S', tuple(sorted((exact(m) for m in t[1]), key=repr))) if t[0] == 'S' else ('F', t[1], exact(t[2]))
def strip(t): return t if t[0] == 'v' else ('M', tuple(sorted(((strip(a), str(p)) for a, p in t[2]), key=repr))) if t[0] == 'M' else ('S', tuple(sorted((strip(m) for m in t[1]), key=repr))) if t[0] == 'S' else ('F', t[1], strip(t[2]))
def M(c, fs):
    d = {}; ex = [(a, p) for a, p in fs if a[0] == 'F' and a[1] == 'exp']
    if len(ex) > 1 or any(p != 1 for _, p in ex):   # exp(a)^p exp(b) = exp(pa + b)
        g = add([mul(M(float(p), ()), a[2]) for a, p in ex]); fs = [x for x in fs if x not in ex]
        if g[2]: fs = fs + [(('F', 'exp', g), Q(1))]
        else: c = c * math.exp(g[1])
    for a, p in fs: k = key(a); d[k] = (a, d[k][1] + p) if k in d else (a, p)
    return ('M', c, tuple(sorted(((a, p) for a, p in d.values() if p), key=lambda x: (repr(strip(x[0])), x[1]))))
def mul(a, b): return M(a[1] * b[1], a[2] + b[2])
def pw(a, p):
    if p == int(p): return M(a[1] ** int(p), [(x, q * p) for x, q in a[2]])
    return M(abs(a[1]) ** float(p) * 1., [(x, q * p) for x, q in a[2]])
def add(ts):
    fl = []
    for t in ts:
        if len(t[2]) == 1 and t[2][0][0][0] == 'S' and t[2][0][1] == 1: fl += [mul(M(t[1], ()), s) for s in t[2][0][0][1]]
        else: fl.append(t)
    d = {}
    for t in fl: k = key(M(1., t[2])); d[k] = M(d[k][1] + t[1], t[2]) if k in d else t
    fl = [t for t in d.values() if abs(t[1]) > 1e-12]
    if not fl: return M(0., ())
    if len(fl) == 1: return fl[0]
    at = {key(a): a for t in fl for a, _ in t[2]}; com = [(a, min(dict((key(b), p) for b, p in t[2]).get(k, 0) for t in fl)) for k, a in at.items()]; com = [(a, p) for a, p in com if p]
    inv = M(1., [(a, -p) for a, p in com]); fl = sorted([mul(t, inv) for t in fl], key=lambda t: (repr(strip(t)), key(M(1., t[2])), t[1])); c = fl[0][1]; fl = [M(t[1] / c, t[2]) for t in fl]
    return M(c, tuple(com) + ((('S', tuple(fl)), Q(1)),))
def fun(n, a): return M(1., ((('F', n, a), Q(1)),)) if a[2] else M(getattr(math, n)(a[1]), ())
def conv(n, C):
    if isinstance(n, ast.BinOp):
        a, b = conv(n.left, C), conv(n.right, C); o = type(n.op).__name__
        if o == 'Pow': assert not b[2]; return pw(a, Q(b[1]).limit_denominator(12))
        return {'Mult': lambda: mul(a, b), 'Div': lambda: mul(a, pw(b, Q(-1))), 'Add': lambda: add([a, b]), 'Sub': lambda: add([a, mul(M(-1., ()), b)])}[o]()
    if isinstance(n, ast.UnaryOp): return mul(M(-1., ()), conv(n.operand, C))
    if isinstance(n, ast.Constant): return M(float(n.value), ())
    if isinstance(n, ast.Subscript): return M(1., ((('v', n.slice.value), Q(1)),))
    if isinstance(n, ast.Name): return M(C[n.id], ())
    if isinstance(n, ast.Attribute): return M(math.pi, ())
    if isinstance(n, ast.Call): f = n.func.attr; a = conv(n.args[0], C); return pw(a, Q(1, 2)) if f == 'sqrt' else fun({'arcsin': 'asin', 'arccos': 'acos'}.get(f, f), a)
    raise ValueError(ast.dump(n))
def ev(t, x):
    if t[0] == 'v': return x[t[1]]
    if t[0] == 'S': return sum(ev(m, x) for m in t[1])
    if t[0] == 'F': return getattr(np, {'asin': 'arcsin', 'acos': 'arccos'}.get(t[1], t[1]))(ev(t[2], x))
    r = t[1] + 0j
    for a, p in t[2]: r = r * (ev(a, x) + 0j) ** float(p)
    return r
def raw(n, C, x):
    if isinstance(n, ast.BinOp): a, b = raw(n.left, C, x), raw(n.right, C, x); return {'Pow': lambda: a ** b, 'Mult': lambda: a * b, 'Div': lambda: a / b, 'Add': lambda: a + b, 'Sub': lambda: a - b}[type(n.op).__name__]()
    if isinstance(n, ast.UnaryOp): return -raw(n.operand, C, x)
    if isinstance(n, ast.Constant): return n.value + 0j
    if isinstance(n, ast.Subscript): return x[n.slice.value] + 0j
    if isinstance(n, ast.Name): return C[n.id]
    if isinstance(n, ast.Attribute): return math.pi
    return getattr(np, {'asin': 'arcsin'}.get(n.func.attr, n.func.attr))(raw(n.args[0], C, x) + 0j)
def load(seed=0):
    r = np.random.default_rng(seed); tree = ast.parse(open(PATH).read()); C = {n.targets[0].id: float(r.uniform(.5, 1.5)) for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id.isupper() and isinstance(n.value, ast.Constant)}; out = []
    for c in tree.body:
        if isinstance(c, ast.ClassDef):
            nm = next(n.value.value for n in c.body if isinstance(n, ast.Assign) and n.targets[0].id == '_eq_name'); e = [n.value for n in ast.walk(c) if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Attribute) and n.targets[0].attr == 'sympy_eq']; assert len(e) == 1, nm; out.append((nm, e[0], C))
    return out
def vars_(t): return {t[1]} if t[0] == 'v' else set().union(*[vars_(m) for m in t[1]], set()) if t[0] == 'S' else vars_(t[2]) if t[0] == 'F' else set().union(*[vars_(a) for a, _ in t[2]], set())
def sub(t, i, val):  # variable i := 1 or 0, simplified
    if t[0] == 'M':
        r = M(t[1], ())
        for a, p in t[2]:
            b = sub(a, i, val); 
            if not b[2] and b[1] == 0: 
                if p < 0: raise ZeroDivisionError
                return M(0., ())
            r = mul(r, pw(b, p))
        return r
    if t[0] == 'v': return M(float(val), ()) if t[1] == i else M(1., ((t, Q(1)),))
    if t[0] == 'S': return add([sub(m, i, val) for m in t[1]])
    return fun(t[1], sub(t[2], i, val))
def scalings(t):  # linear conditions on weights a (one per variable) for t to be homogeneous; returns weight vector of t as dict, collects equations
    eq = []
    def w(u):
        if u[0] == 'v': return {u[1]: Q(1)}
        if u[0] == 'F': eq.append(w(u[2])); return {}
        if u[0] == 'S': ws = [w(m) for m in u[1]]; [eq.append({k: ws[0].get(k, 0) - v.get(k, 0) for k in set(ws[0]) | set(v)}) for v in ws[1:]]; return ws[0]
        r = {}
        for a, p in u[2]:
            for k, v in w(a).items(): r[k] = r.get(k, 0) + p * v
        return r
    w(t); return eq
def rank_free(eq, V):  # variables that can be set to 1 (free columns of the linear system), several choices via column orders
    def solve(order):
        R = [[e.get(v, Q(0)) for v in order] for e in eq]; piv = []; r = 0
        for c in range(len(order)):
            k = next((i for i in range(r, len(R)) if R[i][c]), None)
            if k is None: continue
            R[r], R[k] = R[k], R[r]; f = R[r][c]; R[r] = [x / f for x in R[r]]
            for i in range(len(R)):
                if i != r and R[i][c]: g = R[i][c]; R[i] = [x - g * y for x, y in zip(R[i], R[r])]
            piv.append(c); r += 1
        return frozenset(order[c] for c in range(len(order)) if c not in piv)
    return {solve(o) for o in (itertools.permutations(V) if len(V) <= 5 else [tuple(np.random.default_rng(s).permutation(V).tolist()) for s in range(60)])}
def size(t): return 1 if t[0] == 'v' else sum(size(m) for m in t[1]) + 1 if t[0] == 'S' else 1 + size(t[2]) if t[0] == 'F' else sum(size(a) + (p != 1) for a, p in t[2])
def same(t, u, V, r, k=6):  # equal as functions at random points
    x = {v: r.uniform(.3, 2.2, k) for v in V}; a, b = ev(t, x), ev(u, x); return np.allclose(a, b, rtol=1e-8)
def shifted(t, i, j, s, V, r): x = {v: r.uniform(.3, 2.2, 6) for v in V}; d = r.uniform(.1, .7); y = dict(x); y[i] = x[i] + d; y[j] = x[j] + s * d; return np.allclose(ev(t, x), ev(t, y), rtol=1e-8)
def reduce(t, r):
    """What standard tests give without search: joint rescalings of variables (power laws, dimension-like groups) and x_i +- x_j. Returns the smallest remaining formula, outer power-law factor dropped."""
    while True:
        V = sorted(vars_(t)); hit = next(((i, j, s) for i, j in itertools.combinations(V, 2) for s in (1, -1) if shifted(t, i, j, s, V, r)), None)
        if hit:
            for a in hit[:2]:
                try: u = sub(t, a, 0); break
                except ZeroDivisionError: u = None
            if u is not None: t = u; continue
        best = t
        for fr in rank_free(scalings(t), V):
            u = t
            for v in fr: u = sub(u, v, 1)
            if (len(vars_(u)), size(u), repr(strip(u))) < (len(vars_(best)), size(best), repr(strip(best))): best = u
        if best == t: break
        t = best
    return M(1., t[2])
def rename(s):  # skeleton up to renaming of variables
    V = sorted(set(re.findall(r"\('v', (\d+)\)", repr(s)))); best = None
    for p in itertools.permutations(range(len(V))) if len(V) <= 6 else [range(len(V))]:
        m = dict(zip(V, p)); q = re.sub(r"\('v', (\d+)\)", lambda k: f"('v', {m[k.group(1)]})", repr(s)); q = repr(resort(eval(q, {}))); best = q if best is None or q < best else best
    return best
def resort(s): return s if s[0] == 'v' else ('M', tuple(sorted(((resort(a), p) for a, p in s[1]), key=repr))) if s[0] == 'M' else ('S', tuple(sorted((resort(m) for m in s[1]), key=repr))) if s[0] == 'S' else ('F', s[1], resort(s[2]))
def core(s, top=True):  # every product of plain variables becomes one hole
    if s[0] == 'M':
        rest = tuple(sorted(((core(a, False), p) for a, p in s[1] if a[0] != 'v'), key=repr)); hole = any(a[0] == 'v' for a, _ in s[1]); return ('M', rest + ((('hole',),) if hole and not top else ()))
    if s[0] == 'S': return ('S', tuple(sorted((core(m, False) for m in s[1]), key=repr)))
    return ('F', s[1], core(s[2], False))
def show(s):
    if s[0] == 'v': return 'xyzuvwabcd'[int(s[1])]
    if s[0] == 'hole': return '_'
    if s[0] == 'S': return '(' + ' + '.join(show(m) for m in s[1]) + ')'
    if s[0] == 'F': return s[1] + '(' + show(s[2]) + ')'
    return ' '.join(show(a[0]) + ('' if a[1] == '1' else '^' + a[1]) if len(a) == 2 and a[0] != 'hole' else '_' for a in s[1]) or '1'

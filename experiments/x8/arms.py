"""X8 arms (registered in X8_DESIGN.md, X8_ADDENDUM.md, X8_ADDENDUM2.md). Built after the gate, on training families
only. Everything here works on programs of the FROZEN DSL. Cost unit: candidate evaluations (one program run on one
instance), charged per arm even when the result is served from the shared memo (the memo only saves wall time)."""
import sys, math, heapq, itertools, collections, numpy as np
sys.path.insert(0, 'experiments/x8'); sys.path.insert(0, 'experiments/x8/heldout')
import dsl, engine, fast_enum, specialists
INF = float('inf')


class Task:
    """One family with fixed validation (search) and confirmation instances; memoises verdicts across arms."""
    def __init__(self, F, fid, rng, n_val=5, n_conf=30, conf_n=(5, 7), optimum=None):
        self.F, self.fid, self.memo = F, fid, {}
        self.val = []; self.vo = []; self.conf = []; self.co = []
        while len(self.val) < n_val: self._add(F.gen(7, rng), self.val, self.vo, optimum)
        while len(self.conf) < n_conf: self._add(F.gen(int(rng.integers(conf_n[0], conf_n[1] + 1)), rng), self.conf, self.co, optimum)
    def _add(self, I, L, O, optimum):
        if optimum is not None: L.append(I); O.append(optimum(I)); return
        r = self.F.milp(I, 60)
        if r['proven']: L.append(I); O.append(float(round(r['obj'])))
    def _try(self, run):
        """validation, then confirmation; stops at the first failure. Returns (status, evals)."""
        u = 0
        for k, (I, o) in enumerate(zip(self.val + self.conf, self.vo + self.co)):
            u += 1
            try: v = self.F.cost(I, run(I))
            except Exception: v = INF
            if v > o + 1e-6: return ('false_accept' if k >= len(self.val) else 'fail'), u
        return 'ok', u
    def check(self, prog):
        e = dsl.expand(prog); r = self.memo.get(e)
        if r is None: r = self.memo[e] = self._try(lambda I: dsl.run(e, I))
        return r


# ---------------------------------------------------------------------------------------------------- search arm
def search(task, bound, label, score=None, max_size=10, budget=200_000, level_cap=2_000_000):
    """Size-ordered search with library leaves `bound`. score(prog): within-level order, higher first (None = plain)."""
    st = dict(found=False, prog=None, evals=0, cands=0, false=0, scored=0, capped=False, size=0)
    def consume(it):
        for p in it:
            s, u = task.check(p); st['evals'] += u; st['cands'] += 1; st['false'] += s == 'false_accept'
            if s == 'ok': st.update(found=True, prog=dsl.expand(p), size=dsl.size(p)); return True
            if st['evals'] >= budget: st['size'] = dsl.size(p); return True
        return False
    gen = fast_enum.enumerate_programs(task.val[0], max_size, library=bound)
    if score is None: consume(gen); return st
    for s, lev in itertools.groupby(gen, key=dsl.size):
        best = []; n = 0; need = budget - st['evals']
        def scored():
            nonlocal n
            for p in lev:
                n += 1
                if n > level_cap: st['capped'] = True; return
                yield (-score(p), n, p)
        order = heapq.nsmallest(need, scored()) if need < 100_000 else sorted(scored())
        st['scored'] += min(n, level_cap)
        if consume(p for _, _, p in order): break
    return st


# ------------------------------------------------------------------------------------------------------- library
def diff(a, b):
    """Number of differing subtrees (0 = equal, 1 = one edit)."""
    if a == b: return 0
    if isinstance(a, tuple) and isinstance(b, tuple) and a[0] == b[0] and len(a) == len(b) and a[0] not in ('hole', 'attr'):
        return sum(diff(x, y) for x, y in zip(a[1:], b[1:]))
    return 1


class Library:
    """Verified programs -> fragments (schemas of all subterms, size >= 2) + relations.
    composes-with: (parent op, slot) -> child, child = primitive op / leaf kind / fragment id, counted in verified
    programs; derived-from: fragments one edit apart (half weight). kinds: 'rel','norel','cooc','rand'."""
    def __init__(self, kind, seed=0):
        self.kind, self.rng = kind, np.random.default_rng(seed); self.progs = []; self.frags = []; self.maint = 0; self._relations()
    def add(self, prog):
        self.progs.append(prog)
        for e in engine.schemas_of(prog):
            if e not in self.frags: self.frags.append(e)
        self._relations()
    def snapshot(self):
        L = Library(self.kind); L.progs, L.frags = list(self.progs), list(self.frags); L.rng = np.random.default_rng(12345); L._relations(); return L
    def _label(self, node):
        if dsl._is_lit(node): return 'const'
        return node[0]
    def _relations(self):
        ids = {e[0]: i for i, e in enumerate(self.frags)}; E = []
        def walk(node, ctx):
            E.append((ctx, self._label(node)))
            if isinstance(node, tuple) and node[0] != 'attr':
                i = ids.get(engine.abstract(node)[0])
                if i is not None: E.append((ctx, ('L', i)))
                for k, c in enumerate(node[1:]): walk(c, (node[0], k))
        for p in self.progs: walk(p, 'ROOT')
        der = [(i, j) for i in range(len(self.frags)) for j in range(len(self.frags)) if i != j and diff(self.frags[i][0], self.frags[j][0]) == 1]
        self.maint += len(E) + len(self.frags) ** 2
        if self.kind == 'rand':
            ch = [c for _, c in E]; E = [(E[i][0], ch[j]) for i, j in enumerate(self.rng.permutation(len(E)))]
            if der: r = [j for _, j in der]; der = [(der[a][0], r[b]) for a, b in enumerate(self.rng.permutation(len(der)))]
        self.bi = collections.Counter(E); self.uni = collections.Counter(c for _, c in E)
        for i, j in der:
            for (ctx, c), k in list(collections.Counter(E).items()):
                if c == ('L', j): self.bi[ctx, ('L', i)] += 0.5 * k
        self.ctx = collections.Counter()
        for (ctx, _), k in self.bi.items(): self.ctx[ctx] += k
        self.K = len(dsl.PRIMITIVES) + 2 + len(self.frags)
    def bound(self, inst):
        self.ident = {}
        for i, e in enumerate(self.frags):
            for q in engine.instantiate(e, inst): self.ident.setdefault(q, i)
        return tuple(self.ident)
    def scorer(self):
        if self.kind == 'norel': return None
        A = 0.5; K = self.K; bi, uni, ctxc = self.bi, self.uni, self.ctx; U = sum(uni.values()); memo = {}
        def lab(n):
            if not isinstance(n, tuple): return 'const'
            return ('L', self.ident[n[1]]) if n[0] == 'lib' else n[0]
        if self.kind == 'cooc':
            def s(n, ctx=None):
                r = memo.get(n)
                if r is None:
                    r = math.log((uni[lab(n)] + A) / (U + A * K))
                    if isinstance(n, tuple) and n[0] not in ('attr', 'lib'): r += sum(s(c) for c in n[1:])
                    if len(memo) < 2_000_000: memo[n] = r
                return r
            return s
        def w(ctx, l):
            r = memo.get((0, ctx, l))
            if r is None: r = memo[0, ctx, l] = math.log((bi[ctx, l] + A) / (ctxc[ctx] + A * K))
            return r
        def inner(n):
            r = memo.get(n)
            if r is None:
                r = 0.0
                if isinstance(n, tuple) and n[0] not in ('attr', 'lib'): r = sum(w((n[0], k), lab(c)) + inner(c) for k, c in enumerate(n[1:]))
                if len(memo) < 2_000_000: memo[n] = r
            return r
        return lambda n: w('ROOT', lab(n)) + inner(n)


def random_schema(schema, rng):
    """A random schema with the same size, type and number of holes (or fewer) as `schema`, drawn uniformly over
    program trees by a count table on a pseudo-instance whose attributes are the holes (all Vec, or Mat if it must be)."""
    sc, k = schema
    for mat in (False, True):
        inst = dict(attrs={str(i): np.zeros((2, 2) if mat else 2) for i in range(max(k, 1))}, n=2, m=1)
        try: t = dsl.typeof(engine.fill(sc, [str(i) for i in range(max(k, 1))]), inst); break
        except TypeError: continue
    lv = dsl._leaves(inst, ()); memo = {}
    def cnt(t, s):
        if s == 1: return len(lv[t])
        if (t, s) not in memo:
            memo[t, s] = sum(math.prod(cnt(u, z) for u, z in zip(a, sp)) for op, sl in dsl.SIGS.items() for a, o in sl if o == t for sp in dsl._compositions(s - 1, len(a)))
        return memo[t, s]
    def draw(t, s):
        if s == 1: return lv[t][int(rng.integers(len(lv[t])))]
        opts = [(op, a, sp, math.prod(cnt(u, z) for u, z in zip(a, sp))) for op, sl in dsl.SIGS.items() for a, o in sl if o == t for sp in dsl._compositions(s - 1, len(a))]
        w = np.array([float(o[3]) for o in opts]); op, a, sp, _ = opts[int(rng.choice(len(opts), p=w / w.sum()))]
        return (op,) + tuple(draw(u, z) for u, z in zip(a, sp))
    return engine.abstract(draw(t, _ssize(sc)))
def _ssize(x): return 1 if not isinstance(x, tuple) or x[0] == 'hole' else 1 + sum(_ssize(a) for a in x[1:])


# ------------------------------------------------------------------------------------- whole-rule reuse (no search)
def _small(inst, t):
    key = (id(inst), t)
    return [p for p in fast_enum.enumerate_programs(inst, 3, out_type=t)]
def mutants(prog, inst, cache):
    """All single-edit variants: one op swapped for another with the same argument types, or one subterm replaced by a
    program of the same type with size <= 3."""
    out = []
    def go(node, rebuild):
        t = dsl.typeof(node, inst)
        if t not in cache: cache[t] = _small(inst, t)
        for r in cache[t]:
            if r != node: out.append(rebuild(r))
        if isinstance(node, tuple) and node[0] != 'attr':
            for op in dsl.SIGS:
                if op != node[0]:
                    c = (op,) + node[1:]
                    try:
                        if dsl.typeof(c, inst) == t: out.append(rebuild(c))
                    except TypeError: pass
            for k in range(1, len(node)): go(node[k], lambda r, k=k: rebuild(node[:k] + (r,) + node[k + 1:]))
    go(prog, lambda r: r); return out


def reuse(task, progs, edits):
    """Try whole stored programs (all renamings), then optionally single edits. Returns dict(found, evals, prog)."""
    I = task.val[0]; ev = fa = 0; seen = set(); want = dsl.SOL_TYPE[task.F.sol_type]; inst = []
    for p in progs:
        for q in engine.instantiate(engine.abstract(p), I):
            if dsl.typeof(q, I) == want: inst.append(q)
    cache = {}
    for stage in ((inst,) if not edits else (inst, (m for q in inst for m in mutants(q, I, cache)))):
        for q in stage:
            if q in seen: continue
            seen.add(q)
            try:
                if dsl.typeof(q, I) != want: continue
            except TypeError: continue
            s, u = task.check(q); ev += u; fa += s == 'false_accept'
            if s == 'ok': return dict(found=True, evals=ev, prog=q, false=fa)
    return dict(found=False, evals=ev, prog=None, false=fa)


def signature(I): return (I['sol_type'], tuple(sorted(np.ndim(v) for v in I['attrs'].values())))
def features(insts):
    """Cheap, name-free instance features for nearest-source selection (signature match dominates)."""
    f = []
    for I in insts:
        n = I['n']; a = sorted((float(np.mean(v)) / n, float(np.std(v)) / (abs(float(np.mean(v))) + 1e-9)) for v in I['attrs'].values())
        f.append([len(a), math.log1p(abs(a[0][0])), a[0][1], math.log1p(abs(a[-1][0])), a[-1][1], math.log1p(I['m'])])
    return np.mean(f, axis=0)
def rank_sources(task, sources):
    """sources: dict fid -> (signature, features). Most similar first."""
    s, f = signature(task.val[0]), features(task.val)
    return sorted(sources, key=lambda k: (sources[k][0][0] != s[0], sources[k][0] != s, float(np.abs(sources[k][1] - f).sum()), k))


def specialist(task, cands, runner):
    ev = fa = 0
    for c in cands:
        s, u = task._try(lambda I: runner(c, I, task.F.cost)); ev += u; fa += s == 'false_accept'
        if s == 'ok': return dict(found=True, evals=ev, prog=str(c), false=fa)
    return dict(found=False, evals=ev, prog=None, false=fa)

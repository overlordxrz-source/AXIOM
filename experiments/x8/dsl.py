"""A small, generic, typed program language (DSL) for combinatorial optimisation instances.

Programs are nested tuples (op, *args). Leaves:
  ('attr', name)   an instance attribute: a Vec (length n) or a Mat (n x n), typed by its shape;
  0, 1, 2.5, ...   numeric literals (type Scal); the enumerator uses only CONSTS = (0, 1);
  ('lib', frag)    a library fragment (any closed, well-typed subterm) used as a single leaf of its own type.

Types: Scal, Vec, Mat, Perm, Subset, Machines.

Primitives (14):
  element-wise, numpy broadcasting over Scal < Vec < Mat (a Vec inside a Mat expression is broadcast as a ROW,
  i.e. M[i, j] op v[j]); comparisons return 1.0 / 0.0:
    add sub mul div lt le                                   (A, B) -> join(A, B)
  shape / aggregation:
    col        Vec -> Mat          col(v)[i, j] = v[i]   (broadcast v down the columns)
    transpose  Mat -> Mat
    rowsum     Mat -> Vec          rowsum(M)[i] = sum_j M[i, j]
    row        Mat, Scal -> Vec    row(M, k) = M[k, :]   (k must be an integer in [0, n))
    argmax     Vec -> Scal         first index of the maximum
  constructors (the only producers of solution types):
    argsort    Vec -> Perm         stable ascending sort of item indices by key
    gpack      Perm, Mat, Vec|Scal -> Subset
               greedy packing scan: S = {}; for j in order: accept j iff for every row k,
               sum_{i in S + {j}} M[k, i] <= cap[k]   (cap broadcast if Scal).
    listsched  Perm, Vec -> Machines
               list scheduling: for j in order, append j to the machine (of inst['m']) whose current total of
               the given vector is smallest (ties -> lowest machine index).

Programs never read inst['_c'] (hidden scoring data): evaluation touches only inst['attrs'], inst['n'], inst['m'].
Run with /opt/homebrew/bin/python3.
"""
import itertools, math
import numpy as np

TYPES = ('Scal', 'Vec', 'Mat', 'Perm', 'Subset', 'Machines')
NUM = ('Scal', 'Vec', 'Mat')
SOL_TYPE = dict(perm='Perm', subset='Subset', machines='Machines')
CONSTS = (0, 1)
_RANK = dict(Scal=0, Vec=1, Mat=2)
ELEMENTWISE = ('add', 'sub', 'mul', 'div', 'lt', 'le')
COMMUTATIVE = ('add', 'mul')
SELF_TRIVIAL = ('sub', 'div', 'lt', 'le')  # op(x, x) is a constant


def _join(a, b):
    return a if _RANK[a] >= _RANK[b] else b


# Type signatures: op -> list of (argument types, output type)
SIGS = {op: [((a, b), _join(a, b)) for a in NUM for b in NUM] for op in ELEMENTWISE}
SIGS.update({
    'col': [(('Vec',), 'Mat')],
    'transpose': [(('Mat',), 'Mat')],
    'rowsum': [(('Mat',), 'Vec')],
    'row': [(('Mat', 'Scal'), 'Vec')],
    'argmax': [(('Vec',), 'Scal')],
    'argsort': [(('Vec',), 'Perm')],
    'gpack': [(('Perm', 'Mat', 'Vec'), 'Subset'), (('Perm', 'Mat', 'Scal'), 'Subset')],
    'listsched': [(('Perm', 'Vec'), 'Machines')],
})
PRIMITIVES = tuple(SIGS)
# Primitives used by no reference program (kept for genericity; see DESIGN_NOTES.md). Dropping mul as well still
# expresses all 7 rules: ALTERNATIVES['T5_coverage_by_difference'] needs no mul (MINIMAL_SET below).
UNUSED_BY_REFERENCE = ('add', 'transpose')  # mul is used by REFERENCE['T5'] (AND)
MINIMAL_SET = tuple(op for op in SIGS if op not in ('add', 'mul', 'transpose'))  # 11 primitives, still expresses T1-T7


# ----------------------------------------------------------------------------------------------- basic utilities
def _is_lit(p):
    return isinstance(p, (int, float, np.integer, np.floating)) and not isinstance(p, bool)


def _attr_type(arr):
    nd = np.ndim(arr)
    if nd == 1: return 'Vec'
    if nd == 2: return 'Mat'
    raise TypeError(f'attribute of unsupported ndim {nd}')


def size(prog):
    """Number of nodes. Literals, ('attr', name) and ('lib', frag) leaves count 1."""
    if _is_lit(prog) or prog[0] in ('attr', 'lib'): return 1
    return 1 + sum(size(a) for a in prog[1:])


def expand(prog):
    """Inline every ('lib', frag) leaf, giving a program with no library leaves."""
    if _is_lit(prog) or prog[0] == 'attr': return prog
    if prog[0] == 'lib': return expand(prog[1])
    return (prog[0],) + tuple(expand(a) for a in prog[1:])


def _typeof(prog, atype):
    """atype: function name -> 'Vec' | 'Mat'. Raises TypeError if ill-typed."""
    if _is_lit(prog): return 'Scal'
    if not isinstance(prog, tuple) or not prog: raise TypeError(f'bad node {prog!r}')
    op = prog[0]
    if op == 'attr': return atype(prog[1])
    if op == 'lib': return _typeof(prog[1], atype)
    if op not in SIGS: raise TypeError(f'unknown op {op!r}')
    ats = tuple(_typeof(a, atype) for a in prog[1:])
    for sig, out in SIGS[op]:
        if sig == ats: return out
    raise TypeError(f'{op} does not accept {ats}')


def typeof(prog, inst):
    attrs = inst['attrs']
    def atype(name):
        if name not in attrs: raise TypeError(f'no attribute {name!r}')
        return _attr_type(attrs[name])
    return _typeof(prog, atype)


def _attr_names(prog, out=None):
    out = set() if out is None else out
    if _is_lit(prog): return out
    if prog[0] == 'attr': out.add(prog[1]); return out
    for a in prog[1:]: _attr_names(a, out)
    return out


def subterms(prog, inst=None):
    """List of (subterm, type) pairs, pre-order, including prog itself. A ('lib', frag) leaf is one subterm (use
    subterms(expand(prog)) to see inside it). Attribute types come from inst if given; otherwise they are inferred
    from the program (every Vec/Mat assignment of its attribute names that type-checks is tried); a subterm whose type
    differs between consistent assignments gets the type string 'Vec|Mat' etc."""
    if inst is not None:
        envs = [lambda name: typeof(('attr', name), inst)]
    else:
        names = sorted(_attr_names(expand(prog)))
        envs = []
        for combo in itertools.product(('Vec', 'Mat'), repeat=len(names)):
            env = dict(zip(names, combo))
            try:
                _typeof(prog, env.__getitem__); envs.append(env.__getitem__)
            except TypeError:
                pass
        if not envs: raise TypeError('program is ill-typed under every attribute typing')
    out = []
    def walk(p):
        ts = sorted({_typeof(p, e) for e in envs})
        out.append((p, ts[0] if len(ts) == 1 else '|'.join(ts)))
        if not (_is_lit(p) or p[0] in ('attr', 'lib')):
            for a in p[1:]: walk(a)
    walk(prog)
    return out


# ----------------------------------------------------------------------------------------------------- evaluation
def _elementwise(op, x, y):
    with np.errstate(all='ignore'):
        if op == 'add': r = np.add(x, y)
        elif op == 'sub': r = np.subtract(x, y)
        elif op == 'mul': r = np.multiply(x, y)
        elif op == 'div':  # protected division: x/0 -> +-1e18 (0/0 -> 0)
            r = np.divide(x, y)
            r = np.nan_to_num(r, nan=0.0, posinf=1e18, neginf=-1e18)
        elif op == 'lt': r = np.less(x, y).astype(float)
        elif op == 'le': r = np.less_equal(x, y).astype(float)
        else: raise ValueError(op)
    return float(r) if np.ndim(r) == 0 else r


def _gpack(order, M, cap, n):
    cap = np.broadcast_to(np.asarray(cap, float), (M.shape[0],))
    load = np.zeros(M.shape[0]); sel = [0] * n
    for j in order:
        new = load + M[:, j]
        if np.all(new <= cap + 1e-9):
            load = new; sel[j] = 1
    return sel


def _listsched(order, v, m):
    loads = [0.0] * m; seqs = [[] for _ in range(m)]
    for j in order:
        i = min(range(m), key=lambda q: (loads[q], q))
        seqs[i].append(int(j)); loads[i] += float(v[j])
    return seqs


def evaluate(prog, inst, memo=None):
    """Value of any well-typed program: float (Scal), 1-D array (Vec), 2-D array (Mat), list (Perm/Subset),
    list of lists (Machines). memo: optional dict shared across calls on the SAME instance."""
    if _is_lit(prog): return float(prog)
    if memo is not None and prog in memo: return memo[prog]
    op = prog[0]; n = inst['n']
    if op == 'attr': v = np.asarray(inst['attrs'][prog[1]], float)
    elif op == 'lib': v = evaluate(prog[1], inst, memo)
    else:
        a = [evaluate(x, inst, memo) for x in prog[1:]]
        if op in ELEMENTWISE: v = _elementwise(op, a[0], a[1])
        elif op == 'col': v = np.repeat(np.asarray(a[0])[:, None], len(a[0]), axis=1)
        elif op == 'transpose': v = np.asarray(a[0]).T.copy()
        elif op == 'rowsum': v = np.asarray(a[0]).sum(axis=1)
        elif op == 'row':
            k = a[1]
            if not (float(k).is_integer() and 0 <= k < a[0].shape[0]): raise IndexError(f'row index {k}')
            v = np.asarray(a[0])[int(k)].copy()
        elif op == 'argmax': v = float(np.argmax(a[0]))
        elif op == 'argsort': v = [int(i) for i in np.argsort(np.asarray(a[0]), kind='stable')]
        elif op == 'gpack': v = _gpack(a[0], np.asarray(a[1], float), a[2], n)
        elif op == 'listsched': v = _listsched(a[0], np.asarray(a[1], float), inst['m'])
        else: raise TypeError(f'unknown op {op!r}')
    if memo is not None: memo[prog] = v
    return v


def run(prog, inst, memo=None):
    """Solution of type inst['sol_type'], or raises (TypeError if the program has another type)."""
    want = SOL_TYPE[inst['sol_type']]
    t = typeof(prog, inst)
    if t != want: raise TypeError(f'program type {t} but instance wants {want}')
    return evaluate(prog, inst, memo)


# ---------------------------------------------------------------------------------------------------- enumeration
def _compositions(total, k):
    """All k-tuples of positive integers summing to total."""
    if k == 1:
        if total >= 1: yield (total,)
        return
    for first in range(1, total - k + 2):
        for rest in _compositions(total - first, k - 1): yield (first,) + rest


def _pruned(op, args):
    """Syntactic, semantics-preserving pruning (only removes programs that are constants or duplicates of another
    program of the same size)."""
    if op in ELEMENTWISE:
        if _is_lit(args[0]) and _is_lit(args[1]): return True           # constant folding
        if op in COMMUTATIVE and repr(args[0]) > repr(args[1]): return True  # one argument order only
        if op in SELF_TRIVIAL and args[0] == args[1]: return True       # x-x, x/x, x<x, x<=x are constants
    elif op == 'transpose' and not _is_lit(args[0]) and args[0][0] == 'transpose':
        return True                                                     # transpose(transpose(x)) = x
    return False


def _leaves(inst, library):
    out = {t: [] for t in TYPES}
    for name in inst['attrs']: out[typeof(('attr', name), inst)].append(('attr', name))
    for c in CONSTS: out['Scal'].append(c)
    seen = set()
    for frag in library:
        if frag in seen: continue
        seen.add(frag)
        try: t = typeof(frag, inst)
        except TypeError: continue          # fragment names an attribute this instance lacks, or is ill-typed
        out[t].append(('lib', frag))
    return out


def _grow(inst, max_size, library, prune, ops):
    """Yields (size, bank_at_size) for size = 1..max_size, where bank_at_size maps type -> list of programs."""
    sigs = {op: s for op, s in SIGS.items() if ops is None or op in ops}
    bank = {}
    for s in range(1, max_size + 1):
        if s == 1:
            cur = _leaves(inst, library)
        else:
            cur = {t: [] for t in TYPES}
            for op, slist in sigs.items():
                for argt, out in slist:
                    for split in _compositions(s - 1, len(argt)):
                        pools = [bank[z][t] for z, t in zip(split, argt)]
                        if any(not p for p in pools): continue
                        for args in itertools.product(*pools):
                            if prune and _pruned(op, args): continue
                            cur[out].append((op,) + args)
        bank[s] = cur
        yield s, cur


def enumerate_programs(inst, max_size, library=(), prune=True, ops=None, out_type=None):
    """Yields well-typed programs whose type is out_type (default: the instance's solution type), in nondecreasing
    size. library: iterable of closed subterms, each usable as a size-1 leaf ('lib', frag) of its own type.
    ops: optional subset of PRIMITIVES to allow. prune: drop constant-folded / commuted / x-op-x / double-transpose
    duplicates (semantics-preserving)."""
    want = out_type or SOL_TYPE[inst['sol_type']]
    for s, cur in _grow(inst, max_size, tuple(library), prune, ops):
        for p in cur[want]: yield p


def count_programs(inst, max_size, library=(), prune=True, ops=None):
    """{size: {type: count}} for all types, sizes 1..max_size."""
    return {s: {t: len(v) for t, v in cur.items()} for s, cur in _grow(inst, max_size, tuple(library), prune, ops)}


# -------------------------------------------------------------------------------------------- reference programs
# Attribute names are random 4-letter strings chosen per family by the generator. CAUTION: train_families._names
# collects the names in a set and returns list(set); the SET of names is stable, but list(set) order depends on
# Python's string-hash seed, so WHICH name carries WHICH role (e.g. p vs w in T2) differs between processes unless
# PYTHONHASHSEED is fixed (observed: PYTHONHASHSEED=0 and =1 give opposite T2/T7 role assignments). Hardcoded names
# are therefore wrong in about half of all processes. The role -> name map is rebuilt here, in-process, by calling
# the generator's own naming routine with the family seed (no instance data, no inst['_c']); check_reference() then
# confirms it by scoring. Roles are the generator's canonical key names, in its key order.
_ROLE_KEYS = dict(T1=('p',), T2=('p', 'w'), T3=('p', 'd'), T4=('D',), T5=('a', 'b'), T6=('p',), T7=('d', 'w'))
# (No fallback table: a hardcoded role -> name table is wrong in about half of all processes, and wrong in every
# process once _names is fixed to return a sorted list. If train_families cannot be imported, importing dsl fails.)


def role_names():
    """{fid: {role: attribute name}} valid in the current process. Raises ImportError if the generator's naming
    routine is unavailable or no longer matches the instances it generates."""
    import zlib
    try:
        import train_families as _tf
        names = {fid: dict(zip(keys, _tf._names(np.random.default_rng(zlib.crc32(fid.encode())), len(keys))))
                 for fid, keys in _ROLE_KEYS.items()}
        for fid, d in names.items():   # sanity: the reproduced names are exactly the names the generator emits
            got = set(_tf.FAMILIES[fid].gen(3, np.random.default_rng(0))['attrs'])
            if got != set(d.values()): raise RuntimeError(f'{fid}: reproduced names {sorted(d.values())} != {sorted(got)}')
    except Exception as e:
        raise ImportError('dsl.REFERENCE needs train_families._names to map roles to attribute names in this process '
                          '(the generator\'s name->role map depends on PYTHONHASHSEED): ' + repr(e)) from e
    return names, 'train_families._names (in-process)'


def A(name): return ('attr', name)


ROLE_NAMES, ROLE_NAMES_SOURCE = role_names()
_R = {fid: {k: A(v) for k, v in d.items()} for fid, d in ROLE_NAMES.items()}
_T5_a, _T5_b = _R['T5']['a'], _R['T5']['b']   # T5: interval start a, end b
_T7_d, _T7_w = _R['T7']['d'], _R['T7']['w']   # T7: deadline d, weight w

REFERENCE = {
    # SPT: sort by the only vector
    'T1': ('argsort', _R['T1']['p']),
    # WSPT (Smith's rule): sort by p / w
    'T2': ('argsort', ('div', _R['T2']['p'], _R['T2']['w'])),
    # EDD: sort by due date
    'T3': ('argsort', _R['T3']['d']),
    # line TSP: the row with the largest sum belongs to an end point of the line; sort by distance from it
    'T4': ('argsort', ('row', _R['T4']['D'], ('argmax', ('rowsum', _R['T4']['D'])))),
    # earliest finish first, packing rows = start points a_k: M[k, i] = [a_i <= a_k] * [a_k < b_i] (interval i
    # covers point a_k); every point may be covered at most once
    'T5': ('gpack', ('argsort', _T5_b), ('mul', ('le', _T5_a, ('col', _T5_a)), ('lt', ('col', _T5_a), _T5_b)), 1),
    # SPT list scheduling on m machines
    'T6': ('listsched', ('argsort', _R['T6']['p']), _R['T6']['p']),
    # heaviest first; packing rows k: #{i in S : d_i <= d_k} <= d_k  (M[k, i] = [d_i <= d_k], cap = d)
    'T7': ('gpack', ('argsort', ('sub', 0, _T7_w)), ('le', _T7_d, ('col', _T7_d)), _T7_d),
}

REFERENCE_OPTIMAL_BELIEF = {
    'T1': 'optimal (SPT, exchange argument)', 'T2': 'optimal (Smith 1956, WSPT)', 'T3': 'optimal (Jackson 1955, EDD)',
    'T4': 'optimal (points on a line: sorted tour costs 2(max-min), a lower bound for any tour)',
    'T5': 'optimal (earliest-finish greedy for maximum disjoint intervals)',
    'T6': 'optimal (SPT list scheduling for P||sum C, Conway-Maxwell-Miller)',
    'T7': 'optimal (greedy by weight on the scheduling matroid; the packing test is exact)',
}

# Alternatives kept for the record (not used as references)
ALTERNATIVES = {
    'T4_rowzero': ('argsort', ('row', _R['T4']['D'], ('argmax', ('row', _R['T4']['D'], 0)))),    # size 7
    'T5_coverage_by_difference': ('gpack', ('argsort', _T5_b),
                                  ('sub', ('le', _T5_a, ('col', _T5_a)), ('le', _T5_b, ('col', _T5_a))), 1),  # 13
}

# Wrong-on-purpose programs (negative controls for the MILP check)
NEGATIVE = {
    'T1': ('argsort', ('sub', 0, _R['T1']['p'])),                               # LPT
    'T2': ('argsort', ('div', _R['T2']['w'], _R['T2']['p'])),                   # w / p
    'T3': ('argsort', _R['T3']['p']),                                           # SPT instead of EDD
    'T4': ('argsort', ('row', _R['T4']['D'], 0)),                               # distance from item 0 (zigzags)
    'T5': ('gpack', ('argsort', _T5_a), REFERENCE['T5'][2], 1),                 # earliest start first
    'T6': ('listsched', ('argsort', ('sub', 0, _R['T6']['p'])), _R['T6']['p']), # LPT list scheduling
    'T7': ('gpack', ('argsort', _T7_w), REFERENCE['T7'][2], _T7_d),             # lightest first
}


# ------------------------------------------------------------------------------------------------------ reports
def branching_report(max_size=6, n=8, seed=12345, prune=True, ops=None, verbose=True):
    """Number of programs of each size 1..max_size, for one instance (fixed seed) of each training family.
    Returns {fid: {size: (count of programs of the family's solution type, count of programs of all types)}}."""
    from train_families import FAMILIES
    rep = {}
    for fid, F in FAMILIES.items():
        inst = F.gen(n, np.random.default_rng(seed))
        want = SOL_TYPE[inst['sol_type']]
        cnt = count_programs(inst, max_size, prune=prune, ops=ops)
        rep[fid] = {s: (cnt[s][want], sum(cnt[s].values())) for s in cnt}
        if verbose:
            print(fid, want, ' '.join(f's{s}={rep[fid][s][0]}/{rep[fid][s][1]}' for s in rep[fid]), flush=True)
    return rep


TOL = 1e-4  # every training family has integer-valued costs; HiGHS objectives carry ~1e-6 tolerance noise


def _brute(fid, F, inst):
    """Exhaustive optimum via F.cost (design-time positive control for the MILP scorer; small n only)."""
    n = inst['n']
    if inst['sol_type'] == 'perm':
        return min(F.cost(inst, list(q)) for q in itertools.permutations(range(n)))
    if inst['sol_type'] == 'subset':
        return min(F.cost(inst, list(q)) for q in itertools.product((0, 1), repeat=n))
    best = math.inf; m = inst['m']
    for asg in itertools.product(range(m), repeat=n):
        seqs = [[j for j in range(n) if asg[j] == i] for i in range(m)]
        for order in itertools.product(*[list(itertools.permutations(q)) for q in seqs]) if n <= 6 else ():
            best = min(best, F.cost(inst, [list(o) for o in order]))
    return best


def check_reference(ns=(6, 7, 8), seeds=range(5), tl=60.0, brute_n=6, verbose=True):
    """Cost of every REFERENCE (and NEGATIVE control) program vs F.milp. A match needs a proven MILP optimum and
    |cost - obj| <= TOL. At n == brute_n the MILP optimum is also checked against exhaustive search.
    Returns a list of row dicts."""
    from train_families import FAMILIES
    rows = []
    for fid, F in FAMILIES.items():
        for n in ns:
            for sd in seeds:
                inst = F.gen(n, np.random.default_rng(1000 * n + sd))
                r = F.milp(inst, tl)
                ref = F.cost(inst, run(REFERENCE[fid], inst))
                neg = F.cost(inst, run(NEGATIVE[fid], inst))
                bf = _brute(fid, F, inst) if n == brute_n else None
                row = dict(fid=fid, n=n, seed=sd, milp=r['obj'], proven=r['proven'], nodes=r['nodes'],
                           ref=ref, neg=neg, brute=bf, ref_ok=bool(r['proven'] and abs(ref - r['obj']) <= TOL),
                           neg_ok=bool(r['proven'] and abs(neg - r['obj']) <= TOL),
                           brute_ok=None if bf is None else bool(abs(bf - r['obj']) <= TOL))
                rows.append(row)
                if verbose:
                    print(f"{fid} n={n} seed={sd} milp={r['obj']} proven={r['proven']} nodes={r['nodes']} "
                          f"brute={bf} ref={ref} match={row['ref_ok']} | negative={neg} match={row['neg_ok']}",
                          flush=True)
    return rows


if __name__ == '__main__':
    import sys
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('sizes', 'all'):
        print('role names from', ROLE_NAMES_SOURCE, ROLE_NAMES)
        for fid, p in REFERENCE.items():
            print(fid, 'size', size(p), 'type', p[0], '|', REFERENCE_OPTIMAL_BELIEF[fid])
    if what in ('check', 'all'):
        rows = check_reference()
        for fid in REFERENCE:
            rr = [r for r in rows if r['fid'] == fid]
            gap = max(r['ref'] - r['milp'] for r in rr)
            bb = [r['brute_ok'] for r in rr if r['brute_ok'] is not None]
            print(f"SUMMARY {fid}: reference matched {sum(r['ref_ok'] for r in rr)}/{len(rr)} (max ref-milp gap "
                  f"{gap:.2g}); negative control matched {sum(r['neg_ok'] for r in rr)}/{len(rr)}; "
                  f"all proven={all(r['proven'] for r in rr)}; milp==brute force {sum(bb)}/{len(bb)}")
    if what in ('branching', 'all'):
        print('branching (pruned): fid type s=<#programs of solution type>/<#programs of all types>')
        branching_report()

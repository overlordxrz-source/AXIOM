"""Clean number tables from the local library (read only). usage: extract.py dev|test|wide part parts out.pkl [seen.pkl,...]
dev = spans with id % 16 in (0, 1), the slice already looked at; test = all others, minus papers seen in dev. Nothing is scored here.
wide (added 30 December after counting, before any verdict) = passages with id % 16 > 1 of papers that gave no table to the files named last.
second (added after the verdicts on A and B) = one other table, never scored, from papers that gave no table to the seen slice; files named last: dev0,dev1 first, then all others."""
import sqlite3, zlib, re, sys, collections, time, pickle, hashlib
import numpy as np
which, part, parts, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
NUM = re.compile(r'^[\s$*\\{}]*([-+−–]?\d[\d,]*\.?\d*(?:[eE][-+]?\d+)?)\s*(?:%|\\%)?[\s$*\\{}]*$')
def val(c):
    m = NUM.match(c); return float(m.group(1).replace(',', '').replace('−', '-').replace('–', '-')) if m else None
def group(field, kind):
    f = (field or '?').split()[0]
    if kind == 'textbook': return 'textbook'
    if f in ('cs.CL', 'cs.CV', 'cs.LG', 'cs.AI', 'cs.NE', 'cs.IR', 'stat.ML', 'eess.AS', 'eess.IV', 'cs.SD', 'cs.MM'): return 'learning'
    if f.startswith('cs.'): return 'computing'
    if f.startswith('astro'): return 'astronomy'
    if f.startswith(('hep', 'nucl')): return 'particles'
    if f.startswith('cond-mat'): return 'matter'
    if f.startswith('math') or f.startswith('nlin'): return 'mathematics'
    if f.startswith('stat'): return 'statistics'
    if f.startswith(('q-fin', 'econ')): return 'economy'
    if f.startswith('q-bio'): return 'biology'
    if f.startswith('eess'): return 'engineering'
    if f.startswith(('physics', 'quant-ph', 'gr-qc')): return 'physics'
    return 'other'
def tables(x):
    run = []; start = pos = 0
    for line in x.splitlines(keepends=True) + ['\n']:
        if line.count('|') >= 4:
            if not run: start = pos
            run.append([c.strip() for c in line.strip().strip('|').split('|')])
        else:
            if len(run) >= 8: yield start, run
            run = []
        pos += len(line)
d = sqlite3.connect('file:/Users/overlord/Projects/AXIOM-Library/data/pass.db?mode=ro', uri=True); t0 = time.time()
dev_docs = {r[0] for r in d.execute('select distinct doc from spans where id%16 in (0,1)')} if which == 'test' else {r['doc'] for f in sys.argv[5].split(',') for r in pickle.load(open(f, 'rb'))} if which == 'wide' else {r['doc'] for f in sys.argv[5].split(',')[:2] for r in pickle.load(open(f, 'rb'))} if which == 'second' else set()
used = {r['h'] for f in sys.argv[5].split(',') for r in pickle.load(open(f, 'rb'))} if which == 'second' else set()
cond = 's.id%16 in (0,1)' if which == 'dev' else 's.id%16>1'
res = {}; seen = set(); cnt = collections.Counter()
for sid, doc, blob, field, kind in d.execute(f"select s.id,s.doc,s.text,d.field,d.kind from spans s join docs d on s.doc=d.id where {cond} and (s.doc%?)=?", (parts, part)):
    if doc in dev_docs: continue
    x = zlib.decompress(blob).decode(errors='replace')
    if x.count('|') < 40: continue
    for start, run in tables(x):
        w = collections.Counter(map(len, run)).most_common(1)[0][0]
        body = [r for r in run if len(r) == w and not all(set(c) <= set('-: ') for c in r)]
        if w < 5 or len(body) < 7: continue
        head, body = body[0], body[1:61]; V = [[val(c) for c in r] for r in body]
        ok = [j for j in range(w) if all(v[j] is not None for v in V)]
        ok = [j for j in ok if len({v[j] for v in V}) >= 3][:15]
        if len(ok) < 4: continue
        X = np.array([[v[j] for j in ok] for v in V]); h = hashlib.md5(np.sort(X.ravel()).tobytes()).hexdigest(); cnt['tables'] += 1
        if h in used: cnt['scored before'] += 1; continue
        if h in seen: cnt['same numbers again'] += 1; continue
        seen.add(h); raw = [[r[j] for j in ok] for r in body]
        words = ' '.join([x[max(0, start - 300):start]] + head + [r[0] for r in body if val(r[0]) is None])
        key = (hashlib.md5(f'{doc}|{sid}|{start}'.encode()).hexdigest(), )
        rec = dict(sid=sid, doc=doc, group=group(field, kind), field=field, X=X, raw=raw, head=[head[j] for j in ok], words=words, h=h)
        if doc not in res or key < res[doc][0]: res[doc] = (key, rec)   # one table for each paper, chosen by hash
pickle.dump([r for _, r in res.values()], open(out, 'wb'))
print(which, part, dict(cnt), 'papers', len(res), collections.Counter(r['group'] for _, r in res.values()), round(time.time() - t0, 1), 's')

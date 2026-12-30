"""FILEWAYS, step 1. Installed system files of this PC, cut into chunks; each chunk packed in five ways
(back-references, sorting by context, a bit-wise model with two settings, letter counts only) and described by its bytes (look) and by relations between neighbouring bytes (build). Only sizes and descriptions are kept, no contents.
python measure.py practice|test OUT.npz"""
import os, sys, zlib, bz2, lzma, hashlib, time, numpy as np
from multiprocessing import Pool
PY = os.path.dirname(sys.executable); W = os.environ.get('SystemRoot', r'C:\Windows')
ROOTS = [W + '\\' + d for d in ('System32', 'Fonts', 'Media', 'INF', 'Cursors', 'Globalization', 'Help', 'SystemResources', 'IME', 'InputMethod', 'Microsoft.NET', 'PolicyDefinitions', 'Boot', 'schemas')] + [PY]
SKIP = ('\\config', '\\logfiles', '\\winevt', '\\sru', '\\spool', '\\tasks', '\\driverstore')
FIELDS = dict(practice=dict(programs='.dll .exe .sys .pyd', web='.html .js .json .xml', drivers_index='.pnf', source='.py .h .c .pyi'),
              test=dict(resources='.mui .mun', compiled='.pyc', setup='.inf', certificates='.cat', packs='.pak', fonts='.ttf .ttc', tables='.nls .nlp', sound='.wav'))
CH, NC, CAP = 4096, 64, dict(practice=120, test=200)
LAGS = (1, 2, 3, 4, 6, 8, 12, 16)


def lz(b, lc, lp, pb):
    return len(lzma.compress(b, lzma.FORMAT_RAW, filters=[dict(id=lzma.FILTER_LZMA1, dict_size=4096, lc=lc, lp=lp, pb=pb, mode=lzma.MODE_NORMAL, nice_len=64, mf=lzma.MF_BT4)]))


def huff(b):
    c = zlib.compressobj(9, zlib.DEFLATED, -15, 9, zlib.Z_HUFFMAN_ONLY); return len(c.compress(b) + c.flush())


def deflate(b):
    c = zlib.compressobj(9, zlib.DEFLATED, -15, 9); return len(c.compress(b) + c.flush())


NAMES = ['references', 'sorting', 'bits_text', 'bits_words', 'letters']
RAW = [deflate, lambda b: len(bz2.compress(b, 1)), lambda b: lz(b, 3, 0, 0), lambda b: lz(b, 0, 2, 2), huff]
EMPTY = [g(b'') for g in RAW]                             # fixed wrapping is not part of the way


def ways(b):
    return [g(b) - e for g, e in zip(RAW, EMPTY)]


def ent(h):
    p = h[h > 0] / h.sum(); return float(-(p * np.log2(p)).sum())


def describe(x):
    h = np.bincount(x, minlength=256); s = np.sort(h)[::-1] / len(x); y = x.astype(int)
    look = [ent(h), (h > 0).mean(), h[0] / len(x), h[255] / len(x), h[32:127].sum() / len(x), h[128:].sum() / len(x), s[0], s[:4].sum(), s[:16].sum(), s[:64].sum()]
    b = []
    for k in LAGS:
        e = np.abs(y[k:] - y[:-k]); e = np.minimum(e, 256 - e); b += [(e == 0).mean(), (e <= 4).mean(), (e <= 16).mean()]
    for k in (2, 4):                                      # do places in a word have their own habits?
        b.append(ent(h) - np.mean([ent(np.bincount(x[i::k], minlength=256)) for i in range(k)]))
    g = y[:-2] * 65536 + y[1:-1] * 256 + y[2:]; b.append(len(np.unique(g)) / len(g))    # how many triples are new
    return look + b


def one(a):
    f, p = a
    try:
        raw = open(p, 'rb').read()
    except OSError:
        return None
    if len(raw) < 65536: return None
    X = [np.frombuffer(raw, np.uint8, CH, j) for j in np.linspace(0, len(raw) - CH, NC).astype(int) // 16 * 16]
    S = [ways(x.tobytes()) for x in X]
    return f, hashlib.sha256(raw).hexdigest(), os.path.basename(p), np.array(S, np.int16), np.array([describe(x) for x in X], np.float32)


if __name__ == '__main__':
    t0 = time.time(); F = FIELDS[sys.argv[1]]; ext = {e: f for f, s in F.items() for e in s.split()}; L = {f: [] for f in F}
    for r in ROOTS:
        for d, ds, fs in os.walk(r):
            if any(s in d.lower() for s in SKIP): ds[:] = []; continue
            for f in fs:
                e = os.path.splitext(f)[1].lower()
                if e in ext: L[ext[e]].append(os.path.join(d, f))
    jobs = []
    for f, ps in L.items():                               # order by hash of the name: a fixed, blind draw
        ps = sorted(set(ps), key=lambda p: hashlib.sha256(p.lower().encode()).hexdigest()); k = 0
        for p in ps:
            try: big = os.path.getsize(p) >= 65536
            except OSError: continue
            if big: jobs.append((f, p)); k += 1
            if k == CAP[sys.argv[1]] * 3 // 2: break
    with Pool(8) as P: R = [r for r in P.imap(one, jobs, 4) if r]
    seen, n, keep = set(), {}, []
    for r in R:
        if r[1] in seen or n.get(r[0], 0) >= CAP[sys.argv[1]]: continue
        seen.add(r[1]); n[r[0]] = n.get(r[0], 0) + 1; keep.append(r)
    np.savez_compressed(sys.argv[2], field=[r[0] for r in keep], sha=[r[1] for r in keep], name=[r[2] for r in keep], size=np.array([r[3] for r in keep]), desc=np.array([r[4] for r in keep]))
    print(n, f'{time.time() - t0:.0f} s')

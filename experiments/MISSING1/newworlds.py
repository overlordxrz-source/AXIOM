"""MISSING1, the worlds. python newworlds.py selfcheck | seen | deciding
seen = the lines and byte lists of OTHERKIND with its file types (the idea came from there); deciding = four new worlds, new functions, file types never used before.
Half of each kind's files is only looked at for traits, the other half only for refutations."""
import os, sys, re, hashlib, json, base64, codecs, time, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..', 'OTHERKIND'), os.path.join(HERE, '..', 'SWITCH1')]
import mjudge as M
NEW_TEXT = ('.pyi', '.mof', '.man', '.cdxml', '.adml', '.resx', '.ps1xml', '.xml', '.dectest', '.md', '.psd1', '.tcl', '.aspx', '.mfl', '.msg', '.xrm-ms'); NEW_BYTES = ('.sys', '.pyd', '.pnf', '.cur', '.pak', '.ttf', '.mun', '.ctb', '.nls', '.pyi', '.man', '.dectest', '.tcl', '.mfl'); EACH, LEAST = 150, 100

# words: one word of 3 to 20 signs
def camel(s): return re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', s)
WORDS = dict(rot13=lambda s: codecs.encode(s, 'rot13'), no_vowel=lambda s: re.sub('[aeiouAEIOU]', '', s), squeeze=lambda s: re.sub(r'(.)\1+', r'\1', s), camel=camel, snake=lambda s: re.sub(r'\W+', '_', camel(s)).lower(), trim=lambda s: re.sub(r'^\W+|\W+$', '', s), hash_digits=lambda s: re.sub(r'\d', '#', s), hide=lambda s: re.sub(r'\w', 'x', s), shape=lambda s: ''.join('9' if c.isdigit() else 'A' if c.isupper() else 'a' if c.islower() else c for c in s),
    halves=lambda s: s[len(s) // 2:] + s[:len(s) // 2], twist=lambda s: s[1:] + s[:1], big=lambda s: ''.join(c for c in s if c.isupper()), small=lambda s: ''.join(c for c in s if c.islower()), signs=lambda s: ''.join(c for c in s if not c.isalnum()), sort_fold=lambda s: ''.join(sorted(s, key=str.casefold)), json=lambda s: json.dumps(s), plain=lambda s: s.encode('ascii', 'replace').decode(), latin=lambda s: s.translate(str.maketrans('01345', 'oieas')),
    stem=lambda s: re.sub(r'(ing|ed|es|s)$', '', s), pig=lambda s: re.sub(r'^([^aeiou]+)(.+)$', r'\2\1ay', s), before=lambda s: s.split('.')[0], after=lambda s: s.split('=')[-1], no_quote=lambda s: re.sub('["\'<>]', '', s), pad=lambda s: s.rjust(12)[:12], code=lambda s: base64.b64encode(s.encode('utf-8', 'replace')).decode())
WORD_TRAITS = dict(digit=lambda s: any(c.isdigit() for c in s), capital=lambda s: any(c.isupper() for c in s), small=lambda s: any(c.islower() for c in s), beyond_ascii=lambda s: not s.isascii(), underscore=lambda s: '_' in s, dot=lambda s: '.' in s, equals=lambda s: '=' in s, quote=lambda s: any(c in '"\'<>' for c in s), twin=lambda s: bool(re.search(r'(.)\1', s)), over_12=lambda s: len(s) > 12, sign_at_end=lambda s: not s[0].isalnum() or not s[-1].isalnum(), camel=lambda s: camel(s) != s)
# pairs: 8 numbers of 16 bits
each = lambda f: lambda a: tuple(f(x) for x in a)
def run(f):
    def g(a):
        o = list(a[:1])
        for x in a[1:]: o.append(f(o[-1], x))
        return tuple(o)
    return g
import math
PAIRS = dict(swap=each(lambda x: x >> 8 | (x & 255) << 8), size=each(lambda x: min(x, 65536 - x) if 0 < x < 65536 else x), clip=each(lambda x: min(x, 4095)), low=each(lambda x: x & 255), high=each(lambda x: x >> 8), mod=each(lambda x: x % 1000), pop=each(lambda x: bin(x).count('1')), length=each(int.bit_length), shift=each(lambda x: x << 1 & 65535), half=each(lambda x: x >> 1), even=each(lambda x: x & ~1), root=each(math.isqrt), sort=lambda a: tuple(sorted(a)), gcds=run(math.gcd), ors=run(lambda p, x: p | x), ands=run(lambda p, x: p & x), step=lambda a: a[:1] + tuple(abs(y - x) for x, y in zip(a, a[1:])),
    unlike=lambda a: a[:1] + tuple(y for x, y in zip(a, a[1:]) if x != y), full=lambda a: tuple(x for x in a if x), sum2=lambda a: tuple((x + y) & 65535 for x, y in zip(a, a[1:] + a[:1])), ends=lambda a: a[4:] + a[:4], nega=each(lambda x: -x & 65535), max2=lambda a: tuple(max(x, y) for x, y in zip(a, a[1:] + a[:1])), folded=each(lambda x: (x ^ x >> 8) & 255))
PAIR_TRAITS = dict(over_32767=lambda a: max(a) > 32767, over_4095=lambda a: max(a) > 4095, zero=lambda a: 0 in a, all_small=lambda a: max(a) < 256, twin=lambda a: any(x == y for x, y in zip(a, a[1:])), all_same=lambda a: len(set(a)) == 1, low_zero=lambda a: any(x and not x & 255 for x in a), all_even=lambda a: all(x % 2 == 0 for x in a), in_order=lambda a: list(a) == sorted(a), both_bytes_same=lambda a: any(x and x >> 8 == x & 255 for x in a))
# phrases: the words of one line, 2 to 12
TWO = lambda w: tuple(' '.join(x) for x in zip(w, w[1:]))
PHRASES = dict(sort=lambda w: tuple(sorted(w)), once=lambda w: tuple(dict.fromkeys(w)), sizes=lambda w: tuple(str(len(x)) for x in w), firsts=lambda w: tuple(x[:1] for x in w), lasts=lambda w: tuple(x[-1:] for x in w), long=lambda w: tuple(x for x in w if len(x) > 2), alpha=lambda w: tuple(x for x in w if x.isalpha()), low=lambda w: tuple(x.lower() for x in w), clean=lambda w: tuple(y for y in (re.sub(r'\W', '', x) for x in w) if y), back=lambda w: w[::-1], turn=lambda w: w[1:] + w[:1], by_size=lambda w: tuple(sorted(w, key=len)), twos=TWO, inner=lambda w: tuple(x[::-1] for x in w), numbers=lambda w: tuple(x for x in w if any(c.isdigit() for c in x)), named=lambda w: tuple(x for x in w if x[:1].isupper()), cut4=lambda w: tuple(x[:4] for x in w), split=lambda w: tuple(y for x in w for y in re.split(r'[/._=-]', x) if y), counts=lambda w: tuple(str(w.count(x)) for x in w), head=lambda w: w[:3], tail=lambda w: w[-3:], longest=lambda w: tuple(x for x in w if len(x) == max(map(len, w))), title=lambda w: tuple(x[:1].upper() + x[1:] for x in w), glue=lambda w: (''.join(w),))
PHRASE_TRAITS = dict(repeat=lambda w: len(set(w)) < len(w), digit=lambda w: any(c.isdigit() for x in w for c in x), capital=lambda w: any(x[:1].isupper() for x in w), no_capital=lambda w: not any(c.isupper() for x in w for c in x), short_word=lambda w: any(len(x) <= 2 for x in w), sign_only=lambda w: any(not any(c.isalnum() for c in x) for x in w), inner_sign=lambda w: any(re.search(r'\w[/._=-]\w', x) for x in w), over_3=lambda w: len(w) > 3, over_7=lambda w: len(w) > 7, in_order=lambda w: list(w) == sorted(w), all_letters=lambda w: all(x.isalpha() for x in w))
# bits: 48 yes-or-no signs
nb = lambda f: lambda b: tuple(f(b[i - 1], b[i], b[(i + 1) % len(b)]) for i in range(len(b))) if b else b
bits8 = lambda f: lambda b: tuple(x for i in range(0, len(b), 8) for x in f(b[i:i + 8]))
def longest(b):
    o = [0] * len(b); c = 0
    for i, x in enumerate(b): c = c + 1 if x else 0; o[i] = c & 1
    return tuple(o)
BITS = dict(other=lambda b: tuple(1 - x for x in b), back=lambda b: b[::-1], back8=bits8(lambda x: x[::-1]), sort8=bits8(lambda x: tuple(sorted(x))), major=nb(lambda p, x, n: int(p + x + n > 1)), edge=nb(lambda p, x, n: p ^ x), r90=nb(lambda p, x, n: p ^ n), r110=nb(lambda p, x, n: int((p, x, n) not in ((1, 1, 1), (1, 0, 0), (0, 0, 0)))), grow=nb(lambda p, x, n: p | x | n), shrink=nb(lambda p, x, n: p & x & n), alone=nb(lambda p, x, n: x & (1 - p) & (1 - n)), turn=lambda b: b[1:] + b[:1], turn8=lambda b: b[8:] + b[:8], sort=lambda b: tuple(sorted(b)), parity=run(lambda p, x: p ^ x), first=run(lambda p, x: p | x), every=run(lambda p, x: p & x), no_top=bits8(lambda x: (0,) + x[1:]), top=bits8(lambda x: x[:1] * 8), even=bits8(lambda x: x[:7] + (sum(x[:7]) % 2,)), half=lambda b: b[:24] + (0,) * 24, fill8=bits8(lambda x: (int(any(x)),) * 8), runs=longest, swap=lambda b: tuple(y for i in range(0, len(b), 2) for y in b[i:i + 2][::-1]))
def stretch(b): return max(len(x) for x in re.split('(?<=0)(?=1)|(?<=1)(?=0)', ''.join(map(str, b))))
by = lambda b: [b[i:i + 8] for i in range(0, 48, 8)]
BIT_TRAITS = dict(top_bit=lambda b: any(x[0] for x in by(b)), empty_byte=lambda b: any(not any(x) for x in by(b)), full_byte=lambda b: any(all(x) for x in by(b)), more_ones=lambda b: sum(b) > 24, few_ones=lambda b: sum(b) < 8, run_of_10=lambda b: stretch(b) >= 10, no_run_of_5=lambda b: stretch(b) < 5, equal_bytes=lambda b: any(x == y for x, y in zip(by(b), by(b)[1:])), first=lambda b: b[0] == 1, all_zero=lambda b: not any(b))
NEW = dict(words=(WORDS, WORD_TRAITS, NEW_TEXT), pairs=(PAIRS, PAIR_TRAITS, NEW_BYTES), phrases=(PHRASES, PHRASE_TRAITS, NEW_TEXT), bits=(BITS, BIT_TRAITS, NEW_BYTES))


def decode(raw): return raw.decode('utf-16', 'ignore') if raw[:2] in (b'\xff\xfe', b'\xfe\xff') else raw.decode('utf-8', 'ignore')
def cut(w, raw, r):
    pick = lambda c: c[int(r.integers(len(c)))] if c else None
    if w == 'words': return pick([x for x in decode(raw).split() if 3 <= len(x) <= 20])
    if w == 'phrases': return pick([tuple(x) for x in (l.split() for l in decode(raw)[:200000].splitlines()) if 2 <= len(x) <= 12 and max(map(len, x)) < 40])
    n = dict(pairs=16, bits=6)[w]; o = int(r.integers(0, len(raw) - n + 1)); a = raw[o:o + n]; return tuple(np.frombuffer(a, '<u2').tolist()) if w == 'pairs' else tuple(int(c) for x in a for c in f'{x:08b}')
def seen_worlds():
    import worlds as Q
    line = dict(digit=lambda s: any(c.isdigit() for c in s), capital=lambda s: any(c.isupper() for c in s), beyond_ascii=lambda s: not s.isascii(), space_first=lambda s: s[:1].isspace(), space_last=lambda s: s[-1:].isspace(), underscore=lambda s: '_' in s, special=lambda s: any(c in '&<>"\'' for c in s), percent=lambda s: '%' in s, double_space=lambda s: '  ' in s, tab=lambda s: '\t' in s, one_word=lambda s: len(s.split()) == 1)
    byte = dict(over_127=lambda a: max(a) > 127, zero=lambda a: 0 in a, twin=lambda a: any(x == y for x, y in zip(a, a[1:])), repeat=lambda a: len(set(a)) < len(a), all_same=lambda a: len(set(a)) == 1, under_16=lambda a: min(a) < 16, in_order=lambda a: list(a) == sorted(a), odd_none=lambda a: all(x % 2 == 0 for x in a))
    return dict(lines=(Q.LINES, line, Q.TEXT), bytes=(Q.LISTS, byte, Q.BYTES)), Q.cut
def collect(exts):
    from choices import ROOTS, SKIP
    L = {}
    for R in ROOTS:
        for d, ds, fs in os.walk(R):
            if any(s in d.lower() for s in SKIP): ds[:] = []; continue
            for f in fs:
                e = os.path.splitext(f)[1].lower()
                if e in exts: p = os.path.join(d, f); L.setdefault(e, []).append((hashlib.sha256(('4' + p.lower()).encode()).hexdigest(), p))
    return {e: sorted(v)[:900] for e, v in L.items()}
def symbols(w, objs):                                      # rival: how often each byte (or sign) occurs in general
    c = np.zeros(257)
    for x in objs:
        t = x if isinstance(x, str) else ' '.join(x) if x and isinstance(x[0], str) else None
        if t is None: t = [v for y in x for v in (y & 255, y >> 8)] if w == 'pairs' else [int(''.join(map(str, x[i:i + 8])), 2) for i in range(0, 48, 8)] if w == 'bits' else list(x)
        else: t = [min(ord(q), 256) for q in t]
        c += np.bincount(t, minlength=257)[:257]
    return c / max(c.sum(), 1)
def world(a):
    w, L, old = a; (F, TR, exts), cutter = (seen_worlds()[0][w], seen_worlds()[1]) if old else (NEW[w], cut); obj, kind = [], []
    for e in exts:
        k, seen = [], set()
        for h, p in L.get(e, []):
            try:
                if not 200 <= os.path.getsize(p) < 3e6: continue
                raw = open(p, 'rb').read()
            except OSError: continue
            x = cutter(w, raw, np.random.default_rng(int(h[:12], 16)))
            if x is not None and x not in seen: seen.add(x); k.append(x)
            if len(k) == EACH: break
        if len(k) >= LEAST: obj += k; kind += [e] * len(k)
    kind = np.array(kind); ref = np.zeros(len(kind), bool)
    for e in set(kind.tolist()): ref[np.flatnonzero(kind == e)[::2]] = True
    T = np.array([[bool(t(x)) for x, q in zip(obj, ref) if q] for t in TR.values()]); S = np.array([symbols(w, [x for x, q, e in zip(obj, ref, kind) if q and e == k]) for k in np.unique(kind)]); use = [x for x, q in zip(obj, ref) if not q]
    fs = list(F.values()); one = [[f(x) for x in use] for f in fs]; rows = one + [[g(y) for y in row] for row in one for g in fs]; parts = [(i, -1) for i in range(len(fs))] + [(i, j) for i in range(len(fs)) for j in range(len(fs))]
    d = {}; O = np.array([[d.setdefault((j, x), len(d)) for j, x in enumerate(row)] for row in rows], np.int32); O, i = np.unique(O, axis=0, return_index=True)
    return w, {str(e): int((kind == e).sum()) for e in np.unique(kind)}, list(TR), len(rows), len(O), M.judge(O, kind[~ref], np.array(parts)[i], len(fs), T, kind[ref], S)


if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'selfcheck':                         # random input only
        r = np.random.default_rng(2)
        for w, (F, TR, _) in NEW.items():
            txt = ' '.join(''.join(chr(int(c)) for c in r.choice(np.r_[33:126, 200:300], r.integers(1, 9))) + ('\n' if r.random() < .2 else '') for _ in range(4000)).encode(); obj = [cut(w, txt if w in ('words', 'phrases') else r.integers(0, 256, 5000, dtype=np.uint8).tobytes(), r) for _ in range(60)]
            assert all(type(g(f(x))) == type(x) for x in obj for f in F.values() for g in F.values()) and all(t(x) in (True, False) or bool(t(x)) in (True, False) for x in obj for t in TR.values()); print(w, len(F), 'functions', len(TR), 'traits: all give an answer')
        assert PAIRS['swap']((0x1234,)) == (0x3412,) and PAIRS['size']((65535,)) == (1,) and WORDS['camel']('aBc') == 'a Bc' and BITS['edge']((1, 0, 0, 1)) == (0, 1, 0, 1) and stretch((0, 0, 0, 1, 1)) == 3
    else:
        old = sys.argv[1] == 'seen'; W = seen_worlds()[0] if old else NEW; L = collect({e for v in W.values() for e in v[2]})
        ts = []
        with Pool(4) as P:
            for w, n, tr, c, u, t in P.imap(world, [(w, L, old) for w in W]):
                ts.append(t); M.show(w, t); print('     objects', n, 'chains', c, 'different', u)
                if 'F' in t: ks = list(n); print('     flags (home < other, one minus ten):', '; '.join(f"{ks[h]} < {ks[o]} {t['gain'][h, o]:+.2f}" for h, o in zip(*np.nonzero(t['F'])))); print('     traits never seen:', '; '.join(f'{ks[h]}: ' + ', '.join(tr[q] for q in np.flatnonzero(t['freq'][:, h] == 0)) for h in range(len(ks))))
        M.show_pooled('TOGETHER', M.pooled(ts))
    print(f'{time.time() - t0:.0f} s')

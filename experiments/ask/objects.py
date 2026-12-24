"""Natural collection of rules for asking (the file-type rules that macOS ships): for how many of the 42 families that use computed places does this Mac hold real files on which a computed place MATTERS? Prints families and counts only, never a rule. System and program folders only.
How: a family's rules are copied to scratch twice, whole (a) and without the lines whose place is computed '(...)' and what hangs below them (b). A sample is a hit if a and b describe it differently.
First two versions used the options -m and -M, which this Mac's 'file' silently ignores: every count was 0. Only the variable MAGIC works. CONTROL, checked in every part before anything is printed: a Windows program must be a hit for 'msdos', and must be plain 'data' under a rule that cannot match. python3 -I experiments/ask/objects.py LIST PART PARTS"""
import os, re, subprocess, sys, collections
D = '/usr/share/file/magic'; T = os.path.abspath('scratch/ask/m'); os.makedirs(T, exist_ok=True); lst, part, parts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fam = {}
CTRL = '/opt/homebrew/lib/python3.14/site-packages/distlib/w64.exe'
for f in sorted(os.listdir(D)):
    L = open(os.path.join(D, f), encoding='latin1').read().split('\n'); out = []; cut = None; n = 0
    for l in L:
        m = re.match(r'(>*)(\S+)', l)
        if m and l[0] != '#' and not l.startswith('!:'):
            d = len(m.group(1)); n += '(' in m.group(2)
            if cut is not None and d > cut: continue
            cut = None
            if '(' in m.group(2): cut = d; continue
        elif cut is not None and l.startswith('!:'): continue
        out.append(l)
    if n: fam[f] = (n, '\n'.join(L), '\n'.join(out))
def ask(text, name, paths):
    q = f'{T}/{name}'; open(q, 'w', encoding='latin1').write(text); l = f'{T}/{name}.lst'; open(l, 'w').write('\n'.join(paths) + '\n')
    r = subprocess.run(['/usr/bin/file', '-N', '-0', '-f', l], capture_output=True, env={'MAGIC': q}); s = r.stdout.decode('utf8', 'replace'); out = {}
    parts_ = re.split('(?:^|\n)([^\n\0]+)\0', s)
    for p, d in zip(parts_[1::2], parts_[2::2]): out[p] = d.lstrip(':').strip()
    return out, r.stderr.decode('utf8', 'replace').count('\n')
if __name__ == '__main__':
    c = [ask(t, f'ctrl{part}.{k}', [CTRL])[0].get(CTRL) for k, t in zip('abz', (*fam['msdos'][1:], '0\tstring\tZZZZ\tzz test\n'))]
    assert c[0] != c[1] and c[2] == 'data', ('CONTROL FAILED', c)
    P = [p for p in open(lst).read().split('\n') if p]
    for i, (f, (n, a, b)) in enumerate(fam.items()):
        if i % parts != part: continue
        (x, e), (y, e2) = ask(a, f'{f}.a', P), ask(b, f'{f}.b', P); both = [p for p in P if p in x and p in y]; hit = [p for p in both if x[p] != y[p]]
        ends = collections.Counter(os.path.splitext(p)[1].lower()[:10] or '-' for p in hit); print('F', f, 'computed', n, '| compared', len(both), 'of', len(P), '| hits', len(hit), '| endings', dict(ends.most_common(6)), '| warnings', e, e2, flush=True)

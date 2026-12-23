"""Which facts can each finisher take at all? accept.py NAMES TRIES OUT : one line per fact that occurs in the tries and engine, on the trivial goal."""
import sys, re; nm = {l.rstrip('\n'): i for i, l in enumerate(open(sys.argv[1]))}; use = set()
for l in open(sys.argv[2]): use |= set(re.findall(r'_root_\.([^,\]\s)]+)', l.split('\t')[2]))
with open(sys.argv[3], 'w') as o:
    for f in sorted(use):
        if f in nm:
            for e in ('simp', 'grind'): o.write(f'{nm[f]}:{e}\ttrivial\t{e} only [_root_.{f}]\n')
print(len(use), 'facts', sum(f not in nm for f in use), 'unknown')

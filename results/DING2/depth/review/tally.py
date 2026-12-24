import re,glob,collections
C=collections.defaultdict(list)
for f in sorted(glob.glob('results/DING2/depth/dev/*.txt'))+['results/DING2/wait2/'+x for x in ('wide_1.txt','wide_2.txt','grid_a5.txt','follow_2.txt','follow_3.txt')]:
    for l in open(f):
        c=[x.strip() for x in l.split('|')]; g=lambda n:next((x.split()[1] for x in c if x.startswith(n+' ')),None)
        r=next(x for x in c if x.startswith('right') or '2:' in x)
        C[(c[0],g('arm') or 'rec',g('loops'),g('width') or '256')].append((g('decay'),g('step'),g('updates'),'s'+g('seed'),r.split()[-1]))
t=0
for k,v in C.items(): t+=len(v); print(k,len(v),'runs',len(set(x[:2] for x in v)),'settings',v if len(v)<14 else '')
print('total',t)

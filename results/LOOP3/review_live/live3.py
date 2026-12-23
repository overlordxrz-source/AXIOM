"""more problems of the group 'neither' (library order, OWN7 bundles), not in the first sample"""
import sys, numpy as np
sys.argv=['x','n_dump.npz','n_base.npz','60','live.tsv','-','-']+sys.argv[1:]
nm=[l.rstrip('\n') for l in open('/private/tmp/claude-501/s/973041216138/scratchpad/loop3/names.txt')]; ok=lambda n: all(c.isalnum() or c in "._'?!" or ord(c)>127 for c in n) and '_private' not in n
z=np.load('n_dump.npz'); o=np.load('n_base.npz'); q=o['q']; ne=q[~o['X_none']&~o['X_links']]; bo=q[o['X_none']&o['X_links']]
old={int(l.split('|')[0]) for l in open('live.tsv')}; r=np.random.default_rng(21); I=[int(x) for x in r.permutation(ne) if int(x) not in old][:180]; J=[int(x) for x in r.permutation(bo) if int(x) not in old][:60]
bun={(int(i),a):[int(x) for x in f if x>=0] for i,a,f in zip(z['i'],z['a'],z['facts']) if a in ('none','links')}
import os
bad={'simp':set(),'grind':set()}; known=set()
for f in ('live.rej','lv0.rej','lv1.rej','live3.rej'):
    if os.path.exists(f):
        for l in open(f): a,s,_=l.split('\t'); j,e=a.split(':'); known.add(int(j)); (bad[e].add(int(j)) if s!='1' else None)
need=sorted({x for i in I+J for a in ('none','links') for x in bun[i,a] if ok(nm[x])}-known)
with open('live3.acc','w') as f:
    for x in need:
        for e in ('simp','grind'): f.write(f'{x}:{e}\ttrivial\t{e} only [_root_.{nm[x]}]\n')
print('to test',len(need),'neither',len(ne),'both',len(bo))
for n,(a_,b_) in enumerate(((0,60),(60,120),(120,180))):
    with open(f'live3_{n}.tsv','w') as f:
        for c,LI in (('neither',I[a_:b_]),('both',J[a_//3:b_//3])):
            for i in LI:
                for a in ('none','links'):
                    F=[x for x in bun[i,a] if ok(nm[x])]; g=lambda e: ', '.join('_root_.'+nm[x] for x in F if x not in bad.get(e,()))
                    for e,x in (('simp',f'simp_all only [{g("simp")}]'),('elim',f'solve_by_elim [{g("elim")}]'),('grind',f'grind only [{g("grind")}]')): f.write(f'{i}|{c}|{a}|{e}\t{nm[i]}\t(intros; {x})\n')

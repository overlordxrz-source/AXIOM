"""builds the live check: real 64-fact bundles of 'none' and 'links' handed to the engine. live.py DUMP OUTCOMES NRANDOM OUT ACC|- REJ|-"""
import sys, re, numpy as np
R=np.load('/Users/overlord/Projects/AXIOM/results/X18/record.npz'); nm=[l.rstrip('\n') for l in open('/private/tmp/claude-501/s/973041216138/scratchpad/loop3/names.txt')]
ok=lambda n: all(c.isalnum() or c in "._'?!" or ord(c)>127 for c in n) and '_private' not in n
z=np.load(sys.argv[1]); o=np.load(sys.argv[2]); q=o['q']; N,L=o['X_none'],o['X_links']; r=np.random.default_rng(11)
lo=q[L&~N]; no=q[N&~L]; bo=q[N&L]; ne=q[~N&~L]; k=int(sys.argv[3])
pick=lambda a,k: np.sort(r.choice(a,min(k,len(a)),replace=False)); ch={'Lonly':pick(lo,k),'Nonly':pick(no,k),'both':pick(bo,k//2),'neither':pick(ne,k)}
print({a:(len(b),len(ch[c])) for (a,b),c in zip((('Lonly',lo),('Nonly',no),('both',bo),('neither',ne)),ch)})
bun={(int(i),a):[int(x) for x in f if x>=0] for i,a,f in zip(z['i'],z['a'],z['facts'])}
if sys.argv[6]=='-':
    use=sorted({x for c in ch.values() for i in c for a in ('none','links') for x in bun[int(i),a] if ok(nm[x])}); f=open(sys.argv[5],'w')
    for x in use:
        for e in ('simp','grind'): f.write(f'{x}:{e}\ttrivial\t{e} only [_root_.{nm[x]}]\n')
    print(len(use),'facts to test'); sys.exit()
bad={'simp':set(),'grind':set()}
for l in open(sys.argv[6]): a,s,_=l.split('\t'); (bad[a.split(':')[1]].add(int(a.split(':')[0])) if s!='1' else None)
f=open(sys.argv[4],'w')
for c,I in ch.items():
    for i in I:
        for a in ('none','links'):
            b=[x for x in bun[int(i),a] if ok(nm[x])]; g=lambda e: ', '.join('_root_.'+nm[x] for x in b if x not in bad.get(e,()))
            for e,x in (('simp',f'simp_all only [{g("simp")}]'),('elim',f'solve_by_elim [{g("elim")}]'),('grind',f'grind only [{g("grind")}]')): f.write(f'{i}|{c}|{a}|{e}\t{nm[int(i)]}\t(intros; {x})\n')
print({k:len(v) for k,v in bad.items()},'facts refused')

import sys, re, collections as C, math, glob
own=re.compile(r'^(Nat\.ToInt|Int\.Internal|Int\.Nonneg|Int\.Linear|Nat\.Internal|Lean\.|Std\.\w*Package|\w+(\.\w+)*\.inst\w*Package)')
def rd(files):
    w=C.defaultdict(int); tries=C.defaultdict(int)
    for fn in files:
        for l in open(fn):
            u=l.rstrip('\n').split('\t'); i,c,a,e=u[0].split('|'); tries[c,i,a]+=1; w[c,i,a]|=int(u[1]=='1' and len(u)>5 and u[3]=='kernel' and not any(x and not own.match(x) for x in u[5].split(',')))
    return w,tries
def tot(title,files,size,x,y,replay):
    w,t=rd(files); T=V=0; print('==',title); cx=cy=0
    for h,N in size.items():
        I=[i for (c,i,a) in t if c==h and a==x and t[h,i,x]==3 and t.get((h,i,y))==3]; n=len(I)
        if not n: print('  ',h,N,'NOT SAMPLED'); continue
        p=sum(w[h,i,x]>w[h,i,y] for i in I); m=sum(w[h,i,x]<w[h,i,y] for i in I); d=(p-m)/n; q=(p+m+1)/(n+1); v=max(q-d*d,0)*(1-n/N) if n<N else 0
        T+=N*d; V+=N*N*v/n; cx+=N*sum(w[h,i,x] for i in I)/n; cy+=N*sum(w[h,i,y] for i in I)/n
        print(f'   {h:8s} stratum {N:5d} run {n:4d}: {y} closes {sum(w[h,i,y] for i in I)}, {x} {sum(w[h,i,x] for i in I)}; only {x} {p}, only {y} {m}')
    s=math.sqrt(V); print(f'   weighted live lead {T:+.0f} [{T-1.96*s:+.0f}, {T+1.96*s:+.0f}] (sampling error only) of {sum(size.values())}; replay {replay:+d}; live closed about {cy:.0f} and {cx:.0f}')
import os
tot('sequences, random order, draw 1, last third, beside S\'',['lv1.out'],{'L>N':43,'N>L':16,'same1':409,'same0':264},'links.3','none.3',27)
tot('sequences, draw 2 (same1 not sampled)',['lw2.out'],{'L>N':47,'N>L':16,'same0':251},'links.3','none.3',31)
tot('numbers, random order, draw 1',['lv0.out'],{'L>N':24,'N>L':12,'same1':235,'same0':118},'links.3','none.3',12)
for t,f,s in (('sequences d1',['lv1.out'],{'L>T':12,'T>L':4}),('numbers d1',['lv0.out'],{'L>T':9,'T>L':5})): tot('links against latest, discordant only, '+t,f,s,'links.3','latest.3',s['L>T']-s['T>L'])
tot('numbers, LIBRARY order, OWN7 bundles, all thirds',['live.out']+sorted(glob.glob('live3_*.out')),{'Lonly':131,'Nonly':25,'both':613,'neither':2818},'links','none',106)

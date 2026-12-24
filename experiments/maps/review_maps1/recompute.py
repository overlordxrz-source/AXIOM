import gzip, numpy as np, collections
D=collections.defaultdict(dict)
for l in gzip.open('/Users/overlord/Projects/AXIOM/results/MAPS/carry_raw.txt.gz','rt'):
    x=l.split()
    if x[0]=='B': D[tuple(x[1:4])].setdefault(x[5],{})[int(x[4])]=[float(z) for z in x[6:]]
rng=np.random.default_rng(424242)
def ci(num,den,B=10000):
    n=len(num); w=rng.multinomial(n,[1/n]*n,B); q=(w@num)/(w@den); return num.mean()/den.mean(),*np.percentile(q,[2.5,97.5]),(q>=1).mean()
A={c:{a:np.array([d[a][s] for s in range(200)]) for a in d} for c,d in D.items()}
print('lives',{len(v) for d in D.values() for v in d.values()})
for how in ('random','exits','goal','scrambled'):
  print('#####',how)
  for lang in ('equal','full','wide'):
    for book in ('words','pair'):
      if lang=='equal' and book=='pair': continue
      d=A[lang,book,how]; T={a:v.sum(1) for a,v in d.items()}
      print('==',lang,book,' '.join(f'{a} {v.mean():.0f}' for a,v in T.items()))
      for a,b in (('parts','fresh'),('parts','whole'),('parts','edit'),('whole','edit'),('parts','everything'),('whole','fresh'),('everything','fresh'),('hedge','fresh'),('hedge','parts'),('hedge','whole'),('hedge','everything'),('parts','told'),('told','fresh')):
        if T[a].sum() and T[b].sum(): r=ci(T[a],T[b]); print(f'   {a}/{b} {r[0]:.4f} [{r[1]:.4f}, {r[2]:.4f}]',end='')
      print(); f=d['fresh']
      for a in ('whole','parts','edit','everything'):
        if d[a].sum(): print(f'   {a}: fresh/arm by position',' '.join(f'{z:.1f}' for z in f.mean(0)/d[a].mean(0)),f'| share kinds1-3 {d[a][:,:3].sum()/d[a].sum():.3f} | kinds4-10 {f[:,3:].mean()/d[a][:,3:].mean():.1f}x | cum arm/fresh',' '.join(f'{z:.2f}' for z in d[a].mean(0).cumsum()/f.mean(0).cumsum()),f'| median life {np.median(T[a]):.0f} vs {np.median(T["fresh"]):.0f}, median ratio {np.median(T[a]/T["fresh"]):.2f}, share>1.5x {np.mean(T[a]>1.5*T["fresh"]):.2f}, >1x {np.mean(T[a]>T["fresh"]):.2f}, top5% lives share of total {np.sort(T[a])[-10:].sum()/T[a].sum():.2f}')
      de=f[:,0]<20
      print('   first kind dead ends in',de.sum(),'lives: everything/fresh at kind 2',round(d['everything'][de,1].mean()/f[de,1].mean(),2),'cum after 2 (all lives)',round(d['everything'][:,:2].sum()/f[:,:2].sum(),2))
      print('   hedge<=2fresh every row:',bool((d['hedge']<=2*f+.11).all()),'max',round((d['hedge']/f).max(),2))

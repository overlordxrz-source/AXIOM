import re,statistics as S
D='/Users/overlord/Projects/AXIOM/results/STRAT/run1/'
F={}
for o in (5,3,0,-1):
  R=[]
  for s in range(101,105):
    for l in open(f'{D}B_{o}_{s}.txt'):
      R.append({k:int(x) for k,x in re.findall(r'(gap|pairs|merge|join) (-?\d+)',l)}); F.setdefault(o,[]).append((s,re.search(r'outer \S+ (\S+)',l)[1]))
  for k in('gap','pairs','merge','join'): print(o,k,S.median(abs(r[k]) for r in R),'fail',sum(r[k]<0 for r in R))
  q=[r['join']/min(r[k] for k in('gap','pairs','merge') if r[k]>0) for r in R]; print(o,'join/best successful rival median %.3f'%S.median(q),sum(x<1 for x in q))
print('shared formulas 0 and -1',len(set(F[0])&set(F[-1])),'distinct in each',len(set(F[0])),len(set(F[-1])))
T={}
for s in range(101,111):
  L=[re.sub(r'  TIE \d+ ','',l).strip() for l in open(f'{D}T_200_4_{s}.txt') if 'TIE' in l]; T[s]=frozenset(L)
print('distinct tie sets',len(set(T.values()))); 
for z in set(T.values()):
  print([s for s in T if T[s]==z]); print('\n'.join(sorted(z)))

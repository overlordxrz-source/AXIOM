import re,glob,statistics as S
A={}
for o in (5,3,0,-1):
  R=[]
  for s in range(101,105):
    for l in open(f'X_{o}_{s}.txt'):
      if l[0]=='X': R.append({k:int(v) for k,v in re.findall(r'([A-Za-z]+[0-9]?) (-?\d+)',l.split('outer',1)[1])})
  A[o]=R; print('outer',o,'n',len(R),'joint: tests share of join bill %.2f'%S.median(r['jointests']/r['join'] for r in R),'median tests',S.median(r['njt'] for r in R))
  for k in R[0]:
    if k in('K','E','njt','joinruns','jointests'): continue
    v=[abs(r[k]) for r in R]; print('  %-10s fail %2d median %11.0f  /gap %7.3f  /peelidx1 %7.3f  join/this %7.3f  this<join in %d, this<gap in %d'%(k,sum(r[k]<0 for r in R),S.median(v),S.median(abs(r[k])/r['gap'] for r in R),S.median(abs(r[k])/abs(r['peelidx1']) for r in R),S.median(r['join']/abs(r[k]) for r in R),sum(0<r[k]<r['join'] for r in R),sum(0<r[k]<r['gap'] for r in R)))
m=A[5]+A[-1]
for k in('gap','join','peelidx1','peelscan1','lazy2','jchain2','hashlazy2','join2'): print('even mix sum',k,round(sum(abs(r[k]) for r in m)/1e6,2))
for k in ('gap','join'): print('worst peel/%s'%k,{o:max(abs(r['peelidx1'])/r[k] for r in A[o]) for o in A})

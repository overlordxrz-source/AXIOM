import re,os,statistics as S
D='/Users/overlord/Projects/AXIOM/results/STRAT/run1/'
sav=[];fb=[]
for n in ('200_4','30_200','8_1'):
  for s in range(101,111):
    ls=open(f'{D}A_{n}_{s}.txt').read().splitlines()
    h=ls[0].split(); assert h[1]==n.split('_')[0] and h[3]==n.split('_')[1] and h[5]=='1' and h[7]==str(s),h
    ap=int(h[-1]); sizes={int(l.split()[1][:-1]):int(l.split()[2]) for l in ls if l.startswith('size ')}
    assert sum(sizes.values())+1==983396 and max(sizes)==16
    imp=[l for l in ls if l.startswith('  size')]
    c=[int(re.search(r'costs (\d+)',l)[1]) for l in imp]
    nw=[tuple(map(int,re.search(r'miss (\d+) of (\d+)',l).groups())) for l in ls if 'new worlds' in l]
    print(n,s,ap,c,round(c[-1]/ap,4) if c else 1,'new',all(a==b for a,b in nw),len(nw),imp[-1].split('): ')[1] if imp else 'ALL PAIRS')
    if n=='200_4': sav.append((ap-c[-1])/8); fb.append(float(re.search(r'far ([\d.]+)M',imp[0])[1])); T=[l for l in open(f'{D}T_200_4_{s}.txt') if 'TIE' in l]; assert len(set(T))==8 and all(int(l.split()[1])==c[-1] for l in T)
print('saving per question',S.mean(sav),min(sav),max(sav),'first-find bill',min(fb),max(fb),'questions to pay back',S.mean(fb)*1e6/S.mean(sav))
B={}
for o in (5,3,0,-1):
  R=[]; E=[]
  for s in range(101,105):
    L=open(f'{D}B_{o}_{s}.txt').read().splitlines(); assert len(L)==10
    for l in L:
      v=dict(re.findall(r'(gap|pairs|merge|join) (-?\d+)',l)); R.append((s,{k:int(x) for k,x in v.items()})); E.append(re.search(r'E=(\S+)',l)[1])
  B[o]=R; q=[r['join']/r['gap'] for _,r in R]
  print(o,'median',S.median(q),'cheaper',sum(x<1 for x in q),'fails',{k:sum(r[k]<0 for _,r in R) for k in('gap','pairs','merge','join')},'E not a chain of F:',sum(not re.fullmatch(r'(F\[)*t\]*',e) for e in E), 'per seed medians',[round(S.median(r['join']/r['gap'] for s,r in R if s==z),3) for z in range(101,105)])
m=[r for _,r in B[5]+B[-1]]; print(sum(r['gap'] for r in m)/1e6,sum(2*min(r['gap'],r['join']) for r in m)/1e6)

"""All replacement words of REVIEW_HRLR_TESTS_V4.md applied together, run over the grid. Every name judged on its own; 'asked first' only where the new words say so."""
import itertools as it, collections
S='UBM'; YN=(True,False)
ROW={ # name -> row of section 10 (old number or new) after the changes
 'T1 pass':'202','T1 open pass':'203','T1 stop':'201','T2 pass':'204','T2 stop':'205','T2 a hand-made address wins':'new','T3 pass':'209/211/new','T3 map':'208',
 'T3 stop: demands fail':'207','T3 stop: any second training':'207','T3 stop: ready-made':'206','T3 stop: learning unnecessary':'206','T3 ordinary training is enough':'new',
 'T4 pass':'211/new','T4 label':'209','T4 idle':'209','T4 spare':'209','T5a helps':'210','T5a two single helps':'counts for nothing (words of row 2)','T5a stop':'new','T5b pass':'211/new','T5b stop':'new',
 'T2 no verdict':'new catch-all','T3 no verdict':'new catch-all','T3 no verdict: nobody finds':'new catch-all','T4 no verdict':'new catch-all'}
seen=set()
def rep(n,rows):
    c=collections.Counter(' + '.join(sorted(v)) or 'undecided' for v in rows); two=sum(k for x,k in c.items() if '+' in x and not all('stop' in y for y in x.split(' + ')))
    for v in rows: seen.update(v)
    print(f'{n}: {len(rows)} outcomes, two verdicts at once (several stops of T3 allowed): {two}'); [print('   ',k,m) for k,m in c.most_common()]
r=[]
for b in range(3):
  for p in it.product(S,repeat=3):
    for f in it.product(S,repeat=3):
      for d,PL,near in it.product(S,S,S):
        v=set(); bp=set(p)=={'U'}; bf=set(f)=={'U'}; ps=bf or(bp and PL=='U')
        if ps: v.add('T1 pass')
        if bp and not bf and PL!='U': v.add('T1 open pass')
        if not bp and not bf and near=='U' and p[b]==f[b]==d=='B': v.add('T1 stop')
        r.append(v)
rep('T1',r)
r=[]
for rd,E,a50,hm in it.product(YN,'-+u',YN,YN):
    v=set()
    if not rd: v.add('T2 no verdict')
    if rd and E=='-': v.add('T2 pass')
    if rd and E=='+' and a50 and not hm: v.add('T2 stop')
    if rd and E=='+' and hm: v.add('T2 a hand-made address wins')
    r.append(v)
rep('T2',r)
r=[]
for A0,T,C,H,q0,qA,qW,sn,sr in it.product(S,repeat=9):
  for hi,fA,fT,fH,fP,f0 in ((1,1,1,1,1,1),(0,1,1,1,1,1),(0,1,1,1,1,0),(0,1,0,0,1,0),(0,1,1,0,1,0),(0,1,0,1,1,0),(0,0,0,0,1,0),(0,0,1,1,1,1),(0,0,0,0,0,0)):   # hi = A0 above 80; f. = at least 20 above chance
    v=set()
    if not(fA or fT or fH or fP or f0): r.append({'T3 no verdict: nobody finds'}); continue
    allb=A0==T==C==H=='U'
    if allb and fA: v.add('T3 pass' if sn==sr=='U' else 'T3 map')
    if q0==qA==qW=='U' and A0=='B': v.add('T3 stop: demands fail')
    if A0=='U' and C=='B': v.add('T3 stop: any second training')
    if A0=='U' and T=='B' and fT: v.add('T3 stop: ready-made')
    if A0=='U' and H=='B' and fH: v.add('T3 stop: learning unnecessary')
    if A0!='U' and q0!='U': v.add('T3 ordinary training is enough' if hi else 'T3 no verdict')
    r.append(v)
rep('T3',r)
r=[]
Q=('U3','U','B','M')   # U3 = above rerun and above a random third address; U = above rerun only
for f,ctl,h,ef,Bok in it.product(Q,YN,Q,Q,YN):
  for c1,c2,c3,e1,e2,e3 in it.product(YN,repeat=6):          # all changes: upper end under 5?
    fol,hol,fe=f=='U3',h=='U3',ef=='U3'
    if not Bok or not(fol or ctl or fe): r.append({'T4 no verdict'}); continue
    v=set()
    if fol and c2 and hol: v.add('T4 pass')
    if fol and c2 and h=='B': v.add('T4 label')
    quiet=not fol and not hol and c1 and c2 and c3
    if quiet and not fe and e1 and e2 and e3: v.add('T4 idle')
    if quiet and fe: v.add('T4 spare')
    r.append(v)
rep('T4',r)
r=[]
for b in range(5):
  for x in it.product(S,repeat=5):
    for add,near in it.product(S,YN):
      v=set(); al=set(x)=={'U'}
      if al: v.add('T5a helps' if add=='U' else 'T5a two single helps')
      if not al and x[b]=='B' and near: v.add('T5a stop')
      r.append(v)
rep('T5 first part',r)
r=[]
for o,h,m,sn,sr in it.product(S,repeat=5):
    v=set(); ps=o==h==m==sn==sr=='U'
    if ps: v.add('T5b pass')
    if not ps and 'B' in(o,h,m): v.add('T5b stop')
    r.append(v)
rep('T5 second part',r)
print('names never reached:',set(ROW)-seen or 'none','| names without a row:',seen-set(ROW) or 'none')

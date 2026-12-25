"""Verdict by verdict: the functions of grid.py (only the rule functions are loaded, its runs are not started) against mine, same outcomes."""
import itertools as it, io, contextlib
src=open('/Users/overlord/Projects/AXIOM/results/HRLR_MATERIAL/rules_v4/grid.py').read().split('TF=(True,False)')[0]; G={}; exec(src,G)
s0=open('myrules.py').read(); M={}
with contextlib.redirect_stdout(io.StringIO()): exec(s0,M)
mp={'U':'+','B':'b','M':'u'}; S='UBM'
d=n=0
for b in range(3):
  for p in it.product(S,repeat=3):
    for f in it.product(S,repeat=3):
      for dd in it.product(S,repeat=3):
        for ps in S:
          for nr in S:
            P=dict(zip('nrf',p)); F=dict(zip('nrf',f)); D=dict(zip('nrf',dd)); k='nrf'[b]
            for X in(P,F,D): X['best']=X[k]
            mine={x.lower() for x in M['T1'](P,F,D,ps,nr)}; his=set(G['T1'](*[mp[x] for x in (*p,*f,*dd,ps,nr)])); n+=1
            if mine!=his: d+=1; bad=(mine,his) if d==1 else bad
print('T1',n,'differ',d,'first difference (mine, grid.py):',bad if d else '-')
d=n=0
for x in it.product(*[S]*7,(True,False),S):
    A0,T,C,H,Ap0,ApA,ApW,hi,sol=x; v=set(); allb=all(z=='U' for z in(A0,T,C,H))
    if allb: v.add('pass' if sol=='U' else 'map')
    if Ap0==ApA==ApW=='U' and A0=='B': v.add('df')
    if A0=='U' and C=='B': v.add('2nd')
    if A0=='U' and T=='B': v.add('rm')
    if A0=='U' and H=='B': v.add('un')
    if A0!='U' and Ap0!='U': v.add('oe' if hi else 'nv')
    h=' '.join(G['T3'](*[mp[z] for z in(A0,T,C,H,Ap0,ApA,ApW)],hi,mp[sol])); tr={'map without':'map','demands fail':'df','any second':'2nd','ready-made':'rm','learning unn':'un','ordinary':'oe','no verdict':'nv'}
    w={b for a,b in tr.items() if a in h}|({'pass'} if h=='pass' else set()); n+=1; d+=w!=v
print('T3',n,'differ',d)
d=n=0
for r,E,a,hm in it.product((True,False),'-+u',(True,False),(True,False)):
    v=['no verdict'] if not r else ['pass'] if E=='-' else ['stop'] if E=='+' and a and not hm else []; n+=1; d+=v!=G['T2'](r,E,a,hm)
print('T2',n,'differ',d)
d=n=0
for b in range(5):
    for x in it.product(S,repeat=5):
        for near in S:
            v=['helps'] if all(k=='U' for k in x) else ['stop'] if x[b]=='B' and near=='U' else []; n+=1; d+=v!=G['T5a'](*[mp[k] for k in x],mp[near])
print('T5 first',n,'differ',d,'(all from "against any" instead of "against the best")')

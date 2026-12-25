"""Decision rules of section 5 (fourth version), written from the text alone, BEFORE rules_v4 was opened.
Every named verdict is judged on its own (no if/elif), so that overlaps show.
A comparison is an interval (lo,hi). States:  U = 'above 0' (lo>0);  B = 'below 5' (not above 0 and hi<5);  M = neither.
"""
import itertools, collections
S='UBM'
def tally(name, rows, named, exclusive_note=''):
    c=collections.Counter(); ov=collections.Counter(); ex={}
    for st,v in rows:
        k=' + '.join(sorted(v)) if v else 'undecided (default)'
        c[k]+=1; ex.setdefault(k,st)
    print(f'\n== {name}: {sum(c.values())} combinations'); 
    for k,n in c.most_common(): print(f'  {n:7d}  {k:75s} e.g. {ex[k]}')
    seen=set(x for k in c for x in k.split(' + '))
    for n in named:
        if n not in seen: print('  NEVER REACHED:',n)

# ---------- T1. forms: P package, F far alone, D dictionary alone; rivals n(othing) r(andom) f(alse)
def T1(P,F,D,PS,near):
    """P,F,D = dict rival->state ; 'best' = the rival of the three that is best by point value: given separately"""
    v=set()
    beat=lambda X: all(X[k]=='U' for k in 'nrf')
    second=beat(F) or PS=='U'
    if beat(P) and second: v.add('PASS')
    if beat(P) and not second: v.add('OPEN PASS')
    if not beat(P) and near=='U' and all(X['best']=='B' for X in (P,F,D)): v.add('STOP')
    return v
rows=[]
# 'best' is one of the three rivals; state against best is the state against that rival. Enumerate which one is best.
for b in 'nrf':
  for p in itertools.product(S,repeat=3):
    for f in itertools.product(S,repeat=3):
      for d in S:                                   # dictionary alone: only against best matters
        for PS in S:
          for near in 'UBM':
            P=dict(zip('nrf',p)); P['best']=P[b]; F=dict(zip('nrf',f)); F['best']=F[b]; D={'best':d}
            v=T1(P,F,D,PS,near); 
            if not v:
                fb=all(F[k]=='U' for k in 'nrf'); pb=all(P[k]=='U' for k in 'nrf')
                if fb and not pb: v={'(undecided though the far relative ALONE beats all three)'}
                elif d=='U' and not pb: v={'(undecided though the dictionary ALONE beats the best of three)'}
            rows.append(((b,p,f,d,PS,near),v))
tally('T1',rows,['PASS','OPEN PASS','STOP'])

# ---------- T2: states: reading-chance whole interval >=20 (y/n); E: '+','-','0'; address>50 whole (y/n); a hand-made beats address (y/n)
rows=[]
for r,E,a50,hm in itertools.product('yn','+-0','yn','yn'):
    v=set()
    if r=='n': v.add('NO VERDICT')
    if r=='y' and E=='-': v.add('PASS')
    if r=='y' and E=='+' and a50=='y' and hm=='n': v.add('STOP')
    if not v and E=='+' and hm=='y': v={'(undecided though E above 0 and a hand-made address wins)'}
    if not v and E=='+' and a50=='n': v={'(undecided though E above 0: address finds half or less)'}
    rows.append(((r,E,a50,hm),v))
tally('T2',rows,['PASS','STOP','NO VERDICT'])

# ---------- T3: finding: A against A0,T(address of T2),C,H(hand-made, worst case=one code); A+ against A0,A,W ; A0>80 ; solving A against nothing
rows=[]
for A0,T,C,H,Ap0,ApA,ApW,a80,sol in itertools.product(S,S,S,S,S,S,S,'yn',S):
    v=set(); allb=all(x=='U' for x in (A0,T,C,H))
    if allb and sol=='U': v.add('PASS')
    if allb and sol!='U': v.add('MAP WITHOUT SHOWN USE')
    if Ap0=='U' and ApA=='U' and ApW=='U' and A0=='B': v.add('STOP demands fail')
    if A0=='U' and C=='B': v.add('STOP any second training')
    if A0=='U' and T=='B': v.add('STOP ready-made')
    if A0=='U' and H=='B': v.add('STOP learning unnecessary')
    if A0!='U' and Ap0!='U': v.add('ORDINARY ENOUGH' if a80=='y' else 'NO VERDICT')
    if len(v)>1 and all(x.startswith('STOP') for x in v): v={'several STOPs (all named, allowed)'}
    rows.append(((A0,T,C,H,Ap0,ApA,ApW,a80,sol),v))
tally('T3',rows,['PASS','MAP WITHOUT SHOWN USE','STOP demands fail','STOP any second training','STOP ready-made','STOP learning unnecessary','ORDINARY ENOUGH','NO VERDICT'])

# ---------- T4. Each share is an interval; states with sizes:  U5 = above 0, upper end under 5 ; U = above 0, upper end 5 or more ; B ; M
# follows (this), control follows, still-share, holds-share ; the same three with the word address emptied (e1,e2,e3)
T=('U5','U','B','M')
above=lambda x: x in('U5','U'); under5=lambda x: x in('U5','B')
for reading in ('"ends under 5" = upper end under 5, may lie above 0','"ends under 5" = defined words "below 5"'):
    u=under5 if reading.startswith('"ends under 5" = upper') else (lambda x:x=='B')
    rows=[]
    for f,ctl,s,h,e1,e2,e3 in itertools.product(T,'yn',T,T,T,T,T):
        v=set()
        fol=above(f)
        if not fol and ctl=='n': v.add('NO VERDICT')
        if fol and u(s) and above(h): v.add('PASS')
        if fol and u(s) and h=='B': v.add('LABEL TRAVELS')
        idle_on=(not fol) and (not above(h)) and u(f) and u(s) and u(h)
        if idle_on and u(e1) and u(e2) and u(e3) and not above(e1): v.add('STOP idle')
        if idle_on and above(e1): v.add('SPARE')
        if not v and fol and s=='U': v={'(undecided though it follows and is clearly NOT still)'}
        if not v and not fol and above(h): v={'(undecided: holds without following)'}
        rows.append(((f,ctl,s,h,e1,e2,e3),v))
    tally('T4, reading '+reading,rows,['PASS','LABEL TRAVELS','STOP idle','SPARE','NO VERDICT'])

# ---------- T5 first part: both against a,b,aw,bw,nothing ; best = one of them ; near beats random
rows=[]
for b in range(5):
    for x in itertools.product(S,repeat=5):
        for near in 'yn':
            v=set()
            if all(k=='U' for k in x): v.add('HELPS')
            if not all(k=='U' for k in x) and x[b]=='B' and near=='y': v.add('STOP')
            rows.append(((b,x,near),v))
tally('T5 first part',rows,['HELPS','STOP'])
# ---------- T5 second part: finding against ordinary, hand-made, most common ; solving against nothing
rows=[]
for o,h,m,sol in itertools.product(S,repeat=4):
    v=set(); allb=o==h==m=='U'
    if allb and sol=='U': v.add('PASS')
    if not (allb and sol=='U') and 'B' in (o,h,m): v.add('STOP')
    if not v and allb: v={'(undecided: all beaten in finding, no gain shown in solving; T3 has a name for this, T5 not)'}
    rows.append(((o,h,m,sol),v))
tally('T5 second part',rows,['PASS','STOP'])

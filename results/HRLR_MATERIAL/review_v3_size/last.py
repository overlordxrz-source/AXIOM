import numpy as np
from t1 import sim
from t45 import g
from t3c import go,T
print('=== LAST')
print('a. full simulation, 120 kinds x 8 x 4 answers, spread 10: ',{(mo,L):tuple(round(float(x),2) for x in sim(120,8,L,.10,mo,S=700,tries=4)[:2]) for mo in('same','wider') for L in(0,.05,.07)},'(pass, stop)')
print('b. T5 first part without picking, spread 10, two arms disagree on 30%: '+' ; '.join(f'{K} x {m}: lead 6.5 pass %.2f, lead 13 pass %.2f, useless stopped %.2f'%(g(K,m,.065,sk=.10,dis=.30)[0],g(K,m,.13,sk=.10,dis=.30)[0],g(K,m,0,sk=.10,dis=.30)[1]) for K,m in((60,8),(120,8),(160,8))))
print('c. T3 fields as given, starts vary 15, 8 fields in turn, 200 kinds x 8:',' ; '.join(f'{R} starts: pass at 10 %.2f, stop when useless %.2f'%(go([.10,0,0,0,0,0,.25],T,200,8,.15,.10,.30,R,8,True)[0],go([0]*6+[.2],T,200,8,.15,.10,.30,R,8,True)[1]) for R in(5,10,20)))
print('d. COST. Speeds ASSUMED, nothing run: writing 60 tokens/s (ceiling = memory speed 153 GB/s over 2.35 GB model file = %.0f), reading 1,500 tokens/s; an answer 300 (short) to 2,000 tokens (model that thinks aloud)'%(153/2.35))
h=lambda n:f'{n:,} answers, {n*300/60/3600:.0f} to {n*2000/60/3600:.0f} h'
for name,n in(('pilot 5 arms x 100',500),('ceiling test 4 arms x 120 x 8',3840),('ceiling test 4 arms x 100 x 8 x 4',12800),('T1 9 arms x 960 x 1',8640),('T1 9 arms x 960 x 4',34560),('T5 first part, 8 answers x 960, no picking',7680),('T5 picking when 1 in 10 needs both (320 picked)',187000)): print('   ',name,':',h(n))
for q in(200,600): print(f'    T2 {q} questions x 150 candidates = {q*150:,} readings of 600 tokens: {q*150*600/1500/3600:.0f} h')
for a,F in((4,8),(7,8),(4,1),(7,1)): print(f'    T3 {a} trained arms x {F} fields in turn x 5 starts = {a*F*5} trainings (+ {a*6} for tuning, 6 settings each): {(a*F*5+a*6)*10/60:.0f} to {a*F*5+a*6} h at 10 to 60 minutes each')
print('    T4 2 arms (address, method name only) x 5 starts = 10 trainings of the 3B solver at 4 to 8 h: 40 to 80 h')

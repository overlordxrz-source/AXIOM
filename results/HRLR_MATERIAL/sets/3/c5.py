from lib import *; t0=time.time()
WS=[('agent1',W1,.10),('agent2',W2,.10),('old split',WO,.10),('kind D.8 T0 spread5',dict(D=.8,T=0.,su=0.),.05),('harsh D.3 T.3 spread20',dict(D=.3,T=.3,su=0.),.20)]
print('## kinds needed, by world (my program, bell-curve step)')
for P in(1,2):
    for A in(1,4):
        for n,w,s in WS: print(f'{P} per kind, {A} answers, {n:24s}',{c:need(c,P,A,w,s=s,R=6000) for c in 'ABCDEF'},f'[{time.time()-t0:.0f}s]',flush=True)

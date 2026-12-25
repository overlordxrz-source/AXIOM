from lib import *; t0=time.time()
WS=dict(agent1=W1,agent2=W2,old=WO)
print('## ONE problem per kind, EXACTLY 450 kinds, right/wrong answers, 3000 runs: pass/open/stop/undecided in %')
for A in(4,1):
    for c in 'ABCDEF':
        print(f'{A} answers {c}: '+' | '.join(f'{n} '+'/'.join(f'{100*x:.0f}' for x in direct([11,A,ord(c),j],3000,450,c,1,A,w)) for j,(n,w) in enumerate(WS.items())),f'[{time.time()-t0:.0f}s]',flush=True)

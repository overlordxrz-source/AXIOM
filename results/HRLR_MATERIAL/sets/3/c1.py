from lib import *; import json,re
t0=time.time()
# 1 all 48 ratios from the agents' own files
g1={k:v['K'] for n in(1,2,4,8) for m in(1,4) for k,v in json.load(open(f'../1/main_{n}_{m}.json')).items()}
g2={f"{r['case']}{r['P']}{r['R']}":r['K'] for n in(1,2,4,8) for m in(1,4) for r in json.load(open(f'../2/final_{n}_{m}.json'))}
q=sorted((g1[k]/g2[k],k) for k in g1); print('48 cells, agent1/agent2: smallest',q[0],'largest',q[-1],'over 1.25:',sum(x>1.25 for x,_ in q))
for m in(1,4): print('answers',m,{n:(round(min(g1[c+f'{n}{m}']/g2[c+f'{n}{m}'] for c in 'ABCDEF'),2),round(max(g1[c+f'{n}{m}']/g2[c+f'{n}{m}'] for c in 'ABCDEF'),2)) for n in(1,2,4,8)})
# 2 controls of my program
print('nulls, K=100, P=1,A=1: verdicts',direct(1,4000,100,(0,)*8,1,1,W1)); print('package +40, unpaired 0:',direct(2,1000,150,(0,0,0,0,40,0,0,10),1,1,W1),' near +40 only:',direct(3,1000,1500,(0,0,0,0,0,0,0,40),1,1,W1))
# 3 right/wrong at each agent's number in its own world and in the other's
for c,P,A in(('A',1,1),('B',1,4),('C',1,4),('E',1,1),('F',1,4),('C',8,4),('E',2,4)):
    k=f'{c}{P}{A}'; i=V4.index(want(c)); print(k,'K1',g1[k],'in world1 %.3f world2 %.3f'%tuple(direct([5,j],3000,g1[k],c,P,A,w)[i] for j,w in enumerate((W1,W2))),'| K2',g2[k],'in world1 %.3f world2 %.3f'%tuple(direct([6,j],3000,g2[k],c,P,A,w)[i] for j,w in enumerate((W1,W2))),'[%.0fs]'%(time.time()-t0),flush=True)

import json,sys,os; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_c/layer'); import numpy as np
W='/Users/overlord/Projects/AXIOM/results/LAYER1/worlds/'
for f in('calibration','fresh'):
    R=json.load(open(W+f+'.json'))
    for k in dict.fromkeys((r['world'],r['strength']) for r in R):
        Q=[r for r in R if (r['world'],r['strength'])==k]; p=lambda r:max(r['pu'],r['pd'])<=.05
        print(f,k,len(Q),'signs+margin',sum(p(r) and r['gain']>.035 for r in Q),'| +kind',sum(p(r) and r['gain']>.035 and r['kind']<=.05 for r in Q),'| kind alone <=.05',sum(r['kind']<=.05 for r in Q),'| gain sd %.4f'%np.std([r['gain'] for r in Q]))
import layer2 as M
for y in ([.005]*9+[.35],[.001]*9+[.4]): y=np.repeat(y,8); g=np.repeat(np.arange(10),8); print('one part carries the margin: gains by part',y[::8],'mean %.3f'%y.mean(),'sign p %.4f'%M.flip(y,g),'| against margin (y-.035) p %.3f'%M.flip(y-.035,g))

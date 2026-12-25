from lib import *; t0=time.time()
print('right/wrong, 4000 runs, at K and .93K: wanted verdict')
for c,P,A,W,K in(('A',1,4,WO,341),('B',1,4,WO,628),('C',1,4,WO,1152),('E',1,4,WO,389),('F',1,4,WO,549),('B',2,4,WO,331),('F',2,4,WO,295),('B',1,1,WO,1234),('E',2,1,W1,419)):
    i=V4.index(want(c)); a,b=direct([21,K],4000,K,c,P,A,W),direct([22,K],4000,int(.93*K),c,P,A,W); print(c,P,A,K,'%.3f'%a[i],'%.3f'%b[i],'false stop %.3f'%a[2] if i==0 else '',f'[{time.time()-t0:.0f}s]',flush=True)
print('texts to write or find for B, 4 answers (problem, far, near, false, dictionary)')
for w,own,mid,al in(('own texts',(492,268,156,101),None,None),):
    for P,K in zip((1,2,4,8),own): print(P,'per kind, every text its own:',K,'kinds',K*P,'problems',K*P*5,'pieces')
for P,lo,hi in((2,294,323),(4,199,241),(8,149,200)): print(P,'per kind, far/near/false once per kind, dictionary per problem:',lo,hi,'kinds; pieces',lo*(3+2*P),hi*(3+2*P))

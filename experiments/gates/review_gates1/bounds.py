# upper bound for ANY method without memory (adaptive too), at most T tests on each problem: even if told which readings count, J informative readings leave 2^(10-J) equal answers,
# T proposals succeed with chance <= T*2^J/1024, and E 2^J <= (1+T/1000)^10 (hypergeometric at most binomial)
for T in (11,66): print('cap',T,'per problem: any memoryless method <=',f'{T*(1+T/1000)**10/1024:.2%}','| any order of answers',f'{T/1024:.2%}')
tot=26332; print('pooled total',tot,'over 400 problems: plain order, guess until solved, solves about',round(tot/512.5,1),'of 400; learner 400')
print('discrete logs: most look-ups',(1000002-1)//100000+1,'| payback after about',round(100000/(1001+500-5.5)),'problems')
import numpy as np
A=lambda k:np.fromfile(f'out/g_{k}',dtype=np.uint8).astype(int)
from read_names import ks
D=np.array([A(k) for k in ks]);B=A(-1);print('within 4 gates: none',(B<=4).mean(),'best of 12',(D.min(0)<=4).mean())

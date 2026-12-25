from lib import *; from scipy.stats import nct; t0=time.time()
mm=lambda c,P=1,A=4,W=W1,**k:(.45+L(c),moments(c,P,A,W,**k)[1])
print('## readings of the rule, 1 problem, 4 answers, world 1')
for c in 'EF': m=mm(c); print(c,'below 5 against the best in this run',need(c,1,4,W1,mom=m),'| against all three',need(c,1,4,W1,mom=m,rk=dict(best='all')))
print('## controls not zero (order: nothing random false far package unpaired dictionary near)')
for n,c,w in(('B as in the sheet',(0,0,0,3,7,3,3,10),'pass'),('B, every text +2 more (random, false +2 too)',(0,2,2,5,9,5,5,12),'pass'),('B, random and false +2, rest unchanged',(0,2,2,3,7,3,3,10),'pass'),
  ('E as in the sheet',(0,0,0,0,0,0,0,10),'stop'),('E, every text +2',(0,2,2,2,2,2,2,12),'stop'),('E, only random and false +2',(0,2,2,0,0,0,0,10),'stop'),('A, unpaired 0',(0,0,0,3,7,0,3,10),'pass'),('far alone 7, package 7, unpaired 7',(0,0,0,7,7,7,3,10),'pass')):
    print(f'{n:48s}',need(c,1,4,W1,w=w,mom=mm(c)),f'[{time.time()-t0:.0f}s]',flush=True)
print('## the near relative: how many kinds does "near beats random" need ALONE, 80 / 95%? and E, F if that were certain')
S=mm('E')[1]; sd=(S[7,7]+S[1,1]-2*S[7,1])**.5
def alone(l,p):
    K=10
    while 1-nct.cdf(T_.ppf(.975,K-1),K-1,l/sd*K**.5)<p: K+=1
    return K
print('sd near-random %.1f points'%(100*sd),{f'+{int(100*l)}':(alone(l,.8),alone(l,.95)) for l in(.10,.07,.05)},'| stop number if near is certain (+40):',need((0,0,0,0,0,0,0,40),1,4,W1,w='stop',mom=mm((0,0,0,0,0,0,0,40))))

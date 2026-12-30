import numpy as np, math
from scipy.integrate import quad
kt=lambda d:(1+d)/2*math.log1p(d)+((1-d)/2*math.log1p(-d) if d<1 else 0)
def kl(p,p0):return sum(a*math.log(a/b) for a,b in zip(p,p0) if a>0)
def lim(rel,cut=0.,br=.5):  # average over d uniform on (-1,1), by symmetry d>0 of sign relations / even relations
    g=lambda d:kl(rel(d),rel(0.))/kt(d);return quad(g,max(cut,1e-9),br,limit=400)[0]+quad(g,br,1,limit=400)[0]
S=lambda g:(lambda d:((1+g(d))/2,(1-g(d))/2))
print('predicted limits, tries saved, stop when you like: int f KL(rel d||0)/KL(try d||0)')
for nm,r in (('free try',S(lambda d:d)),('k=3/4',S(lambda d:.5*d**.75)),('k=1',S(lambda d:.5*d)),('k=2',S(lambda d:d*d)),('leader .9 only if far',S(lambda d:.8*(d>.5))),('even d^2',S(lambda d:d*d)),('size noisy',lambda d:(.9,.1) if d>.5 else (.1,.9))):print(nm,round(lim(r),4))
print('predicted limits, n chosen per answer: 1-sum sqrt(P(r)p(r|0)): exact size %.4f, noisy size %.4f, even d^2 %.4f; f=N(0,1), |d|>1: %.4f'%(1-math.sqrt(.5),1-math.sqrt(.05)-math.sqrt(.45),1-math.sqrt(2/3*.5)-math.sqrt(1/3*.5),1-math.sqrt(math.erf(1/math.sqrt(2)))))

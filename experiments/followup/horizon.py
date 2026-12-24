"""ChatGPT's claim: from 240 problems on, its strategy is within about 2.165e-7 of the best. Own backward induction (floating point) and own exact run of the strategy. python experiments/followup/horizon.py T"""
import sys, math, numpy as np
from fractions import Fraction as F
T=int(sys.argv[1])
def best(T):
    n=T+1; i=np.arange(n)[:,None,None]; j=np.arange(n)[None,:,None]; k=np.arange(n)[None,None,:]
    w=1/(1+np.exp(-(math.log(6)*i+math.log(4/9)*j+math.log(4/3)*k))); V=np.zeros((n+1,)*3)
    for t in range(1,T+1):
        m=T-t+1; u=w[:m,:m,:m]; base=.4+.2*u; hb=.1+.5*u; hc=.25*(1-u)
        N=np.minimum(np.minimum(base-.4+V[:m,:m,:m],base-hb+hb*V[1:m+1,:m,:m]+(1-hb)*V[:m,1:m+1,:m]),base-hc+(1-hc)*V[:m,:m,1:m+1]); V=np.zeros((m+1,)*3); V[:m,:m,:m]=N
    return V[0,0,0]
def policy(T):
    live={(0,0,0):(F(1,2),F(1,2))}; loss=F(0)
    for _ in range(T):
        new={}
        for (i,j,k),(x,y) in live.items():
            if 3*y>=x: loss+=x*F(3,10); B=(((i+1,j,k),x/10,y*F(3,5)),((i,j+1,k),x*F(9,10),y*F(2,5)))
            else: loss+=x*F(3,20)+y*F(3,5); B=(((i,j,k+1),x*F(3,4),y),)
            for s,a,b in B: p,q=new.get(s,(0,0)); new[s]=(p+a,q+b)
        live=new
    A=sum(math.sqrt(x*y) for x,y in live.values()); X=float(sum(x for x,_ in live.values())); r=max(math.sqrt(.06)+.6,math.sqrt(.75))
    return loss, .6*X+.3*math.sqrt(3)*A/(1-r)
b=best(T); p,tail=policy(T); print(T,'problems: best possible',f'{b:.12f}','| strategy',f'{float(p):.12f}','| everything it can still lose later, at most',f'{tail:.2e}','| so its distance from the best, at every horizon from here on, is at most',f'{float(p)+tail-b:.4e}')

"""Random smooth cost formulas: each method = sum of 2 or 3 products of powers of 4 free sizes (log-uniform, a factor 10 to 40 each). How often does the rule say SWITCH?"""
import collections, numpy as np; from mine import *
rng=np.random.default_rng(4); N=48000; f=np.repeat(np.arange(N//90+1),90)[:N]; h=f%2==0; tot=collections.Counter(); tried=0
def side(X):
    k=rng.integers(1,4); return sum(np.exp(rng.uniform(-1,1))*np.prod(X**rng.choice([0,0,.5,1,1],4),1) for _ in range(k))
while tried<4000 and sum(v for k,v in tot.items() if not k.startswith(('ONE','TOO')))<200:
    tried+=1; X=np.exp(rng.uniform(np.log(5),np.log(5*np.exp(rng.uniform(np.log(10),np.log(40),4))),(N,4))); a,b=side(X),side(X); r=np.median(b/a); a=a*r*np.exp(rng.uniform(-1,1)); a,b=a*50,b*50
    o=judge(X,np.column_stack([a,b]),f,h,list('abcd'),B=60); tot[o['v']]+=1
    if o['v'] in('SWITCH','BORDER') : print(o['v'],o['K'],o['calls'],'room',o['room'])
print('formulas tried',tried,dict(tot))

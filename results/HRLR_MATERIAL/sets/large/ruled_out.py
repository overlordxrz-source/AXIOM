"""A look with 75 sets: how often would it say 'a large gain is ruled out'? Words: neither pass nor open pass, and for package, far and dictionary the upper end of the lead over the best of nothing, random and false (highest mean in the run) lies below X.
One problem per kind, four answers, right/wrong answers, 6,000 runs. Uses the checker's lib.py; leads as in large.py."""
from lib import *; import lib
W=(('world 1',W1),('world 2',W2),('old split',WO))
def verdicts(m,V,K,X):
    cr=T_.ppf(.975,K-1)
    def iv(a,b): d=m[:,a]-m[:,b]; h=cr*np.sqrt(np.maximum(V[:,a,a]+V[:,b,b]-2*V[:,a,b],0)/K); return d-h,d+h
    v=rule(m,V,K); B=m[:,:3].argmax(1); r=np.arange(len(m)); up=np.stack([np.stack([iv(a,b)[1] for b in(no,ra,fa)],1)[r,B] for a in(PA,FAR,DI)],1).max(1)
    return (v<=1),[(v>1)&(up<x) for x in X],up-(m[:,PA]-m[r,B])
def look(seed,R,K,c,w,s,X,near=None):
    rng=np.random.default_rng(seed); P=0; Q=np.zeros(len(X)); n=0; ps=0
    while n<R:
        Y=lib.kindmeans(rng,(1000,K),c,1,4,**w,s=s); m=Y.mean(1); D=Y-m[:,None]; V=np.einsum('rka,rkb->rab',D,D)/(K-1); a,q,_=verdicts(m,V,K,X); P+=a.sum(); ps+=(rule(m,V,K)==0).sum(); Q+=[x.sum() for x in q]; n+=1000
    return round(ps/n,3),round(P/n,3),[round(float(x)/n,3) for x in Q]
X=(.10,.15,.20)
print('K sets | true lead | world: pass | pass or open pass | gain of 10 / 15 / 20 ruled out')
for K in (60,75,100):
    for x in (0,2,5,7,10,15,20,25):
        c=(0,0,0,.4*x,x,.4*x,.4*x,max(10,x+5)); print(K,x,{n:look(7,6000,K,c,w,max(.10,x/200),X) for n,w in W},flush=True)

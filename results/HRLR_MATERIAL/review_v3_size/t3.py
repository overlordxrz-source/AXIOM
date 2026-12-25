# T3: chance to pass and to stop. All sizes in points/100. Scores of an arm in left-out field f, start s:
#  mean + arm x field (sf/sqrt2, so that a DIFFERENCE of two arms varies by sf between fields) + arm x start (ss, trained arms only)
#  + arm x kind (sk/sqrt2; 120 kinds, 8 questions each, every kind in 3 fields) + question noise (two arms disagree on `dis` of the questions; 2/3 stays the same over starts)
# design 'turn': every field left out in turn, own trainings for each (starts x fields trainings per arm); 'split': all test fields left out at once (starts trainings per arm)
import numpy as np
from math import sqrt
from scipy.stats import t
rng=np.random.default_rng(33)
def scores(mu,trained,F,sf,ss,sk,dis,design,R=5,S=4000,K=120,m=8):
    J=len(mu); z=rng.standard_normal
    M=np.zeros((F,K))
    for k in range(K):
        fs=rng.choice(F,min(3,F),replace=False)
        for i in range(m): M[fs[i%len(fs)],k]+=1
    n=M.sum(1)
    e=z((S,J,K))*sk/sqrt(2); kindf=np.einsum('sjk,fk->sjf',e,M/n[:,None])
    X=np.array(mu)[None,:,None,None]+(z((S,J,F))*sf/sqrt(2)+kindf+z((S,J,F))*np.sqrt(dis/2*2/3/n))[...,None]
    X=np.repeat(X,R,axis=3); tr=np.array(trained)[None,:,None,None]
    st=z((S,J,F,R)) if design=='turn' else np.repeat(z((S,J,1,R)),F,axis=2)
    X=X+tr*(st*ss+z((S,J,F,R))*np.sqrt(dis/2/3/n)[None,None,:,None])
    return X      # S,J,F,R
def iv(D,how):     # D: S,F,R differences
    S,F,R=D.shape; M=D.mean((1,2))
    if how=='cells': se=D.reshape(S,-1).std(1,ddof=1)/sqrt(F*R); df=F*R-1
    elif how=='fields': se=D.mean(2).std(1,ddof=1)/sqrt(F); df=F-1
    elif how=='both':
        a=D.mean(2,keepdims=True); b=D.mean(1,keepdims=True); g=D.mean((1,2),keepdims=True)
        A=R*((a-g)**2).sum((1,2))/(F-1); B=F*((b-g)**2).sum((1,2))/(R-1); E=((D-a-b+g)**2).sum((1,2))/((F-1)*(R-1))
        v=np.maximum(A+B-E,np.maximum(A,B)); se=np.sqrt(v/(F*R)); df=np.maximum(v**2/(A**2/(F-1)+B**2/(R-1)+E**2/((F-1)*(R-1))+1e-30),1)
    h=t.ppf(.975,df)*se; return M-h,M+h
if __name__=='__main__':
    pc=100
    print('CONTROL one comparison, no true lead, passes (should be .025); start spread 3 / 15, field spread 10, 8 fields')
    for des in('turn','split'):
        for ss in(.03,.15):
            X=scores([0,0],[1,1],8,.10,ss,.10,.30,des,S=20000); D=X[:,0]-X[:,1]
            print(f'  {des:5s} starts {pc*ss:2.0f}: '+' | '.join(f'{h} %.3f'%(iv(D,h)[0]>0).mean() for h in('cells','fields','both')))
    N=['A','A0','C','F1','F2','F12']; T=[1,1,1,0,0,0]
    print('FINDING. A better than EVERY rival by the stated lead. columns: lead 5 | 10 | 15 ; first against 4 rivals (A0,C,F1,F2), then against 5 (also F1+F2)')
    for des,how in(('turn','fields'),('split','both')):
        for sf in(.05,.10):
            for ss in(.03,.15):
                for F in(5,8,12,20):
                    o4=[];o5=[];o1=[]
                    for L in(.05,.10,.15):
                        X=scores([L,0,0,0,0,0],T,F,sf,ss,.10,.30,des); lo=np.array([iv(X[:,0]-X[:,j],how)[0]>0 for j in range(1,6)])
                        o1.append(lo[0].mean());o4.append(lo[:4].all(0).mean()); o5.append(lo.all(0).mean())
                    g=lambda v:' | '.join('%.2f'%x for x in v)
                    print(f'  {des:5s} fields vary {pc*sf:2.0f}, starts {pc*ss:2.0f}, {F:2d} fields: one rival {g(o1)} ;; 4 rivals {g(o4)} ;; 5 rivals {g(o5)}',flush=True)

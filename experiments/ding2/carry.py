"""CARRY (exploratory): can the inner state of one network be translated so that another finishes the job?  Four symbols, A5, read-once network, three steps.
donor's state after step i -> one affine map -> receiver's steps i+1.. -> answer; fresh questions.
copy = map fitted by least squares to the receiver's own state on the same 60,000 questions (are the two states the same thing, linearly?)
use  = map trained on the answers through the frozen receiver, 1,500 batches of 1,024 (is there ANY translation the receiver can work with?)
Donors: left (ab first), mid (bc first), raw (untrained network: control for work done by map and receiver alone), self.
python3 carry.py OUT RECEIVER ... -- DONOR ...   (names left_501, mid_501, raw_1)"""
import sys,torch; sys.path.insert(0,'experiments/ding2'); from joins import *
D='scratch/ding2/method1_review_weights/w_%s_3.pt'; off=torch.arange(4)*(N+1); T=table('a5')
def net(n):
    if n[:3]=='raw': w=[x.detach() for x in build('once',3,256,4,torch.Generator().manual_seed(int(n[4:])))[0]]
    else: w=torch.load(D%n)
    return w
def states(w,q):
    h=linear(embedding(q+off,w[0]).flatten(1),w[6]); S=[h]
    for i in range(3): h=go(w,h,i,i+1); S.append(h)
    return S
def go(w,h,i,j=3):
    for _ in range(i,j): h=h+linear(torch.relu(linear(h,w[1],w[2])),w[3],w[4])
    return h
def fit(X,Y):
    mx,my=X.mean(0),Y.mean(0); A=X-mx; C=A.T@A/len(X); M=torch.linalg.solve(C+1e-4*C.diagonal().mean()*torch.eye(len(C)),A.T@(Y-my)/len(X)).T; return M,my-M@mx
if __name__=='__main__':
    a=sys.argv[2:]; k=a.index('--'); o=open(sys.argv[1],'a')
    for R in a[:k]:
        r=net(R)
        for d in a[k+1:]:
            w=net(d); g=torch.Generator().manual_seed(9); Q,q=torch.randint(N,(60000,4),generator=g),torch.randint(N,(8000,4),generator=g); y=prod(T,q,0,4)
            with torch.no_grad(): X,Y,x=states(w,Q),states(r,Q),states(w,q); sc=lambda M,b,i:(linear(go(r,linear(x[i],M,b),i),r[5]).argmax(1)==y).float().mean().item()
            res=[]
            for i in (0,1,2):
                M,b=fit(X[i],Y[i]); c=sc(M,b,i); M,b=M.clone().requires_grad_(),b.clone().requires_grad_(); opt=torch.optim.Adam([M,b],lr=.003)
                for n in range(1500):
                    for z in opt.param_groups: z['lr']=.003*(1-n/1500)
                    p=torch.randint(N,(1024,4),generator=g)
                    with torch.no_grad(): s=states(w,p)[i]
                    L=ce(linear(go(r,linear(s,M,b),i),r[5]),prod(T,p,0,4)); opt.zero_grad(); L.backward(); opt.step()
                with torch.no_grad(): res.append('after step %d copy %.2f use %.2f'%(i,c,sc(M,b,i)))
            print('receiver',R,'| donor',d,'|',' | '.join(res),file=o,flush=True)

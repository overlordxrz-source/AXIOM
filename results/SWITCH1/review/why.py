"""Where does the knowledge at the tie come from?"""
import sys; sys.path.insert(0,'results/SWITCH1/review'); sys.argv=['x']
from own import *
R='results/SWITCH1/review/'; aT,aE=np.load(R+'alt_practice.npz'),np.load(R+'alt_test.npz'); sh=np.load(R+'share.npy')
print('A. near-copies: test files with over 30% shared pieces left out')
for p in PA: E=get(B,p); show(p,get(A,p),sub(E,sh[E['f']-1]<=.3))
print('\nB. find in tree without the deepest level (deep first can never lose there)')
def no5(D,g=lambda x:x<5): return sub(D,g(D['X'][:,0]))
T,E=get(A,'find in tree'),get(B,'find in tree')
for w in (.03,.05,.1): show(f'depth 1-4, ring to {w}',no5(T),no5(E),inner=(0,w))
for w in (.025,.05,.1): show(f'depth 1-4, depth only, {w}',no5(T),no5(E),inner=(0,w),fix=0,many=100)
m=(abs(E['d'])<=.025)&(E['d']!=0); dp=E['X'][:,0]; s=E['d']>0
print('  rule "depth 5 -> deep first, else level by level": K inner',round(K(np.where(dp[m]==5,-1,1),np.where(s[m],1,-1)),2),' K outer',round((lambda q:K(np.where(dp[q]==5,-1,1),np.where(s[q],1,-1)))((abs(E['d'])>.4)&(abs(E['d'])<=.8)),2))
print('  draws D=0 by depth',{int(i):round(float(np.mean(E['d'][dp==i]==0)),2) for i in range(1,6)})
print('\nC. smallest k with a second test charged in the split; larger inputs')
def alt(Z,a): D=get(Z,'smallest k'); c=Z['smallest k|cost']; h=c[:,list(Z['smallest k|ways']).index('heap')]; D['d']=np.log2(a['split2']/h); return D
T,E=get(A,'smallest k'),get(B,'smallest k'); T2,E2=alt(A,aT),alt(B,aE)
show('as charged',T,E); show('second test charged',T2,E2); show('second test charged, ring .05',T2,E2,inner=(0,.05)); show('second test, n at least 200',*[sub(D,D['X'][:,0]>=200) for D in (T2,E2)])
for w in (.05,.1): show(f'code only, ring to {w}',sub(T,T['F']=='code'),sub(E,E['F']=='code'),inner=(0,w))
def big(a,col): z=a['big']; return dict(X=z[:,3:],d=np.log2(z[:,col]/z[:,0]),f=a['bigfile'],F=a['bigfile'],c=z[:,0])
for col,n in ((1,'as charged'),(2,'second test charged')): show('n 400-6400, '+n,big(aT,col),big(aE,col)); show('n 400-6400, ring .05, '+n,big(aT,col),big(aE,col),inner=(0,.05))
z=aE['big']; d=np.log2(z[:,1]/z[:,0]); m=(abs(d)<=.025)&(d!=0); one=z[:,1]==z[:,3]+3; print('  large n, inner ring: n',m.sum(),'split done after one pass',round(one[m].mean(),2),'steps apart (median)',np.median(abs(z[:,1]-z[:,0])[m]),'of',np.median(z[:,0][m]))
def onepass(Z): c=Z['smallest k|cost']; return c[:,list(Z['smallest k|ways']).index('split')]==Z['smallest k|x'][:,0]+3
o,q=onepass(A),onepass(B); show('one-pass questions left out',sub(T,~o),sub(E,~q)); show('one-pass left out, ring .05',sub(T,~o),sub(E,~q),inner=(0,.05)); show('only one-pass questions',sub(T,o),sub(E,q))
print('\nD. find text without the charge per shift')
def altf(Z,a): D=get(Z,'find text'); c=Z['find text|cost']; D['d']=np.log2(a['skip2']/c[:,list(Z['find text|ways']).index('naive')]); return D
T,E=altf(A,aT),altf(B,aE); show('no charge per shift',T,E); show('same, ring .05',T,E,inner=(0,.05))
print('\nE. made-up: what else does the rule call SWITCH?')
def made(kind,n,seed):
    r=np.random.default_rng(seed); f=np.repeat(np.arange(n//8+1),8)[:n]+1; X=r.normal(size=(n,5)); d=.6*(X[:,0]+X[:,1]+X[:,2])
    if kind=='share': g=r.random(n)<.25; X[:,4]=g; d=np.where(g,-abs(d),d)               # pure balance, but in a quarter of the questions one way can never win
    if kind=='lump': g=r.random(n)<.03; X[:,4]=g; d=np.where(g,.015*r.random(n),d)       # pure balance plus 3% questions a hair apart, always the same way
    if kind=='bounded': X[:,0]=np.sign(X[:,0]); d=X[:,0]*.5+r.uniform(-.6,.6,n)          # a sum of two influences, neither outweighs... first .5, second up to .6
    if kind=='narrow': X[:,0]=np.round(X[:,0]); d=X[:,0]*1.+.3*X[:,1]+.02                # a sum; first is a whole number
    if kind=='slowborder': d=X[:,0]*np.exp(1.2*X[:,1])+.05*X[:,2]                        # one influence through zero, small rest
    return dict(X=X,d=d,f=f,F=f,c=f)
for k in ('plain','share','lump','bounded','narrow','slowborder'):
    show(k,made(k,30000,1),made(k,30000,2))

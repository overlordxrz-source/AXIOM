# T4 with made-up solvers; the blind rule in A+; condition 2 traced through all rules; more pilot numbers.
import numpy as np
R=np.random.default_rng(4)
N=600;M=4
def world():
    m=R.integers(0,M,N);r=R.integers(0,2,N);m2=(m+R.integers(1,M,N))%M
    return m,r,m2
# address = (method, order of roles); word address holds the same information in the problem's own words
def solver(kind,w,b,noise):
    wm,wr=w;bm,br=b
    if kind=='reads nothing of any address (reads the text itself)': m,r=TEXT
    elif kind=='words only': m,r=wm,wr
    elif kind=='spare': m,r=(wm,wr) if wm is not None else (bm,br)
    elif kind=='method from build address, roles from words': m,r=bm,wr if wr is not None else np.zeros(N,int)
    elif kind=='two labels: method and order of roles': m,r=bm,br
    elif kind=='build address only blurs the method in 1 of 5': m,r=np.where(R.random(N)<.2,bm,wm if wm is not None else 0),(wr if wr is not None else 0)
    m=np.zeros(N,int) if m is None else np.array(m)+0;r=np.zeros(N,int) if r is None else np.array(r)+0;e=R.random(N)<noise
    return np.where(e,R.integers(0,M,N),m),np.where(e,R.integers(0,2,N),r)
def iv(x,y):d=x.astype(float)-y;return d.mean()*100,196*d.std()/np.sqrt(N)
print('T4. 600 problems, solver changes its answer by itself in some runs (noise .10 = one run in ten answered at random)')
for noise in(0,.10):
  print(f' noise {noise:.2f}')
  for k in('reads nothing of any address (reads the text itself)','words only','spare','method from build address, roles from words','two labels: method and order of roles','build address only blurs the method in 1 of 5'):
    m,r,m2=world();TEXT=(m,r);own=((m,r),(m,r));none=(None,None)
    a=solver(k,*own,noise);re=solver(k,*own,noise)
    s1=solver(k,(m,r),(m2,r),noise);s2=solver(k,(m,r),(m,r),noise);s3=solver(k,(m,r),(m,1-r),noise);sr=solver(k,(m,r),(m,m*0+r),noise)
    ch=lambda x,y:(x[0]!=y[0])|(x[1]!=y[1])
    follow=iv(s1[0]==m2,re[0]==m2);still=iv(ch(s2,a),ch(re,a));role=iv((s3[1]==1-r)&(s3[0]==m),(re[1]==1-r)&(re[0]==m))
    e0=solver(k,none,(m,r),noise);e1=solver(k,none,(m2,r),noise);emp=iv(e1[0]==m2,e0[0]==m2)
    strict='1 follows '+('yes' if (s1[0]==m2).all() else 'in part' if follow[0]-follow[1]>0 else 'no')+', 2 "nothing changes" '+('yes' if not ch(s2,a).any() else f'no ({100*ch(s2,a).mean():.0f}% change)')
    up=lambda z:z[0]-z[1]>0;b5=lambda z:z[0]+z[1]<5
    used=up(follow) and b5(still);v='PASS method and roles' if used and up(role) else 'method label travels' if used and b5(role) else 'used, what travels undecided' if used else 'spare' if b5(follow) and b5(still) and b5(role) and up(emp) else 'idle' if b5(follow) and b5(still) and b5(role) and b5(emp) else 'undecided'
    print(f'   {k:55s} as printed: {strict:55s}| with numbers: follow {follow[0]:.0f}, still {still[0]:.0f}, roles {role[0]:.0f}, emptied {emp[0]:.0f} -> {v}')
print('The first and second solver give the same outcome "idle": a solver that reads no address at all cannot be told from an idle build address without a control address it must follow.')
print('\nA+ and the rule "fewest shared words": pool of 150 = 1 true, x random (matched in shared words), rest false (more shared words); first 10')
for x in(49,99,140): print(f'   {x} random: rule finds {min(1,10/(x+1)):.2f}, lot {10/150:.2f}: an A+ that learned only this rule leads A0 and A by {100*(10/(x+1)-10/150):.0f} points'+(' -> "the demands without pairs fail", though nothing shows that build can be learned here' if x<60 else ''))
print('\nCondition 2. Quantities that enter the printed rules of T1, T3, T4, T5: solved, found, swap results. None is a wrong acceptance.')
def supported(sysm): # sections 9/10: T1, T3, T4, T5 all pass
    T1=sysm['far']-45>4;T3=sysm['find']-40>4 and sysm['solve']-45>4;T4=sysm['swap'];T5=sysm['pair']-30>4;return T1 and T3 and T4 and T5
for wa in(0,.5,1.): print(f'   wrong acceptances {wa:.0%}, everything else good: "supported in this small form" = {supported(dict(far=55,find=80,solve=55,swap=True,pair=50,wrong=wa))}')

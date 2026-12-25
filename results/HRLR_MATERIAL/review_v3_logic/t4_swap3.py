# Which third swap tells labels from structure? step = f(method, what is asked, direction of one relation). An address holds some of these; the solver takes them from the address, the rest from the text.
import numpy as np
R=np.random.default_rng(8);N=600
m,q,o=R.integers(0,4,N),R.integers(0,2,N),R.integers(0,2,N)
def run(holds,am,aq,ao,noise=.1):
    M=am if 'm' in holds else m;Q=aq if 'q' in holds else q;O=ao if 'o' in holds else o
    e=R.random(N)<noise;return np.where(e,R.integers(0,4,N),M),np.where(e,R.integers(0,2,N),Q),np.where(e,R.integers(0,2,N),O)
def sh(a,b):d=a.astype(float)-b;return 100*d.mean(),196*d.std()/N**.5
eq=lambda x,y:(x[0]==y[0])&(x[1]==y[1])&(x[2]==y[2])
for name,h in(('nothing','') ,('the method\'s name','m'),('two labels: method and what is asked','mq'),('method and the relations','mqo')):
    m2=(m+1)%4;base=run(h,m,q,o);re=run(h,m,q,o)
    s1=run(h,m2,q,o);follow=sh(s1[0]==m2,re[0]==m2);s2=run(h,m,q,o);still=sh(~eq(s2,base),~eq(re,base))
    out=[]
    for lab,t in(('exchange all roles (address of an obeying space is unchanged)',(m,q,o)),('given and sought exchanged',(m,1-q,o)),('one relation turned round',(m,q,1-o))):
        want=t if lab[0]!='e' else (m,q,1-o)
        s=run(h,*t);hold=sh(eq(s,want),eq(re,want));up=lambda z:z[0]-z[1]>0;b5=lambda z:z[0]+z[1]<5
        ctl=h!='' ; v='pass' if up(follow) and b5(still) and up(hold) else 'label' if up(follow) and b5(still) and b5(hold) else 'no verdict / idle' if not up(follow) else 'undecided'
        out.append(f'{lab}: {hold[0]:.0f} -> {v}')
    print(f'address holds {name}: follow {follow[0]:.0f}, still {still[0]:.0f} | '+' | '.join(out))

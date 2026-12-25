"""The rules of the fourth version (ASSESSMENT.md, section 5) as programs, run over every combination of outcomes.
A difference is '+' (above 0), 'b' (not above 0, upper end under 5) or 'u' (neither). Asked: does every combination give exactly one verdict, is every verdict reachable, do pass and stop ever meet?
Second part: T1 in a small made-up model, because its pass now needs one comparison more than the size reviewer computed."""
import itertools as it, collections, sys
import numpy as np
ST='+bu'
def T1(pn,pr,pf,fn,fr,ff,dn,dr,df,ps,nr):
    V=[]; first=pn==pr==pf=='+'; far=fn==fr==ff=='+'
    if first and (far or ps=='+'): V.append('pass')
    if first and not(far or ps=='+'): V.append('open pass')
    if not first and nr=='+' and all('b' in t for t in((pn,pr,pf),(fn,fr,ff),(dn,dr,df))): V.append('stop')
    return V
def T2(strong,E,half,hand):
    if not strong: return ['no verdict']
    return (['pass'] if E=='-' else [])+(['stop'] if E=='+' and half and not hand else [])
def T3(a0,r,c,f,p0,pa,pw,high,n):
    V=[]; allb=a0==r==c==f=='+'
    if allb: V.append('pass' if n=='+' else 'map without shown use')
    s=[]
    if p0==pa==pw=='+' and a0=='b': s.append('demands fail')
    if a0=='+' and c=='b': s.append('any second training')
    if a0=='+' and r=='b': s.append('ready-made address')
    if a0=='+' and f=='b': s.append('learning unnecessary')
    if s: V.append('stop: '+' & '.join(s))
    if a0!='+' and p0!='+': V.append('ordinary training is enough' if high else 'no verdict')
    return V
def T4(c,f,still,h,e):
    if c!='+' and f!='+': return ['no verdict']
    V=[]
    if f=='+' and still and h=='+': V.append('pass')
    if f=='+' and still and h=='b': V.append('a method label travels')
    if f==h=='b' and still and e=='b': V.append('stop: idle')
    if f==h=='b' and still and e=='+': V.append('spare')
    return V
def T5a(*x):
    R,near=x[:5],x[5]; return (['helps'] if all(t=='+' for t in R) else [])+(['stop'] if 'b' in R and near=='+' else [])
def T5b(*x):
    R,n=x[:-1],x[-1]; return (['pass'] if all(t=='+' for t in R) and n=='+' else [])+(['stop'] if 'b' in R else [])
TF=(True,False)
for name,f,G in (('T1',T1,[ST]*11),('T2',T2,[TF,'-+u',TF,TF]),('T3',T3,[ST]*7+[TF,ST]),('T4',T4,[ST,ST,TF,ST,ST]),('T5 first part',T5a,[ST]*6),('T5 second part',T5b,[ST]*6)):
    c=collections.Counter(); two=0
    for x in it.product(*G):
        v=f(*x); two+=len(v)>1; c[' + '.join(v) or 'undecided']+=1
    print(f'{name}: {sum(c.values())} outcomes, with two verdicts at once {two}'); [print(f'    {k}: {n}') for k,n in c.most_common()]
# control: the third version of T1 must show its known fault (a pass although only the extra text helps)
rng=np.random.default_rng(11)
def model(lead,far,shuf,dic,near,K=120,m=8,answers=4,spread=10,R=400):
    """arms: nothing, random, false, package, far alone, shuffled package, dictionary alone, near; leads in points over nothing; kinds differ in every arm so that a difference spreads by `spread`"""
    L=np.array([0,0,0,lead,far,shuf,dic,near])/100; out=collections.Counter()
    B=rng.beta(.9,1.1,200000)+rng.normal(0,(.15**2+(spread/100)**2/2)**.5,200000); base=np.clip(B,0,1).mean()   # chances are cut off at 0 and 1, which shrinks a lead; so the lead put in is raised until the lead that arrives is the stated one
    grid=np.linspace(0,.4,81); real=[np.clip(B+g,0,1).mean()-base for g in grid]; L=np.interp(L,real,grid)
    for _ in range(R):
        b=rng.beta(.9,1.1,(K,m,1)); k=rng.normal(0,spread/100/2**.5,(K,1,8)); e=rng.normal(0,.15,(K,m,8)); p=np.clip(b+L+k+e,0,1); y=rng.binomial(answers,p).mean(1)/answers*100
        def s(i,j):
            d=y[:,i]-y[:,j]; w=1.98*d.std(ddof=1)/K**.5; return '+' if d.mean()-w>0 else 'b' if d.mean()+w<5 else 'u'
        v=T1(*[s(i,j) for i in(3,4,6) for j in(0,1,2)],s(3,5),s(7,1)); out[(v or ['undecided'])[0]]+=1; out['third version would pass']+=all(s(3,j)=='+' for j in(0,1,2))
    return {a:f'{n/R:.0%}' for a,n in out.items()}
print('T1 in a made-up model, 120 kinds x 8 problems, kinds differ by 10 points')
for t,a in (('package leads by 5, far alone by 2, shuffled 0; four answers',dict(lead=5,far=2,shuf=0,dic=2,near=10)),('the same, one answer',dict(lead=5,far=2,shuf=0,dic=2,near=10,answers=1)),('package leads by 10, far alone by 5; four answers',dict(lead=10,far=5,shuf=0,dic=5,near=12)),('all useless, near relative helps by 10; four answers',dict(lead=0,far=0,shuf=0,dic=0,near=10)),('only extra text helps: package and shuffled one lead by 12',dict(lead=12,far=0,shuf=12,dic=12,near=12))): print('   ',t,'->',model(**a))

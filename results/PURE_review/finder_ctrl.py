"""The author's finder rule on (1) the 8 worlds from the texts, (2) a control without any link: each button a random permutation of the 361 places. How often does a button with no kept mixture pass 'three changes point the same way'?"""
import glob,random,os
from solve import parse,R
r=random.Random(3);p=19
def rule(T,n=3):
    D=[];looks=0
    while len(D)<n:
        s=(r.randrange(p),r.randrange(p));u=T[s];looks+=1;da,db=(u[0]-s[0])%p,(u[1]-s[1])%p
        if da or db: D.append(-da*pow(db,-1,p)%p if db else None)
    return len(set(D))==1,looks
pl=[(a,b) for a in range(p) for b in range(p)]
W={}
for f in sorted(glob.glob(R+'PURE1/texts/*.txt')):
    q=parse(f);W[(q['start'],q['goal'])]=q
ok=n=L=0
for q in W.values():
    for _ in range(200):
        x=[rule(q['T'][c]) for c in 'ABCD'];ok+=all(a for a,_ in x);L+=sum(b for _,b in x);n+=1
print('worlds',len(W),'passes',ok,'of',n,'mean look-ups',L/n)
for m in (3,4,5):
    h=0
    for _ in range(4000):
        im=pl[:];r.shuffle(im);h+=rule(dict(zip(pl,im)),m)[0]
    print('random button, no link:',m,'changes, passes',h,'of 4000')

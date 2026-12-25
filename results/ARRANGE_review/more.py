"""power of the final 40 lists; is-sorted with 0; transcription of the four missed loops; finite tables; pattern choice; cost"""
import sys,random,itertools,re; sys.argv=['x','../ARRANGE/arm0.txt']
from check_rules import *
R=random.Random(7)
print('A. transcription of the loops not found, against plain definitions, all lists up to 7 items')
def lastbest_mtsp(x):  # start of the shortest best tail: position after the last place where the running tail sum is 0
    s=pre(x); b=0
    for i in range(1,len(s)):
        if s[i]<=min(s[:i+1]): b=i
    return b
DD={'mss':lambda x:{'b':max(sum(x[i:j]) for i in range(len(x)+1) for j in range(i,len(x)+1))},'mts-p':lambda x:{'p':lastbest_mtsp(x),'t':max(sum(x[i:]) for i in range(len(x)+1))},
'mps-p':lambda x:{'q':pre(x).index(max(pre(x)))},'max-block-1':lambda x:{'b':max(map(len,re.findall('1*',''.join(map(str,x)))))}}
def lr(n,xs):
    M,_,vs=loops[n]; v={a:i for a,i,_ in vs}
    for x in xs: env=dict(v); env['x']=x; v={a:ev(e,env,M) for a,_,e in vs}
    return v
for n in DD:
    it=[i[0] for i in loops[n][1]]; bad=tot=0
    for k in range(1,8):
        for p in itertools.product(it,repeat=k): tot+=1; t=lr(n,p); d=DD[n](list(p)); bad+=any(t[a]!=z for a,z in d.items())
    print('  ',n,'wrong',bad,'of',tot)
print('B. the program\'s 40 long lists: how many have an answer other than the most common one; how many a lazy rule gets right (take the right piece whole)')
def biglists(it):
    L=[]
    for n in(1000,4096):
        for k in range(20):
            x=[R.choice(it) for _ in range(n)]
            if k%4==1: x=[R.choice(it) if R.randrange(20)==0 else it[0] for _ in range(n)]
            if k%4==2: x=[R.choice(it) if R.randrange(20)==0 else it[-1] for _ in range(n)]
            if k%4==3: x=[it[0] if (i<n//2)==(k%8<4) else it[-1] for i in range(n)]
            L.append(x)
    return L
ANS={'2nd-min':'s','mps':'p','is-sorted':'o','dropwhile':'p','balanced':'o','0*1*':'o','count-1s':'c','line-sight':'v','0after1':'r','poly':'p','atoi':'v'}
for n in found:
    a=ANS.get(n,loops[n][2][0][0]); L=biglists(loops[n][1]); A=[run(n,x)[a] for x in L]; from collections import Counter; c=Counter(A)
    half=[run(n,x[len(x)//2:])[a] for x in L]
    print('   %-11s answer %s: most common %s on %d of 40; right half alone gives the answer on %d of 40'%(n,a,c.most_common(1)[0][0],c.most_common(1)[0][1],sum(h==z for h,z in zip(half,A))))
print('C. is-sorted, items 0,1,2: all pairs of non-empty pieces up to 4 items')
P=[[(i,) for i in p] for k in range(1,5) for p in itertools.product((0,1,2),repeat=k)]; S=[run('is-sorted',p) for p in P]; bad=sum(join('is-sorted',a,b)['o']!=run('is-sorted',p+q)['o'] for a,p in zip(S,P) for b,q in zip(S,P)); print('   wrong',bad,'of',len(P)**2)

"""Own check of sections B (bill of the late listing) and D (one-helper table, mean number of tries).  python3 bd.py"""
import re,itertools as it,random
from fractions import Fraction as F
def arm(p):
    r={}
    for l in open('results/ARRANGE/'+p):
        c=[x.strip() for x in l.split('|')]
        if len(c)>4: r[c[0]]=(c[1],int(round(10*float(re.search(r'bill ([\d.]+)M',l)[1]))),[x for x in c if 'effects' in x or 'enough' in x][0], re.search(r'enough sets (\d+)( \(none needed\))?, tried (\d+)',l).groups())
    return r
a,b,c=arm('arm0.txt'),arm('arm1.txt'),arm('after/late_listing.txt'); ctl=['cube','sumsquared','quad','maxmod']; L=[k for k in a if k not in ctl]
print('loops',len(L),'| same decision',sum(a[k][0]==c[k][0] for k in L),'| same number of sets tried',sum(a[k][3]==c[k][3] for k in L))
x,y=sum(a[k][1] for k in L),sum(c[k][1] for k in L); print('sum of the bills %.1f -> %.1f million | saved %.4f%%'%(x/10,y/10,100*(1-y/x)))
h=len(L)*.5; print('rounding of the printed bills (.05M each, worst case): saved between %.3f%% and %.3f%%'%(100*(1-(y+h)/(x-h)),100*(1-(y-h)/(x+h))))
s=[k for k in L if a[k][0]=='FOUND' and b[k][0]!='FOUND']; print('found only with a companion',len(s),s,'| bill %.1f -> %.1f'%(sum(a[k][1] for k in s)/10,sum(c[k][1] for k in s)/10))
e=[k for k in L if a[k][0]=='FOUND' and k not in s]; m=[k for k in L if a[k][0]!='FOUND']
for n,g in(('found without',e),('missed',m)): u,v=sum(a[k][1] for k in g),sum(c[k][1] for k in g); print(n,len(g),'bill %.1f -> %.1f saved %.1f%%'%(u/10,v/10,100*(1-u and 1-v/u)))
print('without hamming, saved %.1f%%'%(100*(1-(y-c['hamming'][1])/(x-a['hamming'][1]))))
# D: the table
n=290; allp=n*(n-1)//2; loops=[(i,frozenset((0,i+1))) for i in range(20) for _ in range(10)]; sol={i:{p} for i,p in loops}
print('\npairs of 290:',allp,'| loops',len(loops),'types',len(sol),'| helpers used',len({h for _,p in loops for h in p}))
print('two types share a pair:',any(sol[i]&sol[j] for i,j in it.combinations(sol,2)),'| two types share a helper:',all(set().union(*sol[i])&set().union(*sol[j]) for i,j in it.combinations(sol,2)),'(all of them)')
print('chance of a random pair, each loop: 1/%d = %.6f%% | smallest set of helpers touching a valid pair of every loop: %d (helper 0)'%(allp,100/allp,1 if all(0 in p for _,p in loops) else -1))
print('share rescued needs the number of unsolved loops u: 200/(200+u) at least 10%% as long as u <= %d'%(1800))
# D: mean tries
def withr(k,M): return F(M,k)
def without(k,M): return F(M+1,k+1)
random.seed(1); M=290; bad=bad2=bad3=0
for _ in range(2000):
    ks=[random.randint(1,M) if random.random()<.5 else random.randint(1,30) for _ in range(random.randint(1,30))]; pb=F(sum(ks),M*len(ks)); w=sum(withr(k,M) for k in ks)/len(ks); o=sum(without(k,M) for k in ks)/len(ks)
    bad+=w<1/pb; bad2+=o<1/pb; bad3+=o<F(M+1)/(M*pb+1)
print('\n2,000 random lists of loops: mean tries below 1/mean chance: with putting back',bad,'| without putting back',bad2,'| without putting back, below (M+1)/(M*mean chance+1):',bad3)
p=F(39,1000); print('mean chance .039, 290 companions: 1/p = %.1f (with putting back, lower bound) | without putting back lower bound %.1f'%(1/p,F(291)/(290*p+1)))
# brute force of (M+1)/(k+1)
for M,k in((6,1),(6,2),(7,3)):
    t=[min(q) +1 for q in it.combinations(range(M),k)]; print('check M',M,'k',k,F(sum(t),len(t)),F(M+1,k+1))

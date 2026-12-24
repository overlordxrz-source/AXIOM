import glob
from scipy.stats import fisher_exact as F
D={};n=0
for f in sorted(glob.glob('/Users/overlord/Projects/AXIOM/results/DING2/method1/s*.txt')):
    for l in open(f):
        t=l.replace('|',' ').split(); n+=1   # once-left loops 3 updates 30000 501 step 1 right 1.000 ab read x used y ...
        assert t[4]=='30000'; k=(t[0][5:],int(t[2]),int(t[5])); st=int(t[7]); d=D.setdefault(k,{'r':float(t[9])}); assert d['r']==float(t[9])
        d[st]={t[i]:(float(t[i+2]),float(t[i+4])) for i in range(10,35,5)}
print(n,'lines',len(D),'nets')
fj={}
for w in('left','mid'):
  for L in(3,2):
    print('==',w,L)
    for s in range(501,513):
        d=D[w,L,s]; F1='none'
        for i in range(L+1):
            z=[p for p in('ab','bc','cd') if d[i][p][1]>=.5]
            if z: F1='+'.join(z)+'@%d'%i; break
        fj[w,L,s]=(d['r']>=.95,F1); print(s,d['r'],F1,' '.join('s%d:'%i+','.join('%s %.2f/%.2f'%(p,*d[i][p]) for p in d[i] if max(d[i][p])>=.1) for i in range(1,L+1)))
S={(w,L):[v[1] for k,v in fj.items() if k[:2]==(w,L) and v[0]] for w in('left','mid') for L in(3,2)}
for k,v in S.items(): print(k,len(v),sorted(v))
a=sum(x[:2]=='bc' for x in S['mid',3]); b=sum(x[:2]=='bc' for x in S['left',3]); A,B=len(S['mid',3]),len(S['left',3])
print('M1',a,A,b,B,F([[a,A-a],[b,B-b]],'greater')[1]); print('M1 all 12 vs 12',F([[a,12-a],[b,12-b]],'greater')[1])
x,y=len(S['left',2]),len(S['mid',2]); print('M2',x,y,F([[x,12-x],[y,12-y]],'greater')[1]); print('solved L3',B,A)

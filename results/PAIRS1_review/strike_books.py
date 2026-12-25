# is pooled = same minus struck, line by line?  and are the companions/pairs of loops that fell to another label right? own evaluator is in own_check
import re
def rd(z):
    L={}
    for i in (0,1):
        for l in open(f'results/PAIRS1/recount_{i}.{z}.txt'):
            if l[:2]=='L ': h,t=l.rstrip('\n').rsplit('|',1); w=h.split(' '); L[int(w[1])]=(int(w[2]),frozenset(t.split()))
    return L
a,b=rd('same'),rd('pooled'); S={}
for i in (0,1):
    for l in open(f'results/PAIRS1/recount_{i}.struck.txt'):
        if l[0]=='S': w=l.split(' '); S.setdefault(int(w[1]),[]).append((w[2],w[3],w[4]))
ch={i for i in a if a[i]!=b[i]}; print('changed loops',len(ch),'loops with a strike',len(S),'the same loops',ch==set(S)); bad=0
for i in sorted(S):
    x={s[1] if s[0]=='one' else s[1]+','+s[2] for s in S[i]}; one={s[1] for s in S[i] if s[0]=='one'}; pr=x-one
    if a[i][0]==1: ok=a[i][1]-one==(b[i][1] if b[i][0]==1 else frozenset()); print(i,'label',a[i][0],'->',b[i][0],'single companions struck',sorted(one),'left',len(a[i][1]-one),'| pairs struck on the way',len(pr),'| pairs now',len(b[i][1]))
    else: ok=(a[i][1]-pr)==b[i][1] and pr<=a[i][1] and (b[i][0]==2)==(len(b[i][1])>0); print(i,'label',a[i][0],'->',b[i][0],'pairs',len(a[i][1]),'-',len(pr),'=',len(b[i][1]))
    bad+=not ok
print('lines that do not add up',bad)

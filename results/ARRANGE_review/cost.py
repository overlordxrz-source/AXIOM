"""pattern choice, cost and pay-back for pieces of 1 and of 64 items, constants for the control argument"""
import sys,re,math; sys.argv=['x','../ARRANGE/arm0.txt']; sys.dont_write_bytecode=True
from check_rules import *
pts=[('first %d only'%g,('f',g)) for g in(2,3,4)]
for a in range(1,5):
    if a>1: pts.append(('groups of %d'%a,[a]))
    pts+=[('groups of %d and %d'%(a,b),[a,b]) for b in range(1,5) if a!=b]
def shape(p,n):
    w=d=0
    while n>1:
        if p[0]=='f': g=min(p[1],n); w+=g-1; d+=g-1; n-=g-1; continue
        c=i=deep=0; left=n
        while left>0: g=min(p[i%len(p)],left); left-=g; c+=1; w+=g-1; deep=max(deep,g-1); i+=1
        d+=deep
        if c==n: return None,None
        n=c
    return w,d
print(len(pts),'patterns; the choice uses only the number of pieces, never the loop')
for n in(8,64,1000,4096):
    s=[(nm,)+shape(p,n) for nm,p in pts]; ok=[x for x in s if x[1]]; m=min(x[2] for x in ok)
    print(' n=%d: joins in all %s, never finishing %d; fewest in a row %d by %s, next best %d'%(n,sorted(set(x[1] for x in ok)),len(s)-len(ok),m,[x[0] for x in ok if x[2]==m],sorted(set(x[2] for x in ok))[1]))
W=lambda t:0 if isinstance(t,str) else 1+W(t[1])+W(t[2])
bl=lambda f:{l.split('|')[0].strip():float(re.search(r'bill ([\d.]+)M',l)[1])*1e6 for l in open(f)}
b0,b1=bl('../ARRANGE/arm0.txt'),bl('../ARRANGE/arm1.txt'); n=4096; T={1:[],64:[]}; PB={1:[],64:[]}; WO=[]
print('loop        words loop/companion/rule | pieces of 1: work ratio, pay-back waiting only, pay-back net of extra work | pieces of 64: same')
for k,(cs,rs) in found.items():
    a=sum(W(e) for _,_,e in loops[k][2]); c=sum(W(e) for _,e in cs); j=sum(W(e) for e in rs.values()); o=[]
    for L in(1,64):
        P=n//L; row=L*(a+c)+int(math.log2(P))*j; work=(a+c)*n+j*(P-1); sv=a*n-row; net=sv-(work-a*n); T[L].append(work/(a*n)); PB[L].append(b0[k]/net if net>0 else None)
        o.append('%.2f, %d, %s'%(work/(a*n),b0[k]/sv,'%d'%(b0[k]/net) if net>0 else 'never (short by %d words a list)'%-net))
        if L==1 and not cs: WO.append(b1[k]/sv)
    print('%-11s %d/%d/%d | %s | %s'%(k,a,c,j,*o))
med=lambda v:sorted(v)[len(v)//2-1]/2+sorted(v)[len(v)//2]/2
for L in(1,64): v=[x for x in PB[L] if x]; print('pieces of %d: ratio min %.2f median %.2f max %.2f; loops that pay back net of work %d of 18, after %d to %d lists'%(L,min(T[L]),med(T[L]),max(T[L]),len(v),min(v),max(v)))
print('arm 1 bill, 11 loops without companion: %.1fM to %.1fM, waiting only paid back after %d to %d lists'%(min(b1[k] for k in found if not found[k][0])/1e6,max(b1[k] for k in found if not found[k][0])/1e6,min(WO),max(WO)))
miss=('mss','mts-p','mps-p','max-block-1'); print('bill: 18 finds %.2fG, 4 misses %.2fG'%(sum(b0[k] for k in found)/1e9,sum(b0[k] for k in miss)/1e9))
p=10007; pp=lambda q:len([d for d in range(2,q+1) if q%d==0 and all(d%e for e in range(2,int(d**.5)+1))])==1
print('10007 prime:',all(p%d for d in range(2,101)),'| gcd(3,10006) =',math.gcd(3,p-1),'| written as (q^d-1)/(q-1), q a prime power:',[(q,d) for q in range(2,101) for d in range(3,15) if pp(q) and (q**d-1)//(q-1)==p]+([(p-1,2)] if pp(p-1) else []))
print('numbers mod 10007 needed for cube: %.0f'%((math.lgamma(p+1)-math.log(2))/math.log(p))); N=4_000_000
print('no repeat among %d lists: at least %.3g effects (95%%: exp(-N^2/2K) <= .05); three values of 10008 kinds hold %.4g'%(N,N*N/2/math.log(20),10008**3))

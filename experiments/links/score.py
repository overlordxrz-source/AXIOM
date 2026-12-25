"""LINKS1: the whole verdict. python3 -B score.py SCRATCH pick|final|test      Rule: research/preregistrations/LINKS1.md. Written before any answer was read.
pick   controls of the judges, agreement, accepted links; at most 20 of them drawn for the paper check -> SCRATCH/picked.json
final  adds results/LINKS1/papers.json (card, holds true/false, build label) and prints the verdict"""
import sys,json,random,collections,os
from scipy.stats import chi2,beta
def ff(W,wmax):   # Fay and Feuer 1997: interval for a weighted sum of counts
    y,v=sum(W),sum(w*w for w in W); lo=0 if y==0 else v/(2*y)*chi2.ppf(.025,2*y*y/v); a,b=y+wmax,v+wmax**2; return y,lo,b/(2*a)*chi2.ppf(.975,2*a*a/b)
def cp(k,n): return (0 if k==0 else beta.ppf(.025,k,n-k+1)),(1 if k==n else beta.ppf(.975,k+1,n-k))
yes=lambda r:r['fields']==2 and r['own']==1 and r['claim']=='same'
def controls(K,J):
    ok=True
    for n in J:
        t=sum(yes(J[n][c]) for c in K if K[c]['kind']=='planted true'); f=sum(yes(J[n][c]) for c in K if K[c]['kind']=='planted false'); g=t>=5 and f<=1; ok&=g; print(f'judge {n}: planted true accepted {t} of 6 (at least 5), planted false accepted {f} of 8 (at most 1) ->','counts' if g else 'DOES NOT COUNT')
    return ok
def accepted(K,J): return [c for c in K if K[c]['kind']=='drawn' and all(yes(J[n][c]) for n in J)]
def verdict(K,A,papers,strata):
    W=[K[c]['N']/K[c]['n']/K[c]['times'] for c in A]; y,lo,hi=ff(W,max(N/n for N,n in strata)); print(f'links the authors claim, both judges, among what the reserved words left: {len(A)} seen, estimate {y:.0f}, interval {lo:.0f} to {hi:.0f}')
    H=[p for p in papers if p['holds']]; 
    if not papers: s=(0,1)
    else: s=cp(len(H),len(papers))
    lo2,hi2=lo*s[0],hi*s[1]; kinds=len({p['build'] for p in H}); print(f'checked in the paper {len(papers)}, hold {len(H)} (share {s[0]:.2f} to {s[1]:.2f}), different builds {kinds}'); print(f'links that hold: {lo2:.0f} to {hi2:.0f}; limit 450')
    v='CLOSED' if hi2<450 else 'WORTH PLANNING' if lo2>=450 and H and kinds>=.75*len(H) else 'UNDECIDED'; print('VERDICT:',v); return v
if __name__=='__main__':
    S,what=sys.argv[1:3]
    if what=='test':
        st=[(1866,70),(296,70),(486,70),(909,70),(567,70),(1117,70),(2448,70),(291,70)]
        def world(per,hold,kinds,m=20):
            K={}; i=0
            for (N,n),k in zip(st,per):
                for _ in range(k): K[str(i)]=dict(N=N,n=n,times=1,kind='drawn'); i+=1
            A=list(K); m=min(m,len(A)); return verdict(K,A,[dict(holds=j<hold*m,build=j%kinds) for j in range(m)],st)
        assert world([0]*8,0,1)=='CLOSED'; assert world([1,1,0,0,1,0,1,1],.6,9)=='CLOSED'; assert world([9,8,8,8,9,9,14,8],.95,20)=='WORTH PLANNING'; assert world([9,8,8,8,9,9,14,8],.95,3)=='UNDECIDED'; assert world([6,3,3,3,3,4,6,3],.6,9)=='UNDECIDED'; print('all five made-up worlds gave the wanted verdict'); sys.exit()
    D='../../results/LINKS1/'; K={x['card']:x for x in json.load(open(S+'/key.json'))}; J={n:{r['card']:r for r in json.load(open(f'{D}judge_{n}.json'))} for n in 'ab'}
    assert all(set(J[n])==set(K) for n in J); good=controls(K,J); dr=[c for c in K if K[c]['kind']=='drawn']; A=accepted(K,J); one=[c for c in dr if sum(yes(J[n][c]) for n in J)==1]
    print(f'drawn passages {len(dr)}: accepted by both {len(A)} ({len(A)/len(dr):.0%}), by one judge only {len(one)}'); 
    for n in J: print(' judge',n,'fields/own/claim:',collections.Counter((J[n][c]['fields'],J[n][c]['own'],J[n][c]['claim']) for c in dr).most_common(8))
    if not good: sys.exit('NO VERDICT: a judge failed the controls')
    if what=='pick':
        pk=sorted(A); random.Random(5).shuffle(pk); json.dump([dict(card=c,doi=K[c]['doi'],id=K[c]['id'],title=K[c]['title'],passage=K[c]['passage'],a=J['a'][c]['a'],b=J['a'][c]['b'],fields=[J['a'][c]['field_a'],J['a'][c]['field_b']]) for c in pk[:20]],open(S+'/picked.json','w'),indent=0); print('for the paper check:',min(20,len(pk)))
    if what=='final':
        P=json.load(open(D+'papers.json')); st=sorted({(x['N'],x['n']) for x in K.values() if x['kind']=='drawn'}); verdict(K,A,P,[(1866,70),(296,70),(486,70),(909,70),(567,70),(1117,70),(2448,70),(291,70)])

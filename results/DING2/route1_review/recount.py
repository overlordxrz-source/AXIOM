"""Reviewer's own recount of ROUTE1 from the raw lines (own parser, own test).  python3 results/DING2/route1_review/recount.py"""
import re,math,itertools,statistics as st
R='results/DING2/'
def read(p):
    d={}
    for l in open(p):
        c=[x.strip() for x in l.split('|')]; h=c[0]; k=c[1].split()[1]; s=float(c[2].split()[1]); a=c[3].split()[-1]; b=c[4].split()[-1]
        key=('fresh',int(h.split(':')[1])) if h.startswith('fresh') else (h.split('_')[1],int(h.split('_')[2]))
        assert key+(k,s) not in d; d[key+(k,s)]=(None if a=='None' else int(a),None if b=='None' else int(b),float(c[6].split()[-1]) if len(c)>6 else None)
    return d
def p1(x):  # share of the 2^n sign patterns whose mean is at least the observed one
    n=len(x); c=0
    for m in range(2**n):
        if sum(-v if m>>i&1 else v for i,v in enumerate(x))>=sum(x)-1e-12: c+=1
    return c/2**n
def psign(k,n): return sum(math.comb(n,i) for i in range(k,n+1))/2**n
def line(nm,x): print('%-46s mean %.2f exp(median/2) %.2f exp(median) %.2f | + %d 0 %d - %d | sign-flip p %.4f |'%(nm,st.mean(x),math.exp(st.median(x)/2),math.exp(st.median(x)),sum(v>1e-9 for v in x),sum(abs(v)<=1e-9 for v in x),sum(v<-1e-9 for v in x),p1(x)),' '.join('%.2f'%v for v in x))
if __name__=='__main__':
    m=read(R+'route1/moves.txt'); f=read(R+'route1/fresh.txt'); S=range(11,19); print('lines',len(m),'+',len(f))
    for lr in (.003,.001):
        for th,ix in (('.95',0),('.5',1)):
            t=lambda a,s,k:(m if a!='fresh' else f)[a,s,k,lr][ix] or 3010
            nv=[(a,s,k) for (a,s,k,l),v in m.items() if l==lr and v[ix] is None]
            print('\n== step',lr,'threshold',th,'| never reached:',nv)
            A=[math.log(t('ab',s,'dbc')/t('ab',s,'dab')) for s in S]; B=[math.log(t('bc',s,'dab')/t('bc',s,'dbc')) for s in S]
            line('I',[a+b for a,b in zip(A,B)]); line(' split by arm: arm ab, dbc/dab',A); line(' split by arm: arm bc, dab/dbc',B)
            line(' split by task: dab, arm bc/arm ab',[math.log(t('bc',s,'dab')/t('ab',s,'dab')) for s in S]); line(' split by task: dbc, arm ab/arm bc',[math.log(t('ab',s,'dbc')/t('bc',s,'dbc')) for s in S]); line(' dac, arm ab/arm bc',[math.log(t('ab',s,'dac')/t('bc',s,'dac')) for s in S])
    print('\n== rounding to 10: worst case for I (each time could be up to 9 less), step .003')
    t=lambda a,s,k:m[a,s,k,.003][0]
    w=[math.log((t('ab',s,'dbc')-9)*(t('bc',s,'dab')-9)/(t('ab',s,'dab')*t('bc',s,'dbc'))) for s in S]; line('I, worst rounding',w)
    print('\n== against an untrained start, step .003 (.95): times slower / equal / faster')
    for a in('ab','bc'):
        for k in('dab','dbc','dac'): r=[t(a,s,k) or 3010 for s in S] if 0 else [(m[a,s,k,.003][0] or 3010)/(f['fresh',s,k,.003][0] or 3010) for s in S]; print(a,k,'median ratio %.2f slower in %d of 8'%(st.median(r),sum(x>1 for x in r)))
    print('\n== needed product after step 1 below .5:'); 
    for a in('ab','bc','fresh'):
        for k in('dab','dbc'): v=[(m if a!='fresh' else f)[a,s,k,.003][2] for s in S]; print(a,k,sum(x<.5 for x in v),'of 8 |',v)
    print('\n== mirrored tasks from raw'); M={}
    for p in('a','b'): M.update(read(R+f'route/mirror_{p}.txt'))
    t=lambda a,s,k:M[a,s,k,.003][0]
    line('I d at the end',[math.log(t('ab',s,'bcd')*t('bc',s,'abd')/t('ab',s,'abd')/t('bc',s,'bcd')) for s in S])
    line('  abd, arm bc/arm ab',[math.log(t('bc',s,'abd')/t('ab',s,'abd')) for s in S]); line('  bcd, arm ab/arm bc',[math.log(t('ab',s,'bcd')/t('bc',s,'bcd')) for s in S])

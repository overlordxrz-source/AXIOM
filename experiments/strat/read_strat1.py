"""Reads results/STRAT/run1 by the rules of research/preregistrations/STRAT1.md"""
import glob,re,sys,statistics as S
D='results/STRAT/run1/'; both=re.compile(r'for values a,b: T\d\[[^;]*PROBLEM\([ab],[ab]\)[^;]*\]<-[ab]'); pay=[]
def last(f):
    t=open(f).read(); L=[l for l in t.split('\n') if l.startswith('  size')]; n=len(re.findall(r'^size',t,re.M)); w=re.findall(r'solved before the first miss (\d+) of (\d+)',t)
    return (L[-1] if L else None),n,all(a==b for a,b in w) and len(w)==9,t
for name in('200_4','30_200','8_1'):
    r=[]
    for s in range(101,111):
        l,n,ok,t=last(f'{D}A_{name}_{s}.txt'); assert n==12,(name,s,n)
        k='all pairs' if l is None else 'both ends' if both.search(l) and 'for function x: T' in l else 'table of all pairs' if 'for functions x,y: T1[PROBLEM(x,y)]' in l or 'for functions x,y: T1[PROBLEM(y,x)]' in l else 'OTHER '+l
        r.append((k,ok if l else None,re.search(r'\(([\d.]+) of all',l)[1] if l else '1'))
    print(name,{k:sum(x[0]==k for x in r) for k in {x[0] for x in r}},'solves all new worlds',[x[1] for x in r],'price',[x[2] for x in r])
for s in range(101,111):
    f=f'{D}T_200_4_{s}.txt'
    try: print('tied winners seed',s,len(re.findall('TIE',open(f).read())),end='; ')
    except FileNotFoundError: print('no tie file',s,end='; ')
print()
B={}
for o in('5','3','0','-1'):
    R=[]
    for s in range(101,105):
        for l in open(f'{D}B_{o}_{s}.txt'):
            m=re.search(r'gap (-?\d+) pairs (-?\d+) merge (-?\d+) join (-?\d+)',l)
            if m: R.append(list(map(int,m.groups())))
    q=[r[3]/r[0] for r in R]; B[o]=R
    print('outer',o,'n',len(R),'not found gap/join',sum(r[0]<0 for r in R),sum(r[3]<0 for r in R),'median join/gap %.3f'%S.median(q),'join cheaper in',sum(x<1 for x in q),'medians gap %.0f merge %.0f join %.0f'%(S.median(r[0] for r in R),S.median(abs(r[2]) for r in R),S.median(r[3] for r in R)))
mix=B['5']+B['-1']; print('even mix: gap alone %.2fM, join alone %.2fM, both in turn at most %.2fM'%(sum(r[0] for r in mix)/1e6,sum(r[3] for r in mix)/1e6,sum(2*min(r[0],r[3]) for r in mix)/1e6))

"""Own readers for points 1, 2, 3 (tables), 7.  Reads committed logs only.   python3 logs.py"""
import re,glob,math,statistics as S
from collections import defaultdict
R='../DING2/'
print('== 1 METHOD1'); M={}
for f in sorted(glob.glob(R+'method1/s*.txt')):
    for l in open(f):
        a=l.split(); arm,L,seed=a[0][5:],int(a[2]),int(a[5]); p=[x.strip() for x in l.split('|')]; step=int(p[1].split()[1]); right=float(p[2].split()[1])
        M.setdefault((arm,L,seed),{'right':right})[step]={x.split()[0]:float(x.split()[4]) for x in p[3:6]}
def first(r):
    for i in range(4):
        if i in r:
            z=[k for k,v in r[i].items() if v>=.5]
            if z:return '+'.join(z)
    return '-'
print('networks',len(M)); seeds=range(501,513)
for L in (3,2):
    print('steps',L,'| seed: left right/first/bc used after step 1 || mid the same')
    for s in seeds: l,m=M['left',L,s],M['mid',L,s]; print(s,'%.3f %-6s %.2f || %.3f %-6s %.2f'%(l['right'],first(l),l[1]['bc'],m['right'],first(m),m[1]['bc']),'both solved' if min(l['right'],m['right'])>=.95 else '')
def sign(w,n): return sum(math.comb(n,i) for i in range(w,n+1))/2**n
for L in (3,2):
    sol={a:[s for s in seeds if M[a,L,s]['right']>=.95] for a in('left','mid')}; both=[s for s in seeds if s in sol['left'] and s in sol['mid']]
    ch=[first(M['left',L,s])!=first(M['mid',L,s]) for s in both]; a,b=[sum(first(M[x,L,s])=='bc' for s in sol[x]) for x in('mid','left')]; n,m=len(sol['mid']),len(sol['left']); k=a+b
    print('steps',L,'solved left',m,'mid',n,'both',len(both),'changed',sum(ch),'sign p %.6f'%sign(sum(ch),len(ch)) if ch else '','| bc first %d/%d against %d/%d Fisher %.6f'%(a,n,b,m,sum(math.comb(n,i)*math.comb(m,k-i) for i in range(a,min(n,k)+1) if 0<=k-i<=m)/math.comb(n+m,k)))
    up=[s for s in seeds if first(M['mid',L,s])=='bc' and first(M['left',L,s])!='bc']; dn=[s for s in seeds if first(M['mid',L,s])!='bc' and first(M['left',L,s])=='bc']
    print('   all 12 starts, nothing selected: bc first after mid only',len(up),'after left only',len(dn),'exact sign p %.6f'%sign(len(up),len(up)+len(dn)) if up or dn else '')
    d=[M['mid',L,s][1]['bc']-M['left',L,s][1]['bc'] for s in seeds]; print('   raw "bc used" after step 1, mid minus left:',' '.join('%.2f'%x for x in d),'| positive',sum(x>0 for x in d),'zero',sum(x==0 for x in d),'sign p %.6f'%sign(sum(x>0 for x in d),sum(x!=0 for x in d)))
print('== 2 DEPTH1'); D=defaultdict(list)
for f in glob.glob(R+'depth/reg/s*.txt'):
    for l in open(f):
        p=[x.strip() for x in l.split('|')]; D[(p[0],)+tuple(x.split()[-1] for x in p[4:8])].append(float(p[8].split()[-1]))
for k,v in sorted(D.items()): print(k,'solved',sum(x>=.95 for x in v),'of',len(v),'median %.3f'%S.median(v))
print('== 2 BLOCK1'); B={}
for f in sorted(glob.glob(R+'block1/s*.txt')):
    for l in open(f):
        a=l.split(); r=float(re.search(r'\| right ([\d.]+)',l)[1]); B[a[1],int(a[3])]=(r,{(q,st):(None if t=='None' else int(t)) for q,st,t in re.findall(r'(5pt|6pt) step ([\d.]+) after (\w+)',l)})
print('networks',len(B),'example',next(iter(B.items())))
for b in '345':
    ok=[s for (x,s),v in B.items() if x==b and v[0]>=.95]; al=[s for (x,s) in B if x==b]
    print('block',b,'solved',len(ok),'of',len(al),'| solvers with 5pt at .001',sum(B[b,s][1]['5pt','0.001'] is not None for s in ok),'| all starts with 5pt at .001',sum(B[b,s][1]['5pt','0.001'] is not None for s in al),'of',len(al))
pr=[s for (x,s),v in B.items() if x=='4' and v[0]>=.95 and B['3',s][0]>=.95]; w=[s for s in pr if B['4',s][1]['5pt','0.001'] is not None and B['3',s][1]['5pt','0.001'] is None]; print('same start, both solved',len(pr),'block 4 ahead',len(w),'sign p %.4f'%sign(len(w),len(pr)))
al=[s for (x,s) in B if x=='4']; u=[s for s in al if (B['4',s][1]['5pt','0.001'] or 9999)<(B['3',s][1]['5pt','0.001'] or 9999)]; v=[s for s in al if (B['4',s][1]['5pt','0.001'] or 9999)>(B['3',s][1]['5pt','0.001'] or 9999)]; print('all 12 starts, nothing selected: block 4 ahead',len(u),'behind',len(v),'sign p %.5f'%sign(len(u),len(u)+len(v)))
print('== 3 pilot table'); t={}
for l in open(R+'route/tune.txt'):
    m=re.match(r'r_(\w+)_(\d) \| task (\w+) \| step ([\d.]+) \| .95 after (\w+)',l)
    if m and m[4]=='0.003': t[m[1],int(m[2]),m[3]]=3010 if m[5]=='None' else int(m[5])
F=[]
for s in (1,2,3,4): x=[t[a,s,q] for a,q in(('ab','dab'),('bc','dab'),('ab','dbc'),('bc','dbc'))]; F.append(math.sqrt(x[1]/x[0]*x[2]/x[3])); print(s,x,'%.2f'%F[-1])
print('median %.3f'%S.median(F),'| matching arm faster: dab',sum(t['ab',s,'dab']<t['bc',s,'dab'] for s in(1,2,3,4)),'dbc',sum(t['bc',s,'dbc']<t['ab',s,'dbc'] for s in (1,2,3,4)))
print('smallest p',{n:1/2**n for n in(6,7,8)},'patterns allowed at .01',{n:int(.01*2**n) for n in(6,7,8)})
for u in (250,970,1600): print(u,'expected share of triples %.4f, of four-symbol questions %.4f'%tuple(1-(1-60.**-k)**(1024*u) for k in(3,4)))
print('expected share passes .95 at update',next(u for u in range(1,3000) if 1-(1-1/216000)**(1024*u)>.95))
print('== 7 search bill'); A=[]
for l in open('../ARRANGE/arm0.txt'):
    p=[x.strip() for x in l.split('|')]; A.append((p[0],p[1],'none needed' in l,float(re.search(r'bill ([\d.]+)M',l)[1]),float(re.search(r'\(companions ([\d.]+)M\)',l)[1])))
for name,Z in(('22 loops',A[:22]),('26 rows',A)):
    tot=sum(z[3] for z in Z); sv=sum(z[4] for z in Z if z[2]); print(name,'bill %.1fM saved %.1fM = %.2f%%'%(tot,sv,100*sv/tot),'| loops that need no companion',sum(z[2] for z in Z),'of',len(Z))
for z in A: print('  %-12s %-8s bill %7.1f saved %6.1f = %5.1f%%'%(z[0],z[1],z[3],z[4]*z[2],100*z[4]*z[2]/z[3]))
Z=A[:22]; sv=sum(z[4] for z in Z if z[2]); fa=[z for z in Z if z[1]=='FOUND' and z[2]]; fb=[z for z in Z if z[1]=='FOUND' and not z[2]]
print('hamming share of the saving %.3f | max-block-1 share of the bill %.3f'%(dict((z[0],z[4]) for z in Z)['hamming']/sv,dict((z[0],z[3]) for z in Z)['max-block-1']/sum(z[3] for z in Z)))
print('11 finds without companion: before %.1fM after %.1fM | 7 finds with companion %.1fM unchanged | 4 misses %.1fM, saved %.1fM'%(sum(z[3] for z in fa),sum(z[3]-z[4] for z in fa),sum(z[3] for z in fb),sum(z[3] for z in Z if z[1]!='FOUND'),sum(z[4] for z in Z if z[1]!='FOUND' and z[2])))
print('saving per loop, plain mean over 22: %.1f%%'%(sum(100*z[4]*z[2]/z[3] for z in Z)/22)); mb=2793.6; print('without max-block-1: %.1f%%'%(100*sv/(sum(z[3] for z in Z)-mb)),'| with Linux total 11990.3: %.2f%%'%(100*sv/11990.3))

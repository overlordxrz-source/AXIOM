"""own recount of all SEEK1 arms from the json files, against key.json; independent of score_extra.py"""
import json, re, math, itertools, hashlib
R='/Users/overlord/Projects/AXIOM/'
K=json.load(open(R+'results/BOXES/key.json')); KC=json.load(open(R+'results/BOXES/key_clean.json'))
M=K['machines']; print('machines equal in key and key_clean:', KC['machines']==M)
# own machine definition, only from the text of BOXES/notes
N=4096
def rev(x): return sum(((x>>i)&1)<<(11-i) for i in range(12))
look={'mirror':rev,'crossings':lambda x:x^(x>>1),'heap':lambda x:x*(x+1)//2%N,'street':lambda x:x//2 if x%2==0 else 4095-(x-1)//2,'grid':lambda x:64*(x%64)+x//64}
def kinds(tab,l):  # which of the four ways of moving fits the whole table in this view
    L=[look[l](x) for x in range(N)]; B=[0]*N
    for x,y in enumerate(L): B[y]=x
    f=[L[tab[B[y]]] for y in range(N)]; out=[]
    d=[(f[y]-y)%N for y in range(N)]
    if len(set(d))==1: out.append('steady')
    if all(d[y]==d[y%16] for y in range(N)): out.append('jump')
    if all((f[y]>>8,(f[y]>>4)&15,f[y]&15)==(f[(y>>8)<<8]>>8,(f[y&0xf0]>>4)&15,f[y&15]&15) for y in range(N)): out.append('digits')
    if all((f[y]&0xff)==(y>>4) and (((f[y]>>8)-(y&15))%16)==((f[y&0xf0]>>8)%16) for y in range(N)): out.append('belt')
    return out
def far(tab,x,n=10**6):
    # binary powering of the permutation, not cycle finding
    p=tab[:]; 
    while n:
        if n&1: x=p[x]
        p=[p[p[i]] for i in range(N)]; n>>=1
    return x
build={"ropers":("mirror","steady"),"harbour":("mirror","steady"),"weavers":("crossings","jump"),"choir":("crossings","jump"),"cairns":("heap","belt"),"spice":("heap","belt"),"post":("street","digits"),"bees":("street","digits"),"reapers":("grid","jump"),"printers":("grid","jump")}
two={t['m']:t for t in KC['tries'] if t['arm']=='two_with'}
true={}
for m in sorted(two):
    x=M[m]; fits=[(l,k) for l in look for k in kinds(x['tab'],l)]
    ok=[far(x['tab'],s) for s in x['starts']]==x['far']
    sh=two[m]['shelf']; tl=[i+1 for i,n in enumerate(sh) if build[n][0]==x['look']]; tm=[i+1 for i,n in enumerate(sh) if build[n][1]==x['move']]
    alt=[i+1 for i,n in enumerate(sh) if build[n][1]=='jump'] if x['move']=='steady' else []
    true[m]=(tl,tm); print(m,x['look'],x['move'],'| my builds that fit whole table:',fits,'| far recomputed',ok,'| shelf',sh,'look in note',tl,'move in note',tm,'any note has the pair:',any(build[n]==(x['look'],x['move']) for n in sh))
def score(name,d):
    T={t['id']:t for t in d['tries']}; c={}; row={}
    for a in d['answers']:
        t=T[a['id']]; m=t['m']; x=M[m]; r=a['r']
        assert len(t['asked'])<=24 and all(x['tab'][p]==q for p,q in t['asked']), (name,a['id'])
        assert t['shelf']==two[m]['shelf'], name
        v='UNKNOWN' if r['verdict']=='UNKNOWN' else 'right' if r['numbers']==x['far'] else 'WRONG'
        named=sorted({int(q) for q in re.findall(r'(?<![\d-])[1-4](?!\d)',r['note_used'])}); row[m]=(v,named,true[m][0][0] in named and any(z in named for z in true[m][1]),len(t['asked'])); c[v]=c.get(v,0)+1
    print(f'{name:14s}',c,'| steady 11,12:',[row[m][0] for m in (11,12)],'| other six right:',[m for m in range(13,19) if row[m][0]=='right'],'| both true notes named:',[m for m in row if row[m][2]],'| tests',[row[m][3] for m in range(11,19)])
    return row
allr={}
ac=json.load(open(R+'results/BOXES/answers_clean.json')); ids={t['id'] for t in KC['tries'] if t['arm']=='two_with'}
allr['nothing']=score('nothing',dict(tries=[t for t in KC['tries'] if t['id'] in ids],answers=[a for a in ac if a['id'] in ids]))
for n,f in dict(form_no_notes='results/BOXES/form.json',habit_spoiled='results/SEEK1/habit_spoiled.json',habit='results/SEEK1/habit.json',pointer='results/SEEK1/pointer.json',form='results/BOXES/hint.json').items(): allr[n]=score(n,json.load(open(R+f)))
C=math.comb
def fisher(a,n,b,m):
    k=a+b; p=lambda x:C(n,x)*C(m,k-x)/C(n+m,k); return sum(p(x) for x in range(max(0,k-m),min(n,k)+1) if p(x)<=p(a)*(1+1e-9))
def one(a,n,b,m):
    k=a+b; return sum(C(n,x)*C(m,k-x)/C(n+m,k) for x in range(max(0,k-m),a+1))
def sign(u,v,ms=range(11,19)):
    p=sum(allr[u][m][0]!='right' and allr[v][m][0]=='right' for m in ms); q=sum(allr[u][m][0]=='right' and allr[v][m][0]!='right' for m in ms); n=p+q
    return p,q,min(1,2*sum(C(n,i) for i in range(min(p,q)+1))/2**n) if n else 1
print('two-sided Fisher (all 8):'); 
r=lambda n,ms=range(11,19):sum(allr[n][m][0]=='right' for m in ms)
for u,v in [('nothing','habit'),('habit','pointer'),('pointer','form'),('nothing','form'),('habit','form'),('nothing','pointer')]:
    six=range(13,19); print(f'  {u} {r(u)} v {v} {r(v)}: p={fisher(r(u),8,r(v),8):.3f} | paired by machine (gain, loss, p) {sign(u,v)} | six: {r(u,six)} v {r(v,six)} p={fisher(r(u,six),6,r(v,six),6):.3f}, paired {sign(u,v,six)}')
a=r('habit')+r('habit_spoiled'); six=range(13,19); b=r('habit',six)+r('habit_spoiled',six)
print(f'both habit runs together {a}/16 v form 7/8: p={fisher(a,16,7,8):.3f}; six: {b}/12 v form 5/6: p={fisher(b,12,5,6):.3f}; six v pointer 2/6: p={fisher(b,12,2,6):.3f}')
print('upper 95% limit (one-sided) for 0 of 6:',round(1-.05**(1/6),3),' for 0 of 8',round(1-.05**(1/8),3))
# trend over four ordered arms, exact permutation (stratified by nothing)

# independent pricer, written from the bill as stated: 1 per word per place, 1 per table write/read per place, functions have 4 places, a proposal is checked place by place until the first difference
import json,subprocess,re,itertools
from collections import defaultdict
D='/Users/overlord/Projects/AXIOM/results/STRAT/run1/'
def worlds(N,T,s): return [json.loads(l) for l in subprocess.run(['./dump',str(N),str(T),str(s)],capture_output=True,text=True).stdout.splitlines()]
def comp(w):
    f,g=w['f'],w['g']; words=w['spec'].count('(')
    tab=[[eval(w['spec'],{'f':lambda a:f[a],'g':lambda a,b:g[a][b],'x':x,'y':y}) for y in range(31)] for x in range(31)]
    return tab,words
class M:
    u=0
def check(m,tab,w,x,y,t):
    for q in range(4):
        m.u+=w
        if tab[x[q]][y[q]]!=t[q]: return False
    return True
def allpairs(w):
    m=M();tab,wd=comp(w)
    for t in w['T']:
        assert any(check(m,tab,wd,x,y,t) for x in w['L'] for y in w['L'])
    return m.u,0
def table(w):
    m=M();tab,wd=comp(w);C=defaultdict(list)
    for x in w['L']:
        for y in w['L']: m.u+=4*wd+4; C[tuple(tab[x[q]][y[q]] for q in range(4))].append((x,y))
    for t in w['T']:
        m.u+=4; assert any(check(m,tab,wd,x,y,t) for x,y in C[tuple(t)])
    return m.u,0
def both(w,mirror=False):
    m=M();tab,wd=comp(w);inv=defaultdict(list);C=defaultdict(list);combos=0;ls=0
    for a in range(31):
        for b in range(31): m.u+=wd+1; inv[(a,tab[b][a] if mirror else tab[a][b])].append(b)
    for y in w['L']: m.u+=4; C[tuple(y)].append(y)
    for t in w['T']:
        hit=False
        for x in w['L']:
            ls+=1; sets=[]
            for q in range(4):
                m.u+=1; z=inv.get((x[q],t[q]),[]); sets.append(z)
                if not z: break
            if not sets[-1]: continue
            for v in itertools.product(*map(sorted,sets)):
                m.u+=4; combos+=1
                for y in C.get(v,[]):
                    if check(m,tab,wd,*((y,x) if mirror else (x,y)),t): hit=True;break
                if hit:break
            if hit:break
        assert hit
    return m.u,combos/ls
bad=0
for s in range(101,111):
    for n,(N,T) in {'200_4':(200,4),'30_200':(30,200),'8_1':(8,1)}.items():
        W=worlds(N,T,s);tx=open(f'{D}A_{n}_{s}.txt').read();ap=int(re.search(r'all pairs (\d+)',tx)[1]);c=[int(z) for z in re.findall(r'costs (\d+)',tx)]
        A=sum(allpairs(w)[0] for w in W);B=sum(table(w)[0] for w in W);b=[both(w) for w in W];b2=[both(w,True) for w in W];p=sum(z[0] for z in b);q=sum(z[0] for z in b2)
        win=min(A,B,p,q); ok=A==ap and win==(c[-1] if c else ap); bad+=not ok
        # rival outside the language: compute each pair once, compare with every target (1 per place compared), stop when all hit
        r=0
        for w in W:
            tab,wd=comp(w);left=[tuple(t) for t in w['T']]
            for x in w['L']:
                for y in w['L']:
                    if not left: break
                    r+=4*wd; v=tuple(tab[x[k]][y[k]] for k in range(4)); r+=len(left); left=[t for t in left if t!=v]
        print(n,s,'all',A,'table',B,'both',p,'mirror',q,'raw winner',c[-1] if c else ap,'MATCH' if ok else 'MISMATCH','| set products per look-up kind1 %.2f kind2 %.2f'%(b[0][1],b[1][1]),'| one pass over pairs, all targets',r, W[0]['spec'],W[1]['spec'])
print('mismatches',bad)

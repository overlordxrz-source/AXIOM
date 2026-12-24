exec(open('price.py').read().split('bad=0')[0])
import statistics as S
def noM(w):   # no value table: the needed value is found by trying all 31 values forwards at each place; index over functions kept
    m=M();tab,wd=comp(w);C=defaultdict(list)
    for y in w['L']: m.u+=4; C[tuple(y)].append(y)
    for t in w['T']:
        hit=False
        for x in w['L']:
            sets=[]
            for q in range(4):
                m.u+=31*wd; z=[b for b in range(31) if tab[x[q]][b]==t[q]]; sets.append(z)
                if not z: break
            if not sets[-1]: continue
            for v in itertools.product(*sets):
                m.u+=4
                if any(check(m,tab,wd,x,y,t) for y in C.get(v,[])): hit=True;break
            if hit: break
        assert hit
    return m.u
def noIndex(w): # value table kept; no index over functions: the wanted function is compared with the list, 1 per place compared
    m=M();tab,wd=comp(w);inv=defaultdict(set)
    for a in range(31):
        for b in range(31): m.u+=wd+1; inv[(a,tab[a][b])].add(b)
    for t in w['T']:
        hit=False
        for x in w['L']:
            m.u+=4; sets=[inv.get((x[q],t[q]),set()) for q in range(4)]
            if not all(sets): continue
            for y in w['L']:
                for q in range(4):
                    m.u+=1
                    if y[q] not in sets[q]: break
                else:
                    assert check(m,tab,wd,x,y,t); hit=True;break
            if hit: break
        assert hit
    return m.u
for N in (50,100,200,400,800):
    r=[[],[],[]]
    for s in range(101,106):
        W=worlds(N,4,s)
        for i,fn in enumerate((lambda w:both(w)[0],noM,noIndex)): r[i].append(sum(fn(w) for w in W)/8)
    print(N,'both ends %d | without value table %d | without index over functions %d'%tuple(S.mean(x) for x in r))

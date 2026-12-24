# experience from other files against patterns seen earlier in the SAME file (no other language), dev files only
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('dev.py').read())
import statistics as st
V=300
for f in F:
    oth=[p for g in F if g!=f for p in data[g]]; P=data[f];o=[];s=[];b=[]
    for i,p in enumerate(P):
        o.append(bits(oth,[p],V,fine,'wb')[0][3])
        s.append(bits(P[:i],[p],V,fine,'wb')[0][3] if i else o[-1])
        b.append(bits(oth+P[:i],[p],V,fine,'wb')[0][3])
    print(f.split('/')[-1],'total bits, best model: other files only %d, same file so far only %d, both %d'%(sum(o),sum(s),sum(b)))
for f in F:
    t=[w for p in data[f] for w in fine(p)]
    print(f.split('/')[-1],r'"optional" written \= :',t.count(r'\='),r' \? :',t.count(r'\?'))
for K in (3,10,40):
  for seed in (1,2,3):
    rng=random.Random(seed);C=[]
    for _ in range(K):
        al=rng.sample('abcdefghijklmnopqrstuvwxyz0123456789_.+-\'"#@',6);C.append(list(dict.fromkeys(gen(al) for _ in range(80))))
    summary(f'CONTROL {K} domains seed {seed}',C,fine,'wb')

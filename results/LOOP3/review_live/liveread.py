import sys, re, collections as C
own=re.compile(r'^(Nat\.ToInt|Int\.Internal|Int\.Nonneg|Int\.Linear|Nat\.Internal|Lean\.|Std\.\w*Package|\w+(\.\w+)*\.inst\w*Package)')
w=C.defaultdict(lambda:[0,0]); seen=set(); ms=0
for l in open(sys.argv[1]):
    u=l.rstrip('\n').split('\t'); i,c,a,e=u[0].split('|'); seen.add((c,i)); ms+=int(u[2])
    if u[1]=='1' and len(u)>5 and u[3]=='kernel':
        w[c,i,a][0]=1
        if not any(x and not own.match(x) for x in u[5].split(',')): w[c,i,a][1]=1
print('seconds of tries',ms//1000)
for f,t in ((0,'before leak filter'),(1,'after leak filter')):
    print(t)
    for c in ('Lonly','Nonly','both','neither'):
        I=[i for k,i in seen if k==c]; print(f'   {c:8s} n={len(I):3d}  none closes {sum(w[c,i,"none"][f] for i in I)}  links closes {sum(w[c,i,"links"][f] for i in I)}  only links {sum(w[c,i,"links"][f]>w[c,i,"none"][f] for i in I)} only none {sum(w[c,i,"links"][f]<w[c,i,"none"][f] for i in I)}')

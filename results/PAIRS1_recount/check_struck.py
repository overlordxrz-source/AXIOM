# checks every strike with another evaluator (Python, whole numbers of unlimited size): equal values on both pieces, different value after the same further piece.  python3 -B check_struck.py GENFILE STRUCK...
import sys,re
sys.path.insert(0,'/Users/overlord/Projects/AXIOM/results/PAIRS1_check2_prog'); from cmpown2 import P
C={int(l.split()[1]):l.rstrip('\n').split(' ',5)[5] for l in open(sys.argv[1]) if l[:2]=='G '}; n=bad=grow=none=0
for f in sys.argv[2:]:
    for l in open(f):
        if l[0]!='S': continue
        n+=1
        if ' grows on an own list' in l:
            m=re.match(r'S \d+ grows on an own list \[(.*?)\] \| (.*)\n',l); p=P(m[2]); s=p.start(); ok=False
            for x in m[1].split():
                s=p.step(s,int(x)); ok=ok or (s[0] is not None and abs(s[0])>10**12)
                if ok: break
            grow+=ok; bad+=(not ok and m[1]!=''); none+=m[1]==''; continue
        m=re.match(r'S \d+ (\w+) (-?\d+) (-?\d+) value (\d) pieces \[(.*?)\] \[(.*?)\] (behind|front) \[(.*?)\] \| (.*)\n',l); assert m,l
        Z=[P(m[9])]+[P(C[int(a)]) for a in (m[2],m[3]) if int(a)>=0]; u,w,e=[[int(x) for x in m[k].split()] for k in (5,6,8)]; g=lambda p,x:p.run(x)[0]; j=(lambda x:x+e) if m[7]=='behind' else (lambda x:e+x); z=Z[int(m[4])]
        good=len(u)>=8 and len(w)>=8 and all(g(p,u)==g(p,w) for p in Z) and g(z,j(u))!=g(z,j(w)); bad+=not good
print('strikes',n,'| proved by a witness',n-bad-grow-none,'| wrong',bad,'| growth proved on an own list',grow,'| 10^12 passed on an own long piece, no witness written',none); sys.exit(bad>0)

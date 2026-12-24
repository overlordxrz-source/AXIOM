"""Registered reader of BLOCK1.  python3 block1_read.py FILES | --selftest"""
import sys,re; from math import comb
def ranktest(x,y):
    """exact one-sided rank-sum test: chance, under random labels, that the first group is at least this much faster (not learned = 3,001; ties get mean ranks)"""
    z=x+y; s=sorted(z); R=[2*s.index(v)+s.count(v)+1 for v in z]; t=sum(R[:len(x)]); W={(0,0):1}
    for v in R:
        for (k,u),c in list(W.items()):
            if k<len(x): W[k+1,u+v]=W.get((k+1,u+v),0)+c
    return sum(c for (k,u),c in W.items() if k==len(x) and u<=t)/comb(len(z),len(x))
S=range(701,713)
def load(fs):
    R={}
    for f in fs:
        for l in open(f):
            m=re.match(r'block (\d) seed (\d+) \| right (\S+) ',l); k=(m[1],int(m[2])); assert k not in R; R[k]=dict([('right',float(m[3]))]); R[k].update({(t,s):(None if n=='None' else int(n)) for t,s,n in re.findall(r'(\dpt) step (\S+) after (\S+)',l)})
    return R
def read(R):
    assert len(R)==3*len(S),len(R); out=[]; ok={b:[R[b,s] for s in S if R[b,s]['right']>=.95] for b in '345'}
    for b in '345':
        out.append('block %s: solved %d of %d'%(b,len(ok[b]),len(S)))
        for t in('5pt','6pt'):
            for st in('.001','.003'): v=[r[t,'0'+st] for r in ok[b]]; out.append('   %s step %s learned %d of %d, updates %s'%(t,st,sum(x is not None for x in v),len(v),sorted(x for x in v if x)))
    def rule(name,t,x,y):
        a,b=[[r[t,'0.001'] or 3001 for r in ok[z]] for z in(x,y)]
        if min(len(a),len(b))<4: out.append('%s undecided (fewer than 4 solved)'%name); return None
        p=ranktest(a,b); med=lambda v:sorted(v)[len(v)//2]; out.append('%s %s: block %s faster than block %s (medians %d and %d, 3001 = never), p = %.4f -> %s'%(name,t,x,y,med(a),med(b),p,'YES' if p<=.01 else 'not shown')); return p<=.01
    z=[rule('B1a','5pt','4','3'),rule('B1b','5pt','4','5'),rule('B2','6pt','5','4')]; out.append('No starting block is best for both new questions: %s'%('YES' if all(z) else 'not shown')); return '\n'.join(out)
if __name__=='__main__':
    if sys.argv[1]=='--selftest':
        for name,e in(('effect',1),('no effect',0)):
            R={(b,s):{'right':1.,**{(t,st):(100 if (((t=='5pt')==(b=='4') and (t=='6pt')!=(b=='4')) if e else s%2) else None) for t in('5pt','6pt') for st in('0.001','0.003')}} for b in'345' for s in S}; print('==',name); print('\n'.join(read(R).split('\n')[-4:]))
    else: print(read(load(sys.argv[1:])))

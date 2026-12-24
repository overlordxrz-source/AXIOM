"""Registered reader of BLOCK1.  python3 block1_read.py FILES | --selftest"""
import sys,re; sys.path.insert(0,'experiments/ding2'); from method1_read import fisher
S=range(701,713)
def load(fs):
    R={}
    for f in fs:
        for l in open(f):
            m=re.match(r'block (\d) seed (\d+) \| right (\S+) ',l); k=(m[1],int(m[2])); assert k not in R; R[k]=dict(right=float(m[3]),**{(t,s):(None if n=='None' else int(n)) for t,s,n in re.findall(r'(\dpt) step (\S+) after (\S+)',l)})
    return R
def read(R):
    assert len(R)==3*len(S),len(R); out=[]; ok={b:[R[b,s] for s in S if R[b,s]['right']>=.95] for b in '345'}
    for b in '345':
        out.append('block %s: solved %d of %d'%(b,len(ok[b]),len(S)))
        for t in('5pt','6pt'):
            for st in('.001','.003'): v=[r[t,'0'+st] for r in ok[b]]; out.append('   %s step %s learned %d of %d, updates %s'%(t,st,sum(x is not None for x in v),len(v),sorted(x for x in v if x)))
    def rule(name,t,x,y):
        a,b=[sum(r[t,'0.001'] is not None for r in ok[z]) for z in(x,y)]; n,m=len(ok[x]),len(ok[y])
        if min(n,m)<4: out.append('%s undecided (fewer than 4 solved)'%name); return None
        p=fisher(a,n,b,m); out.append('%s %s from block %s %d of %d, from block %s %d of %d, p = %.4f -> %s'%(name,t,x,a,n,y,b,m,p,'YES' if p<=.01 else 'not shown')); return p<=.01
    z=[rule('B1a','5pt','4','3'),rule('B1b','5pt','4','5'),rule('B2','6pt','5','4')]; out.append('No starting block is best for both new questions: %s'%('YES' if all(z) else 'not shown')); return '\n'.join(out)
if __name__=='__main__':
    if sys.argv[1]=='--selftest':
        for name,e in(('effect',1),('no effect',0)):
            R={(b,s):{'right':1.,**{(t,st):(100 if (((t=='5pt')==(b=='4') and (t=='6pt')!=(b=='4')) if e else s%2) else None) for t in('5pt','6pt') for st in('0.001','0.003')}} for b in'345' for s in S}; print('==',name); print('\n'.join(read(R).split('\n')[-4:]))
    else: print(read(load(sys.argv[1:])))

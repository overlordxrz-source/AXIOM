"""Registered reader of METHOD1.  python3 method1_read.py FILES | --selftest"""
import sys,re; from math import comb
def fisher(a,n,b,m):
    """one-sided: a of n against b of m, chance of at least a on the first side"""
    k=a+b; return sum(comb(n,i)*comb(m,k-i) for i in range(a,min(n,k)+1) if 0<=k-i<=m)/comb(n+m,k)
def load(fs):
    R={}
    for f in fs:
        for l in open(f):
            m=re.match(r'once-(\w+) loops (\d) updates (\d+) (\d+) \| step (\d) \| right (\S+) \| (.*)',l); assert m,l
            u={x.split()[0]:float(x.split()[4]) for x in m[7].split(' | ')}; R.setdefault((m[1],int(m[2]),int(m[4])),{'right':float(m[6]),'used':{}})['used'][int(m[5])]=u
    return R
def first(r):
    for i in sorted(r['used']):
        z=[p for p in('ab','bc','cd') if r['used'][i][p]>=.5]
        if z: return '+'.join(z)
    return 'none'
def read(R,seeds=range(501,513)):
    assert len(R)==4*len(seeds),len(R); out=[]; S={}
    for w in('left','mid'):
        for L in(3,2):
            v=[R[w,L,s] for s in seeds]; ok=[r for r in v if r['right']>=.95]; S[w,L]=ok; c={}
            for r in ok: c[first(r)]=c.get(first(r),0)+1
            out.append('practice %-4s steps %d: solved %d of %d | first join among them %s | right: %s'%(w,L,len(ok),len(v),c,' '.join('%.2f'%r['right'] for r in v)))
    a,b=[sum(first(r)=='bc' for r in S[w,3]) for w in('mid','left')]; n,m=len(S['mid',3]),len(S['left',3]); p=fisher(a,n,b,m) if min(n,m)>=4 else None
    out.append('M1 three steps, middle first: %d of %d after middle practice, %d of %d after left practice -> %s'%(a,n,b,m,'undecided (fewer than 4 solved on a side)' if p is None else 'p = %.4f -> %s'%(p,'YES' if p<=.025 else 'not shown')))
    a,b=len(S['left',2]),len(S['mid',2]); p=fisher(a,len(seeds),b,len(seeds)); out.append('M2 two steps are enough: %d of %d after left practice, %d of %d after middle practice, p = %.4f -> %s'%(a,len(seeds),b,len(seeds),p,'YES' if p<=.025 else 'not shown')); return '\n'.join(out)
if __name__=='__main__':
    if sys.argv[1]=='--selftest':
        for t,e in(('effect',1),('no effect',0)):
            R={}
            for i,s in enumerate(range(501,513)):
                for w in('left','mid'):
                    for L in(3,2):
                        x='bc' if (w=='mid' if e else i%2) else 'ab'; R[w,L,s]={'right':1. if L==3 or (w=='left' if e else i%2) else .3,'used':{0:dict(ab=0,bc=0,cd=0),1:{p:float(p==x) for p in('ab','bc','cd')}}}
            print('==',t); print(read(R))
    else: print(read(load(sys.argv[1:])))

"""Registered reader of DEPTH1.  python3 depth1_read.py FILES...  |  --selftest"""
import sys,re,statistics as S
from math import comb
ARM={'R1':('a5','rec',1,256,15000),'R3':('a5','rec',3,256,15000),'F3':('a5','ff',3,256,15000),'O3':('a5','once',3,256,15000),'W1':('a5','rec',1,768,15000),'L1':('a5','rec',1,256,45000),'P1':('a5','sumpos',1,256,15000),'P3':('a5','sumpos',3,256,15000),'Z1':('a4z5','rec',1,256,15000),'Z3':('a4z5','rec',3,256,15000)}
def load(fs):
    R={}
    for f in fs:
        for l in open(f):
            m=re.match(r'(\S+) \| seed (\d+) \| .*arm (\S+) \| loops (\d) \| width (\d+) \| updates (\d+) \| right ([\d. ]+) \| same after shuffle (\S+) \| wrong but right for another order (\S+) \(chance (\S+)\) \| mult per question (\d+), training (\S+)',l); assert m,l
            k=(m[1],m[3],int(m[4]),int(m[5]),int(m[6])); a=[x for x,v in ARM.items() if v==k]; assert len(a)==1,k; q=(a[0],int(m[2])); assert q not in R,q
            R[q]=([float(x) for x in m[7].split()],float(m[8]),float(m[9]),float(m[10]),int(m[11]),float(m[12][:-3]) if m[12].endswith('e12') else float(m[12]))
    return R
def sign(R,a,b,seeds):
    d=[R[a,s][0][2]-R[b,s][0][2] for s in seeds]; w=sum(x>0 for x in d); n=sum(x!=0 for x in d); return w,n,sum(comb(n,i) for i in range(w,n+1))/2**n if n else 1.
def read(R,seeds=range(101,111)):
    assert len(R)==len(ARM)*len(seeds),len(R); out=[]
    for a in ARM:
        v=[R[a,s] for s in seeds]; x=[z[0][2] for z in v]; out.append('%s %-26s 4 symbols: median %.3f [%.3f, %.3f], solved (.95) %d of %d | 3 symbols median %.3f | same after shuffle %.2f | another order %.2f chance %.2f | mult per question %d, training %.1fe12'%(a,str(ARM[a]),S.median(x),min(x),max(x),sum(y>=.95 for y in x),len(x),S.median(z[0][1] for z in v),S.median(z[1] for z in v),S.median(z[2] for z in v),S.median(z[3] for z in v),v[0][4],v[0][5]))
    for n,a,b,t in(('D1','R3','W1','depth beats width at equal calculation'),('D2','O3','W1','also when the symbols are read only once'),('D3','F3','W1','also with ordinary depth, no loop'),('D4','R3','L1','not for lack of training')):
        w,k,p=sign(R,a,b,seeds); out.append('%s %s: %s above %s in %d of %d, p = %.4f -> %s'%(n,t,a,b,w,k,p,'YES' if p<=.0125 else 'not shown'))
    w,k,p=sign(R,'R3','F3',seeds); out.append('secondary: loop above ordinary depth in %d of %d'%(w,k)); return '\n'.join(out)
if __name__=='__main__':
    if sys.argv[1]=='--selftest':
        import random; r=random.Random(1)
        for t,eff in(('effect',1),('no effect',0)): print('==',t); print(read({(a,s):([1.,1.,min(1.,max(0.,(.9 if eff and a in('R3','O3','F3') else .3)+r.uniform(-.1,.1)))],.1,.2,.2,1,1.) for a in ARM for s in range(101,111)}))
    else: print(read(load(sys.argv[1:])))

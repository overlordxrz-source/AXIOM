"""Reads the runs of keys.py: totals over 12 domains with 95% intervals, and the break-even price of calculation. python experiments/ask/keys_read.py FILES"""
import sys, collections
R=collections.defaultdict(list); RAW={}; FUN={}
for f in sys.argv[1:]:
    for l in open(f):
        x=l.split()
        if x[0]=='B': R[x[1],x[2]].append([int(x[3]),*map(float,x[4:])])
        elif x[0]=='SIZE': RAW[int(x[1])]=int(x[3])
        elif x[0]=='LANGUAGE': FUN[x[1]]=int(x[4])
def m(k): r=R[k]; n=sum(x[0] for x in r); return sum(x[0]*x[1] for x in r)/n, 1.96*(sum((x[0]*x[2])**2 for x in r))**.5/n, [sum(x[0]*x[3+d] for x in r)/n for d in range(12)], n
K=['constant','line','square','cube','re-dealt']; A=['fresh','same','never','rule3','rule5','rule7','told']
print('questions over 12 domains, practice included (mean, 95% interval)'); print('arm'.ljust(7),*(k.rjust(16) for k in K))
for a in A: print(a.ljust(7),*(f'{m((k,a))[0]:9.0f} +-{m((k,a))[1]:4.0f}' for k in K))
print('lives per cell',m(('line','fresh'))[3])
for k,a in (('line','rule5'),('line','rule7'),('square','rule7')): print('per domain',k,a,*(f'{x:.0f}' for x in m((k,a))[2]))
print('break-even: questions saved against the best arm that forms no rule / evaluations (each expression evaluated once per half and domain while it still fits)')
for k,a,n in (('line','rule5',5),('line','rule7',7),('square','rule7',7)):
    b=min(m((k,z))[0] for z in ('fresh','same','never')); s=b-m((k,a))[0]; e=2*sum(v for z,v in RAW.items() if z<=n)
    print(k,a,f'saved {s:.0f}; expressions written out for both halves {e:.3g}: pays if one evaluation costs less than 1/{e/s:.0f} of a question; if equal functions are merged first ({FUN[a]} per half; making them is then the work, not counted): 1/{2*FUN[a]/s:.2f}')

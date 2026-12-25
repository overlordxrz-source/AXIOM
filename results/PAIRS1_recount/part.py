import sys
def rd(f):
    d={}
    for l in open(f):
        if l[:2]=='L ' and l.endswith('\n') and ' |' in l:
            h,x=l.rstrip('\n').rsplit(' |',1); w=h.split(' ',8); d[int(w[1])]=(w[2],x)
    return d
a=rd('/Users/overlord/Projects/AXIOM/scratch/pairs_v4/dev_count.txt')
from collections import Counter
for f in sys.argv[1:]:
    try: b,c=rd('/private/tmp/recount/'+f+'.pooled.txt'),rd('/private/tmp/recount/'+f+'.same.txt')
    except FileNotFoundError: continue
    k=set(a)&set(b); k-={max(b)} if len(b)<1013 else set(); print(f,'loops so far',len(k),'pooled differs from the first program',sum(a[i]!=b[i] for i in k),'| labels before striking',sorted(Counter(c[i][0] for i in k if i in c).items()),'after',sorted(Counter(b[i][0] for i in k).items()))

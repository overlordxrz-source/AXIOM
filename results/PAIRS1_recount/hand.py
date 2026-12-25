# are the hand-made controls loops of the wide family?  Same way of telling loops apart as in the text (lists of 3 to 6 items)
import itertools,sys
import numpy as np
exec(open('/private/tmp/recount/explode.py').read().split('def tab')[0].replace("f,items,G=sys.argv[1],[int(x) for x in sys.argv[2].split(',')],int(sys.argv[3])","items=[-1,0,1,2]").replace("from cmpown2 import P",""))
Q={}; n=0
for l in open('/private/tmp/recount/loops_wide.txt'):
    if l[0]=='Q': Q[l.rstrip().split('\t')[1]]=n; n+=1
S=[l.rstrip('\n').split(' ',3)[3] for l in open('/Users/overlord/Projects/AXIOM/scratch/pairs_v4/wide_gen.txt') if l[:2]=='Q ']
lists=[w for k in range(3,7) for w in itertools.product(items,repeat=k)]
def part(o): m={}; return [m.setdefault(z,len(m)) for z in o]
H={'sum':sum,'largest item':max,'best sum of a beginning':lambda w:max([0]+list(itertools.accumulate(w))),'last = first':lambda w:w[0]==w[-1],'twice sum = length':lambda w:2*sum(w)==len(w),'second from the end':lambda w:w[-2],'largest = smallest':lambda w:max(w)==min(w),'largest + smallest = 1':lambda w:max(w)+min(w)==1}
for k,g in H.items():
    i=Q.get(fp(part([g(w) for w in lists]))); print('%-28s %s'%(k,'no loop of the list' if i is None else 'loop %d: %s'%(i,S[i])))
a=np.fromfile('/private/tmp/recount/ans.bin',dtype=np.int32).reshape(28,-1); lo=1+4+16; hi=lo+len(lists); c=sum(fp(part(r[1+lo:1+hi].tolist())) in Q for r in a[4:]); print('24 planted answers of the control part: loops of the list',c)

"""Reviewer: does 'the formula reads the last item' explain why the last item is a common block? Also: is the count '1437' twice the same loops? usage: python3 -B why_last.py"""
import attacks as A
row=lambda t,Y:print('%-74s last item usable %s'%(t,A.pc(sum(any(A.LAST in p for p in A.res[i][3]) for i in Y),len(Y))) if Y else t+' none')
reads={i:'x' in A.ans(i).split('<-')[1].replace('max','') for i in A.ids}; ownv={i:'v' in A.ans(i).split('<-')[1] for i in A.ids}; islast={i:A.Hc[A.res[i][1]]==A.P[A.LAST] for i in A.ids}
for r in(True,False):
    row('formula %s the last item, own value IS the last item'%('reads' if r else 'does not read'),[i for i in A.ids if reads[i]==r and islast[i]])
    row('formula %s the last item, own value is something else'%('reads' if r else 'does not read'),[i for i in A.ids if reads[i]==r and not islast[i]])
use={i for i in A.ids if any(A.LAST in p for p in A.res[i][3])}; rd={i for i in A.ids if reads[i]}
print('1437 formulas read the last item; 1437 loops can use it as a block; both at once:',len(use&rd),'| expected if unrelated: %.0f'%(len(use)*len(rd)/A.n))
print('answer formula never reads its own earlier value:',sum(not o for o in ownv.values()),'| of all 7595 loops:',sum('v' not in t[2].split('<-')[1] for t in A.L.values()))

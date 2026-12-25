"""Reviewer's count of N by integer programming-like branch and bound, not by listing all subsets.  N = most methods of which each has an example no other chosen method fits."""
import json,sys,itertools
from functools import lru_cache
def merged(h,extra=()):
    if h.endswith('_Integral'): h=h[:-len('_Integral')]
    if 'power_series' in h and 'series' not in extra: return None
    if h=='lie_group' and 'lie' not in extra: return None
    if h.startswith('1st_homogeneous_coeff') and 'hom' not in extra: return '1st_homogeneous'
    return h
def N(E,want_all=False):
    """depth first over methods: in or out; a chosen method must keep an example whose fits contain no other chosen one"""
    M=sorted({m for e in E for m in e}); ix={m:i for i,m in enumerate(M)}; X={frozenset(e) for e in E if e}; X=[sum(1<<ix[m] for m in e) for e in X]
    by=[[x for x in X if x>>i&1] for i in range(len(M))]; order=sorted(range(len(M)),key=lambda i:len(by[i])); best=[0,[]]
    def ok(S):
        t=S
        while t:
            b=t&-t; i=b.bit_length()-1; t^=b
            if not any(x&S==b for x in by[i]): return False
        return True
    def go(p,S,k):
        if k+len(order)-p<best[0] or (k+len(order)-p==best[0] and not want_all): return
        if p==len(order):
            if k>best[0]: best[0],best[1]=k,[S]
            elif k==best[0]: best[1].append(S)
            return
        T=S|1<<order[p]
        if ok(T): go(p+1,T,k+1)     # a set that fails can never be repaired by adding methods
        go(p+1,S,k)
    go(0,0,0); return best[0],[[m for m in M if s>>ix[m]&1] for s in best[1]],M
if __name__=='__main__':
    R=[l.rstrip('\n').split(' | ') for l in open(sys.argv[1]) if not l.startswith('END')]; E=[set(r[2].split(','))-{''} for r in R]
    n,S,M=N(E,True); print('examples',len(E),'methods',len(M),'N',n,'sets',len(S)); print('in how many of the largest sets:',{m:sum(m in s for s in S) for m in M})

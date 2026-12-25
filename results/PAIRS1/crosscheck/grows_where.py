# own cross-check, light: where do label-4 loops pass 10^12: growth lists, lists of up to 8 items, long pieces alone
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'/Users/overlord/Projects/AXIOM/results/PAIRS1_review')
import os; os.chdir('/Users/overlord/Projects/AXIOM/results/PAIRS1_review')
import own_check as o
from collections import Counter
T=o.pooled(); rd=lambda c:[[int(x) for x in l.split()[1:]] for l in open('../PAIRS1_recount/lists_wide.txt') if l.startswith(c+' ')]
G,P=rd('G'),rd('P'); L=10**12; B=10**60
def on(p,W):
    for w in W:
        v,h=p.s
        for x in w:
            v,h=p.f(v,h,x)
            if v is not None and abs(v)>L: return True
            if h is not None and abs(h)>B: h=B if h>0 else -B
    return False
def short(p):
    st=[(p.s,0)]
    while st:
        (v,h),k=st.pop()
        if k==8: continue
        for x in(-1,0,1,2):
            a,b=p.f(v,h,x)
            if a is not None and abs(a)>L: return True
            st.append(((a,b),k+1))
    return False
c=Counter(); no=[]
for i in sorted(T):
    if T[i][0]!=4: continue
    p=o.prog(T[i][2])
    w='growth list' if on(p,G) else 'long piece' if on(p,P) else 'list of up to 8' if short(p) else 'NONE'
    c[w]+=1
    if w=='NONE': no.append((i,T[i][2]))
print(len(G),len(P),dict(c)); print(no[:20])

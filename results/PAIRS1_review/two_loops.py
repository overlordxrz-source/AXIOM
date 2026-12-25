# loops 5537, 5538: "no witness" in label4_bound.py. Its fast path holds helpers at 2^31, these answers copy the helper. Exact whole numbers here.
import itertools as it,own_check as o
T=o.pooled(); rd=lambda c:[[int(x) for x in l.split()[1:]] for l in open('../PAIRS1_recount/lists_wide.txt') if l.startswith(c+' ')]
P,B,F=rd('P'),rd('B'),rd('F')
for i in(5537,5538):
    p=o.prog(T[i][2])
    def top(w):
        v,h=p.s; m=0
        for x in w: v,h=p.f(v,h,x); m=max(m,abs(v or 0))
        return m
    a=max(P,key=top); b=max((u+e for u in P for e in B),key=top); c=max((e+u for u in P for e in F),key=top); print(i,T[i][2],'label',T[i][0],'| largest on a long piece alone',top(a),'| with a further piece behind',top(b),'| in front',top(c),'| over 10^12:',max(top(b),top(c))>10**12, b if top(b)>10**12 else c)

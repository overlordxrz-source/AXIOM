# STOPPED BY ME before it ended: replaced by label4_bound.py, which asks the part that matters
# the two rests of labels34.py: (1) its mark 9 means "passed 10^4000 before item 256", (2) 107 loops with label 4 that pass 10^12 on no growth list: is there a witness on the long pieces of the first program, or on lists of up to 8 items?
import own_check as o, itertools as it, math
T=o.pooled(); rd=lambda c:[[int(x) for x in l.split()[1:]] for l in open('../PAIRS1_recount/lists_wide.txt') if l.startswith(c+' ')]
G,P,B,F=rd('G'),rd('P'),rd('B'),rd('F'); print('lists',len(G),len(P),len(B),len(F))
def first(p,w):
    v,h=p.s
    for k,x in enumerate(w,1):
        v,h=p.f(v,h,x)
        if v is not None and abs(v)>10**12: return k
def huge(p,w):
    v,h=p.s
    for x in w:
        v,h=p.f(v,h,x)
        if any(z is not None and abs(z)>10**4000 for z in(v,h)): return True
    return False
rest=[];no=[]
for i in sorted(i for i in T if T[i][0]==4):
    p=o.prog(T[i][2])
    if not any(first(p,w) for w in G): rest.append(i)
wit=0
for i in rest:
    p=o.prog(T[i][2]); w=next((w for w in it.chain((u+b for u in P for b in B),(f+u for u in P for f in F)) if first(p,w)),None)
    if w: wit+=1
    else: no.append(i)
print('label 4 without a witness on the growth lists',len(rest),'| witness on a long piece',wit,'| none found',no)
print('loops past 10^4000 within 256 items on some growth list',sum(any(huge(o.prog(T[i][2]),w) for w in G) for i in sorted(T) if T[i][0]==4))
low=[]
for i in sorted(i for i in T if T[i][0]==4 and i not in rest):      # smallest real growth: value at 256 against value at 128, only loops not past 10^4000
    p=o.prog(T[i][2]); best=0
    for w in G:
        v,h=p.s; a=None; ok=True
        for k,x in enumerate(w,1):
            v,h=p.f(v,h,x)
            if any(z is not None and abs(z)>10**4000 for z in(v,h)): ok=False; best=999; break
            if k==128: a=v
        if ok and v is not None and abs(v)>10**12: best=max(best,math.log2(abs(v))-(math.log2(abs(a)) if a else 0))
        if best>20: break
    if best<=20: low.append((round(best,1),i,T[i][2]))
print('pass 10^12 but at most 20 doublings from item 128 to 256:',len(low),low[:10])

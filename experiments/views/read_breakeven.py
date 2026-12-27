"""VIEWS2: bill of finding and using the view, everything charged, against the cheaper of two rivals. usage: read_breakeven.py [results folder]"""
import sys, math, random, statistics as st, os
D=sys.argv[1] if len(sys.argv)>1 else "results/VIEWS2"; gm=lambda x:10**st.mean(math.log10(max(v,1)) for v in x)
KIND={"places_0":("no exceptions","101_clean_0"),"ops_1":("1 of 12 operations","53_ops_1"),"places_0.3":("30% of places","101_places_0.3"),"places_0.5":("50% of places","101_places_0.5"),"places_0.7":("70% of places","101_places_0.7")}
def finder(f): # what the vote cost, looks and sums, mean over its worlds; and how often it was right
    W=[l.split() for l in open(f"results/VIEWS1_review/x_{f}.txt") if l.startswith("W ")]
    return st.mean(int(t[20])+float(t[21]) for t in W), st.mean(int(t[19]) for t in W), len(W)
print("kind | symbols | worlds | both ends by lot | oldest first | view one-ended: looks, +3, +9 | view from both ends: looks, +3, +9 | rival/bill (both ends): looks, +3 [95%], +9"); random.seed(1)
for k,(nm,f) in KIND.items():
    c,right,n=finder(f); print(f"-- {nm}: finding {c:.0f} looks and sums (right in {right:.2f} of {n} worlds)")
    for s in (53,101,241,479,967):
        p=f"{D}/be_{k}_{s}.txt"
        if not os.path.exists(p): continue
        L=[l.split() for l in open(p)]
        if not L: continue
        A=[(int(t[5]),int(t[7]),int(t[9]),int(t[10]),int(t[12]),int(t[13]),int(t[15]),int(t[16])) for t in L]; ok=sum(int(t[18])==5 for t in L)
        def q(A):
            lot,old=gm([a[0] for a in A]),gm([a[1] for a in A]); one=[min(gm([c+a[2]+x*a[3] for a in A]),gm([c+a[4]+x*a[5] for a in A])) for x in (0,3,9)]; two=[gm([c+a[6]+x*a[7] for a in A]) for x in (0,3,9)]
            return lot,old,one,two,[min(lot,old)/x for x in two]
        lot,old,one,two,r=q(A); B=sorted(q(random.choices(A,k=len(A)))[4][1] for _ in range(1000))
        print(f"{nm} | {s} | {len(A)}{'' if ok==len(A) else f' ({ok} complete)'} | {lot:,.0f} | {old:,.0f} | {one[0]:,.0f}, {one[1]:,.0f}, {one[2]:,.0f} | {two[0]:,.0f}, {two[1]:,.0f}, {two[2]:,.0f} | {r[0]:.2f}, **{r[1]:.2f}** [{B[25]:.2f}, {B[974]:.2f}], {r[2]:.2f}")

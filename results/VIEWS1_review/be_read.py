import glob,math,statistics as st,random,re
gm=lambda x:10**st.mean(math.log10(max(v,1)) for v in x); F={"places_0":195,"ops_1":195,"places_0.3":195,"places_0.5":214,"places_0.7":349}
import sys; random.seed(3)
print("kind | symbols | worlds | rivals: by lot, oldest, pairs by lot, walk | author's view from both ends (looks, scored) | view, operations of wrong parts first: both ends (looks, scored), one-ended | ratio at +3: author's rival/author's bill | best rival/author's bill | author's rival/better view | best rival/better view [95%] | same at +9 | same, looks only")
for k in F:
  for s in (53,101,241,479,967):
    try: L=[l.split() for l in open(f"results/VIEWS1_review/y_{k}_{s}.txt")]
    except FileNotFoundError: continue
    A=[];
    for t in L:
        if t[0]=='X': A[-1]+= [int(t[2]),int(t[4]),int(t[6]),int(t[7]),int(t[9]),int(t[10]),int(t[12])]
        else: A.append([int(t[5]),int(t[7]),int(t[15]),int(t[16])])
    A=[a for a in A if len(a)==11]
    if not A: continue
    f=F[k]; bad=sum(a[10]!=4 for a in A)
    def q(A):
        lot,old,pr,wk=[gm([a[i] for a in A]) for i in (0,1,4,5)]; b=[gm([f+a[2]+c*a[3] for a in A]) for c in (0,3,9)]; v=[gm([f+a[6]+c*a[7] for a in A]) for c in (0,3,9)]; o=[gm([f+a[8]+c*a[9] for a in A]) for c in (0,3,9)]
        return lot,old,pr,wk,b,v,o
    lot,old,pr,wk,b,v,o=q(A); r=min(lot,old); R=min(r,pr,wk)
    B=sorted((lambda z:min(z[0],z[1],z[2],z[3])/z[5][1])(q(random.choices(A,k=len(A)))) for _ in range(400))
    print(f"{k} | {s} | {len(A)}{' INCOMPLETE '+str(bad) if bad else ''} | {lot:,.0f}, {old:,.0f}, {pr:,.0f}, {wk:,.0f} | {gm([a[2] for a in A]):,.0f}, {gm([a[3] for a in A]):,.0f} | {gm([a[6] for a in A]):,.0f}, {gm([a[7] for a in A]):,.0f}; {gm([a[8] for a in A]):,.0f}, {gm([a[9] for a in A]):,.0f} | {r/b[1]:.2f} | {R/b[1]:.2f} | {r/v[1]:.2f} | {R/v[1]:.2f} [{B[10]:.2f}, {B[389]:.2f}] | {R/v[2]:.2f} | {R/v[0]:.2f}")

import math,statistics as st,random
gm=lambda x:10**st.mean(math.log10(max(v,1)) for v in x); random.seed(4); F={"places_0":195,"ops_1":195,"places_0.3":195,"places_0.5":214,"places_0.7":349}
print("rival by walk / author's bill at +3 [95%]; with the author's better view way (one-ended by lot or oldest) in the bill; worlds")
for k,f in F.items():
    for s in (53,101,241,479,967):
        try: L=[l.split() for l in open(f"results/VIEWS1_review/y_{k}_{s}.txt")]
        except FileNotFoundError: continue
        A=[]
        for t in L:
            if t[0]=='X': A[-1].append(int(t[4]))
            else: A.append([f+int(t[15])+3*int(t[16]), f+int(t[9])+3*int(t[10]), f+int(t[12])+3*int(t[13])])
        A=[a for a in A if len(a)==4]
        if len(A)<30: continue
        q=lambda A:gm([a[3] for a in A])/gm([a[0] for a in A]); B=sorted(q(random.choices(A,k=len(A))) for _ in range(1000))
        print(f"{k} {s}: {q(A):.2f} [{B[25]:.2f}, {B[974]:.2f}]; {gm([a[3] for a in A])/min(gm([a[i] for a in A]) for i in (0,1,2)):.2f}; {len(A)}")

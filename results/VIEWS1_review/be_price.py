"""price of a look (in sums) from which on finding + the author's view from both ends is cheaper than the rival; from geometric means"""
import math,statistics as st
gm=lambda x:10**st.mean(math.log10(max(v,1)) for v in x)
src={"places_0":"101_clean_0","ops_1":"53_ops_1","places_0.3":"101_places_0.3","places_0.5":"101_places_0.5","places_0.7":"101_places_0.7"}
for k,f in src.items():
    W=[l.split() for l in open(f"results/VIEWS1_review/x_{f}.txt") if l.startswith("W ")]; fl=st.mean(int(t[20]) for t in W); fs=st.mean(float(t[21]) for t in W)
    for s in (53,101,241,479,967):
        try: L=[l.split() for l in open(f"results/VIEWS1_review/y_{k}_{s}.txt")]
        except FileNotFoundError: continue
        A=[]
        for t in L:
            if t[0]=='X': A[-1]+=[int(t[2]),int(t[4])]
            else: A.append([int(t[5]),int(t[7]),int(t[15]),int(t[16])])
        A=[a for a in A if len(a)==6]
        if len(A)<10: continue
        m=[gm([a[i] for a in A]) for i in range(6)]; r1=min(m[:2]); r2=min(m[0],m[1],m[4],m[5]); p=lambda r:(fs+3*m[3])/(r-fl-m[2]) if r>fl+m[2] else float('inf')
        print(f"{k} {s} (n {len(A)}): looks and finder's sums only, best rival/author's bill {r2/(fl+fs+m[2]):.2f}; price of a look at break-even: author's rival {p(r1):.1f} sums, best rival {p(r2):.1f}")

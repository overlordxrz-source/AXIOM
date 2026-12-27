"""reviewer: the author's bill again, on the same worlds, with a second rival (both ends, next open place by lot) and with the view's own arithmetic charged (3 or 9 products a scored place). A world without a view from the vote: probes + sums + the rival itself."""
import sys, math, statistics as st, glob; sys.path.insert(0,'experiments/views'); from read import corr
gm=lambda x:10**st.mean(math.log10(max(v,1)) for v in x)
K="clean_0 ops_1 ops_3 ops_6 alltwo_0 amount_0 places_0.1 places_0.3 places_0.5 places_0.6 places_0.7 places_0.8 places_0.9 places_0.95 lock_0.5 lock_0.2 lock_0.1".split()
print("kind | symbols | both ends | both ends by lot | exchangeability | hidden view | bill | bill+3 | bill+9 | lead (author) | lead against the rival by lot | with +3 | with +9"); H=[]
for k in K:
    for P in (31,53,101):
        try: L=[l.split() for l in open(f"results/VIEWS1_review/x_{P}_{k}.txt")]
        except FileNotFoundError: continue
        W=[];cur=None
        for t in L:
            if t[0]=='W': cur=dict(two=int(t[12]),com=int(t[14]),find=int(t[20])+float(t[21]),v=None); W.append(cur)
            elif t[1]=='lot': cur['lot']=int(t[2])
            elif t[1]=='voted': cur['v']=(int(t[3]),int(t[5]))
            elif t[0]=='V' and t[5]=='hidden': cur['hid']=int(t[7]); cur['prog']=float(t[15]); cur['still']=float(t[13]); cur['prac']=float(t[9])
        def bill(w,c,r): return w['find']+(w['v'][0]+c*w['v'][1] if w['v'] else w[r])
        two,lot,com,hid=[gm([w[x] for w in W]) for x in ('two','lot','com','hid')]; a=gm([bill(w,0,'two') for w in W]); b=[gm([bill(w,c,'lot') for w in W]) for c in (0,3,9)]; r=min(lot,two,com)
        print(f"{k} | {P} | {two:.0f} | {lot:.0f} | {com:.0f} | {hid:.0f} | {b[0]:.0f} | {b[1]:.0f} | {b[2]:.0f} | {min(two,com)/a:.2f} | {r/b[0]:.2f} | {r/b[1]:.2f} | {r/b[2]:.2f}")
        H.append((P,k,math.log10(r/hid),*[st.mean(w[x] for w in W) for x in ('still','prog','prac')]))
for P in (31,53):
    for nm,sel in (("all 17 kinds",lambda k:True),("without locks",lambda k:"lock" not in k)):
        C=[x for x in H if x[0]==P and sel(x[1])]; s=[x[2] for x in C]; print(P,nm,"saving against the better rival, hidden view: left alone %.2f, progress %.2f, practice %.2f"%tuple(corr([x[i] for x in C],s) for i in (3,4,5)))

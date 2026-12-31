import json,numpy as np
exec(open("num.py").read().split("print(\"R\",room(O))")[0].replace("print(","(lambda *a:None)("))
nb={1:dict(rights=8.81,rings=12.40,spread=8.28,stages=10.98,seats=15.02,dials=9.85,routes=14.67,shifts=19.14),2:dict(rights=8.78,rings=12.12,spread=8.30,stages=10.99,seats=14.74,dials=9.96,routes=14.07,shifts=18.32)}
tr=dict(checks=8.00,paths=9.62,mirrors=6.62,loops=14.63)
for c in nb:
    b={n:min(best[n],(nb[c]|tr)[n]) for n in names}
    print("nb",c,"R:",[n for n in names if m[n,"same"]<=.85*min(O[n],b[n])],"stock cond:",[n for n in names if m[n,"same"]<=.85*b[n]],"other<b",[n for n in names[:8] if m[n,"other"]<b[n]])
    print({n:round(m[n,"same"]/b[n],3) for n in names}); 
    for g in G: print(g,"nb/tr mean",np.mean([(nb[c]|tr)[n] for n in G[g]]),"best",np.mean([b[n] for n in G[g]]),"same",np.mean([m[n,"same"] for n in G[g]]),"other",np.mean([O[n] for n in G[g]]))

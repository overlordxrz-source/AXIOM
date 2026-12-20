import sys,numpy as np,torch; sys.path.insert(0,'experiments/x14'); from x14 import *
bl=E.blind().RULES
for s in range(6):
    ids=askedrules(s); tr=E.rules(s,bl)[0]; new=ids[:10]; o=[]
    for w in('sym','asym'):
        r=np.random.default_rng([77,s]); a,b=WORLD[w](r,4000),WORLD[w](r,4000); Y=E.kmany(new,a)<E.kmany(new,b); Z=E.kmany(tr,a)<E.kmany(tr,b); ag=np.array([[ (Y[:,i]==Z[:,j]).mean() for j in range(Z.shape[1])] for i in range(10)]); ag=np.maximum(ag,1-ag).max(1); o.append(ag)
    p=askedrules(s)[10:]; print(s,len(tr),'uniform',(o[0]*100).round(0).astype(int).tolist(),'lopsided',(o[1]*100).round(0).astype(int).tolist(),flush=True)

import sys,time,json; sys.path.insert(0,'code'); import numpy as np, torch, threes, t2
from play import play
torch.set_num_threads(5); t=time.time()
n=threes.train([(f,0) for f in sum(t2.STOCK,[])],"none",16,1000,5400); print("trained",time.time()-t,flush=True); R={}
for i,name,EX,Y,L in t2.problems():
    R[name]=play(threes.ask_on(n),EX,Y)[0].tolist(); print(name,np.mean(R[name]),time.time()-t,flush=True)
json.dump(R,open("long_all.json","w"))

import sys,time,json; sys.path.insert(0,'code'); import numpy as np, torch, threes, t2
from play import play
torch.set_num_threads(5); t=time.time(); J=json.load(open(sys.argv[1]))
n=threes.train([(f,0) for f in t2.STOCK[2]],"none",16,1003,1800); print("trained",time.time()-t,flush=True)
torch.save(n.state_dict(),"even1.pt")
for i,name,EX,Y,L in t2.problems():
    if i==2:
        q=play(threes.ask_on(n),EX,Y)[0]; print(name,q.mean(),np.mean(J[name]["same"]),"cells equal",(q==np.array(J[name]["same"])).mean(),time.time()-t,flush=True)

# their own program, used only to confirm that IT also says the average moves the first query at five values
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'/Users/overlord/Projects/AXIOM/experiments/vc')
from carry import *
for n,K,m in ((5,1,8),(5,1,12),(5,3,6)):
    G=[F(i,m) for i in range(m+1)];lam=half(n);o=Game(n,K,G,insertion(lam));a=Game(n,K,G,avg_leaf(n,G,lam),avg=True)
    c=carry(o,a);print(n,K,m+1,'worst-case first',o.openings(),'average first',a.openings(),'opening loss',f(c[0]),f(c[1]),flush=True)

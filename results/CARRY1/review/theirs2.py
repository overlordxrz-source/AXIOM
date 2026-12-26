import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'/Users/overlord/Projects/AXIOM/experiments/vc')
from carry import *
G=[F(i,8) for i in range(9)];lam=half(5);o=Game(5,3,G,insertion(lam));a=Game(5,3,G,insertion(lam,F(3,8)+F(1,16)));print('their program, n=5 K=3, threshold 7/16 known: base first',o.openings(),'known first',a.openings(),'losses',[f(a.Q(a.start(),3,i)) for i in range(5)])

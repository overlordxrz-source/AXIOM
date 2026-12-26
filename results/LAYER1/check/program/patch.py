"""copy of layer1 with pairs of one entry left out of the spread and of the choice"""
import re
s=open('w/experiments/layer/layer1.py').read()
s=s.replace("def within(Z,law,field):","def within(Z,law,field,se):").replace("&(field[:,None]!=field[None])).astype(float); u,n=","&(field[:,None]!=field[None])&~se).astype(float); u,n=")
s=s.replace("def quality(Z,law,field):","def quality(Z,law,field,se):").replace("same=(law[:,None]==law[None])&o; h=same.any(1)","own=(law[:,None]==law[None])&o; same=own&~se; h=same.any(1)").replace("&o&~same).sum(1)+1; q=","&o&~own).sum(1)+1; q=")
s=s.replace("quality(Z[v,:d]@c[i],lt[v],ft[v])","quality(Z[v,:d]@c[i],lt[v],ft[v],E[np.ix_(v,v)])").replace("quality((base[s][0]),lt,ft)","quality((base[s][0]),lt,ft,E)")
s=s.replace("within(Z,lt[k],ft[k])","within(Z,lt[k],ft[k],E[np.ix_(k,k)])").replace("within(Z,sh[k],ft[k])","within(Z,sh[k],ft[k],E[np.ix_(k,k)])")
s=s.replace("    base={}\n","    base={}; E=SE[np.ix_(tr,tr)]\n",1)
open('layer1_masked.py','w').write(s); print(s.count('E[np.ix_(k,k)]'),s.count('SE['))

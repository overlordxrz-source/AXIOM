import sys; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_c/layer'); import layer2 as M, numpy as np
G=M.frame(); law,ten,N,r=G['law'],G['tenth'],G['N'],G['right']; a=b=0; L=[]
for k in range(10):
    te=np.where(ten==k)[0]; ends=[i for i in te if r[i].any()]; al=[i for i in np.where((ten!=k)&~np.isin(law,list(G['out'][k])))[0] if not M.twins(N,i,ends)]; x=[i for i in al if M.twins(N,i,te)]; L.append((len(te)-len(ends),len(x)))
print('per part: tested situations that ask nothing, their name twins still in the learning',L)

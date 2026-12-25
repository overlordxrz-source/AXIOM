import pickle
d=pickle.load(open('/private/tmp/claude-501/s/723110316957/scratchpad/cmp_own_dev_101.txt.pkl','rb'))
print(d['labdiff']); 
for t,ps,f,n in d['removed']: print(t,'| their fell-count',f,'| valid pairs left',n); [print('    removed',a,b,d['TC'][a],' WITH ',d['TC'][b]) for a,b in ps]

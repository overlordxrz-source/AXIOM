import sys,os,torch
os.chdir('/Users/overlord/Projects/AXIOM'); sys.path.insert(0,'experiments/ding2'); torch.set_num_threads(1)
import merge_state as M
d={}
for a in('seq','tree'):
    T,st,steps,end=M.parts(a,3); p=end.__closure__; ps=[c.cell_contents for c in p if isinstance(c.cell_contents,list)][0]; d[a]=[x.detach() for x in ps]
torch.save(d,'/private/tmp/claude-501/s/578582102183/scratchpad/review_method/planted.pt'); print('ok',[x.shape for x in ps])

# replay with the repo's own training code, weights saved.  jobs where:seed:L
import sys,os,time,torch
os.chdir('/Users/overlord/Projects/AXIOM'); sys.path.insert(0,'experiments/ding2')
import joins as J
OUT='/private/tmp/claude-501/s/578582102183/scratchpad/review_method/'
for j in sys.argv[1:]:
    wh,s,L=j.split(':'); t=time.time(); f,w,m,_,T,_=J.train_placed(int(s),wh,int(L),30000)
    torch.save([x.detach() for x in w],OUT+'w_%s_%s_%s.pt'%(wh,s,L)); print(j,'%.0f s'%(time.time()-t),flush=True)

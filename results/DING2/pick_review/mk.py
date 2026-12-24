import sys,os,torch,time; os.chdir('/Users/overlord/Projects/AXIOM'); sys.path.insert(0,'experiments/ding2'); from joins import train_placed,prod,table
S='/private/tmp/claude-501/s/578582102183/scratchpad/review_pick/'
for J in sys.argv[1:]:
    wh,s=J.split('_'); t=time.time(); f,w,*_=train_placed(int(s),wh,3,30000); q=torch.randint(60,(8000,4),generator=torch.Generator().manual_seed(5)); T=table('a5')
    with torch.no_grad(): a=(f(q).argmax(1)==prod(T,q,0,4)).float().mean().item()
    torch.save([x.detach() for x in w],S+'my_%s_%s.pt'%(wh,s)); print(J,'right %.3f'%a,'%.0fs'%(time.time()-t),flush=True)

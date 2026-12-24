# affine map after step 3 between different blocks: is it carried by impurities?  loss is convex here; for exactly pure blocks the best map is zero (averaging over the group)
import sys,torch; sys.path.insert(0,'experiments/ding2'); from readout import *
D='/private/tmp/claude-501/s/578582102183/scratchpad/review_block/'
d,r=torch.load(D+'n_4_702.pt'),torch.load(D+'n_3_702.pt'); g=torch.Generator().manual_seed(9); q=torch.randint(N,(64000,4),generator=g); y=prod(T,q,0,4)
with torch.no_grad(): s=states(d,q)[3]
print('receiver output layer blocks',shares(r[5])); M=torch.stack([s[y==c].mean(0) for c in range(N)]); print('donor class means blocks',{k:round(v,5) for k,v in shares(M).items()})
P=lambda b,X:(PR[b]@(X.double())).float()
for name,O,S in(('as they are',r[5],s),('receiver output made pure 3',P('3',r[5]),s),('receiver pure 3, donor = pure block-4 class means',P('3',r[5]),P('4',M)[y]),('control: donor = pure block-3 code of the receiver\'s own means',P('3',r[5]),P('3',torch.randn(60,64,generator=g))[y])):
    mu,sd=S[4000:].mean(0),S.std(); A=torch.zeros(64,64,requires_grad=True); b=torch.zeros(64,requires_grad=True); opt=torch.optim.Adam([A,b],lr=.03)
    for n in range(4000):
        for z in opt.param_groups: z['lr']=.03*(1-n/4000)
        i=torch.randint(4000,64000,(1024,),generator=g); L=ce(linear(linear((S[i]-mu)/sd,A,b),O),y[i]); opt.zero_grad(); L.backward(); opt.step()
    with torch.no_grad(): o=linear(linear((S[:4000]-mu)/sd,A,b),O); print(name,'| right %.3f'%(o.argmax(1)==y[:4000]).float().mean(),'| loss %.3f (guessing %.3f)'%(ce(o,y[:4000]),torch.tensor(60.).log()),flush=True)

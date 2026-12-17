import sys; sys.argv=[sys.argv[0],sys.argv[1],'none']; sys.path.insert(0,sys.argv[1]); import numpy as np; I=np.arange(48)
raw=np.array([[((i//16+(-1)**(i%16)*(j//16))%3)*16+(i%16+j%16)%16 for j in I] for i in I])
f=np.array([(33*(i%16)+16*(i//16))%48 for i in I]); print('Z3:Z16 on-wheel agreement, natural map: x+y',(f[raw]==(f[:,None]+f[None])%48).mean(),'bijective',len(set(f)))

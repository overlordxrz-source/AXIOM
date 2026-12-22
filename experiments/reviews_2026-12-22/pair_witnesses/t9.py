import sys; sys.path.insert(0,sys.argv[1]); src=open(sys.argv[1]+'/t6.py').read(); a=src.index('for n,g in ((3,3)'); b=src.index('n,g=4,4;r='); c=src.index('Bq=cert'); exec(src[:a]); exec("G,X,lv,I,J,POL,S,u,inv,SR=setup(4,4)\n"+src[b:c])
M=np.ones(len(I),bool);Bq=cert(rowt(dpairs(X,np.ones(4),lv),M,inv,len(u)),SR)[2]
for eps in (.05,.2,.5,1.):
    o=[];F=[]
    for i in range(250):
        l=nw();a,b=dpairs(X,l,lv),dpairs(X,l*np.exp(eps*r.uniform(-1,1,4)),lv);Wa,Wb=rowt(a,M,inv,len(u)),rowt(b,M,inv,len(u));V,La,B=cert(Wa,SR,r);Lb=np.where(SR,Wb,0).max(1);T=bw(a,M);top=Wb.max();F.append(B);fB=F[r.integers(len(F))]
        o.append([Lb[T]-Lb.min(),Lb[T]-Wb[B].min(),Lb[T]-Wb[fB].min(),Lb[T]-Wb[Bq].min(),invb(Wa,Wb),Lb[T]]);o[-1]=[z/top for z in o[-1]]
    o=np.array(o);print(f'weights moved by up to {eps:.0%}: median excess {np.median(o[:,0]):.3f}, gap with own proof {np.median(o[:,1]):.3f}, with another problem\'s {np.median(o[:,2]):.3f}, equal-weight proof {np.median(o[:,3]):.3f}, inversion {np.median(o[:,4]):.3f}, no proof {np.median(o[:,5]):.3f}',flush=True)

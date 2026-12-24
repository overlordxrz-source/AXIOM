import glob,re,sys,statistics as S
for f in sorted(glob.glob(sys.argv[1]+'/*.txt'),key=lambda f:[int(x) for x in re.findall(r'-?\d+',f.split('/')[-1])]):
    R=[]
    for l in open(f):
        m=re.search(r'gap (-?\d+) pairs (-?\d+) merge (-?\d+) join (-?\d+)',l)
        if m: R.append(list(map(int,m.groups())))
    if not R: print(f,'nothing'); continue
    med=[S.median([abs(r[i]) for r in R]) for i in range(4)]; fail=[sum(r[i]<0 for r in R) for i in range(4)]
    print(f.split('/')[-1][:-4],'n',len(R),'median bill: gap %.0f pairs %.0f merge %.0f join %.0f'%tuple(med),'not found',fail,'| median join/gap %.3f join/merge %.3f'%(S.median([abs(r[3])/abs(r[0]) for r in R]),S.median([abs(r[3])/abs(r[2]) for r in R])))

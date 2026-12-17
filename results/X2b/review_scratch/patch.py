import ast
p='/private/tmp/claude-501/s/757690537273/scratchpad/x2brev.us4r/'
s=open(p+'train2.py').read()
h,t=s.split("\ns=3203\n",1); a,b=t.split("Z=G.cyclic(48)",1)
b=b.replace("emit(job='end')\n","")
scr="""
def scr(job,s,t,f,seed,to,**k):
    r=Run(s,t,f,'SCRATCH',seed,**k).go(to);emit(job=job,seed=s,table=t,best=r.best,ran=r.s,match=same(r.curve,REC[s,t,f,'SCRATCH']['curve']),curve=r.curve[3::4])
scr('P10',3202,'Z48',.4,3207,30000)
s=3203
"""
new=h+scr+a+"scr('P10',3203,'Z4xZ12',.4,3208,30000)\nif time.process_time()>float(sys.argv[2]): emit(job='P9',skipped=True);sys.exit()\nZ=G.cyclic(48)"+b+"emit(job='end')\n"
ast.parse(new);open(p+'train2.py','w').write(new)

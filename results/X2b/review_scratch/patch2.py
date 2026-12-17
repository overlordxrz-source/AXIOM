import ast
p='/private/tmp/claude-501/s/757690537273/scratchpad/x2brev.us4r/'
s=open(p+'train2.py').read()
h,t=s.split("scr('P10',3202",1); t=t.split("\n",1)[1]; a=t.split("scr('P10',3203",1)[0]
h=h.replace("match=same(r.curve,REC[s,t,f,'SCRATCH']['curve']),","frac=f,opts=k,")
new=h+"".join(f"scr('P12',{s},'{t}',.4,{s+5},15000,wd=3.)\n" for s,t in((3202,'Z48'),(3203,'Z4xZ12'),(3202,'Z2xZ24')))+a+"if time.process_time()<450: scr('P13',3201,'Z48',.3,3206,20000,wd=3.)\nelse: emit(job='P13',skipped=True)\nemit(job='end')\n"
ast.parse(new);open(p+'train2.py','w').write(new)

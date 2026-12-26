import json,re,numpy as np
from own import *
g=lambda f,k=None:(lambda d:np.isin(np.arange(N),d if k is None else d[k]))(json.load(open(P+'MATCH1/'+f)))
nm,ba=g('found_names.json'),g('found.json','reader bare'); print('as is',links_test(ba,nm)); x=nm.copy(); x[35]=True; print('side 35 counted as found by names',links_test(ba,x),'other side of link: q34 names',nm[34],'bare',ba[34],'bare35',ba[35])
print('overlap',int((nm&ba)[decs].sum()),'of',int(ba[decs].sum()),'| 85/158 = %.1f%%'%(85/1.58))

import json,sys
from words import reserved
S=json.load(open(sys.argv[1]))
for k,v in S.items():
    for f in ('question','solution'): print(k,f,reserved(v[f]))
print('control', reserved('voting election parties'), reserved('the cat sat'))

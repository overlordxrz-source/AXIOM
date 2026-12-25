import sys; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/sample/check')
import words as w
from texts import T
R={'dict.15.there':[("TWO does not say this in words; it follows because no such limit is given.","TWO does not state this; it follows because no such limit is given.")],
'dict.16.here':[("No array gains or loses anything by itself from being in one bank or the other; only pairs count (implied, not stated)","No array has a gain or a loss by itself from being in one bank or the other; only pairs count (implied, not stated)")],
'dict.unsure':[('the word "neighbouring"','the term "neighbouring"'),("The zero point differs.","The zero level differs."),("The match is between kinds of things","ONE is the question about data arrays (column \"here\"), TWO the question about spins (column \"there\"). The match is between kinds of things")]}
D={k:v for k,v in T.items() if k.startswith('dict')}
for k,l in R.items():
    for a,b in l:
        assert D[k].count(a)==1,(k,a); D[k]=D[k].replace(a,b)
print('before',[(k,w.reserved(v)) for k,v in T.items() if k.startswith('dict') and w.reserved(v)])
print('after ',[(k,w.reserved(v)) for k,v in D.items() if w.reserved(v)],' whole:',w.reserved(' '.join(D.values())))
print('chains, loops, odd or even named in dictionary:',[x for x in('chain','loop','odd','even ','cycle of','closed','parity','violat') if any(x in v.lower() for v in D.values())])
print('literal copy of the far closing line on the problem:',-(88+45)+2*11,' right:',88-11)

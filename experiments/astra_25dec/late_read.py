"""Compare the search that lists companions late (Astra's idea, own build arrange_late.cpp) with the registered run.  python3 experiments/astra_25dec/late_read.py"""
import re
R=lambda p:[l.rstrip('\n') for l in open(p) if '| bill ' in l]
A,B=R('results/ARRANGE/arm0.txt'),R('results/ARRANGE/after/late_listing.txt'); bill=lambda l:float(re.search(r'bill ([\d.]+)M',l)[1]); strip=lambda l:re.sub(r'companions listed .*? \| enough sets (.*?) \| bill .*? \| ',r'\1 | ',l)
assert len(A)==len(B)==26; print('rows with the same decision, rule, tried sets and long tests:',sum(strip(a)==strip(b) for a,b in zip(A,B)),'of 26')
for nm,f in (('22 loops',lambda i,a:i<22),('26 with controls',lambda i,a:True),('  found, no companion needed',lambda i,a:i<22 and 'none needed' in a and '| FOUND' in a),('  found, companion needed',lambda i,a:i<22 and 'none needed' not in a and '| FOUND' in a),('  refused',lambda i,a:i<22 and '| FOUND' not in a),('  hamming alone',lambda i,a:a.startswith('hamming'))):
    I=[i for i,a in enumerate(A) if f(i,a)]; x,y=sum(bill(A[i]) for i in I),sum(bill(B[i]) for i in I); print('%-32s %2d loops | registered %8.1fM | late %8.1fM | saved %.1f%%'%(nm,len(I),x,y,100*(1-y/x)))
